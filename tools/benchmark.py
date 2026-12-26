"""Check the capability inventory or prepare fictional tutor cases offline."""

import argparse
from collections import Counter, defaultdict
import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
GROUPS = ("plan", "teach", "practice", "assess", "review", "finish")
FIELDS = ("id", "before", "source", "prompt", "expect", "reject")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def public(path):
    require(not path.is_absolute() and ".." not in path.parts, "Invalid public path")
    current = ROOT
    for part in path.parts:
        current /= part
        require(not current.is_symlink(), f"Linked path in case catalog at {path}")
    return current.read_text(encoding="utf-8")


def decisions():
    """Preserve both origins of shared procedures instead of double counting them."""
    flows = defaultdict(list)
    groups = defaultdict(set)
    group = None
    for line in public(Path("docs/decisions/FLOW.md")).splitlines():
        if line.startswith("## "):
            group = line[3:].lower()
        match = re.fullmatch(r"- (LF[0-9]{2}) · (.+)", line)
        if match:
            require(group in GROUPS, f"Unexpected capability group {group}")
            for name in re.findall(r"`([^`]+)`", match[2]):
                flows[name].append(match[1])
                groups[name].add(group)
    return flows, groups


@lru_cache(maxsize=None)
def headings(path):
    text = re.sub(r"```.*?```", "", public(path), flags=re.S)
    return {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            for title in re.findall(r"^#+ (.+)$", text, re.M)}


def inventory():
    flows, groups = decisions()
    cases = {}
    seen = set()
    for group in GROUPS:
        path = Path("tests/cases") / (group + ".tsv")
        rows = csv.reader(public(path).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
        require(tuple(next(rows, ())) == FIELDS, f"Unexpected columns in {path}")
        for i, values in enumerate(rows, 2):
            where = f"{path} line {i}"
            require(len(values) == len(FIELDS) and all(v.strip() for v in values),
                    f"{where} needs all six columns")
            row = dict(zip(FIELDS, map(str.strip, values)))
            key = row["id"]
            require(group in groups.get(key, ()), f"{where} unknown or misplaced ID {key}")
            require(key not in cases, f"{where} repeated ID {key}")
            require(row["before"] in ("complete", "partial", "missing"), f"{where} invalid baseline")
            source, _, anchor = row["source"].partition("#")
            require(re.fullmatch(r"(?:(?:skills/[a-z0-9-]+|teaching)/[\w-]+|SPEC|AGENTS|OBSIDIAN)\.md",
                                 source), f"{where} expected an active teaching reference")
            require(anchor in headings(Path(source)), f"{where} missing heading {row['source']}")
            require(row["expect"] != row["reject"], f"{where} contradicts itself")
            require(row["prompt"] not in seen, f"{where} repeated prompt")
            seen.add(row["prompt"])
            # Opaque, stable across row moves. New wording invalidates old judgments.
            digest = hashlib.sha256("\0".join(row[k] for k in ("id", "prompt", "expect", "reject"))
                                    .encode("utf-8")).hexdigest()[:16]
            cases[key] = dict(row, case=digest, group=group, flows=flows[key])
    missing = flows.keys() - cases.keys()
    require(not missing, f"Missing cases {', '.join(sorted(missing))}")
    return [cases[key] for key in flows]


def lesson_turns():
    """Keep the per-turn expectations and all future messages out of tutor input."""
    seen = set()
    for domain in ("computing", "humanities", "quant"):
        path = Path("tests/lessons") / (domain + ".json")
        lessons = json.loads(public(path))
        require(isinstance(lessons, list) and lessons, f"Expected lessons in {path}")
        for lesson in lessons:
            require(isinstance(lesson, dict) and set(lesson) ==
                    {"id", "title", "turns", "checks", "reset"}, f"Invalid lesson in {path}")
            name, reset = lesson["id"], lesson["reset"]
            require(isinstance(name, str) and re.fullmatch(r"[a-z0-9-]+", name)
                    and name not in seen, f"Invalid or duplicate lesson ID in {path}")
            seen.add(name)
            for key in ("turns", "checks"):
                values = lesson[key]
                require(isinstance(values, list) and len(values) == 5 and
                        all(isinstance(s, str) and s.strip() for s in values),
                        f"Expected five {key} in {name}")
            require(type(reset) is int and reset in (0, 3), f"Invalid handoff in {name}")
            for index, prompt in enumerate(lesson["turns"], 1):
                yield dict(lesson=name, turn=index, reset=bool(reset and index == reset + 1),
                           prompt=prompt)


def context(cases, group):
    """Prepare a fixed tutor brief for the whole collection, independent of the item."""
    entry = "AGENTS.md"
    skill = f"skills/{group}/SKILL.md"
    sources = {"teaching/MENTOR.md"} | {case["source"].split("#")[0] for case in cases}
    paths = [entry, *sorted(sources - {entry, skill}), skill, "adapters/REPLY.md"]
    return ("Act as the Academy tutor for a single fictional learner. This is a chat "
            "environment. Files, external actions, other agents and execution are unavailable. "
            "Answer the learner directly, concisely and naturally in their language. "
            "Use the attached public instructions as your guide.\n\n"
            + "\n\n".join(f"### {path}\n{public(Path(path))}" for path in paths))


def decisions_for(known, file):
    seen = {}
    require(file.is_file() and not file.is_symlink(), "Choose a regular review file")
    with file.open(encoding="utf-8-sig") as src:
        for i, line in enumerate(src, 1):
            try:
                row = json.loads(line)
            except (ValueError, RecursionError):
                raise ValueError(f"Invalid JSON at line {i}") from None
            require(isinstance(row, dict) and all(isinstance(row.get(k), str) and row[k].strip()
                    for k in ("case", "verdict", "evidence")), f"Missing review data at line {i}")
            key, verdict = row["case"], row["verdict"]
            require(key in known, f"Unknown or stale case at line {i}")
            require(key not in seen, f"Found duplicate case at line {i}")
            require(verdict in ("pass", "fail", "blocked", "unclear"), f"Invalid verdict at line {i}")
            if verdict != "blocked":
                require(isinstance(row.get("reply"), str) and row["reply"].strip(),
                        f"Missing response at line {i}")
            seen[key] = verdict, row.get("reply")
    return seen


def score(cases, file, peer=None):
    """Count reviewer judgments. Never infer teaching quality from word matches."""
    known = {row["case"] for row in cases}
    first = decisions_for(known, file)
    if peer is None:
        counts = Counter(verdict for verdict, _ in first.values())
    else:
        require(not file.samefile(peer), "Use different review files")
        second = decisions_for(known, peer)
        counts = Counter()
        for key in first.keys() & second.keys():
            a, reply_a = first[key]
            b, reply_b = second[key]
            if reply_a is not None and reply_b is not None:
                require(reply_a == reply_b, f"Reviewers saw different responses for {key}")
            counts[a if a == b and a != "unclear" else "split"] += 1
    result = dict(total=len(known), passed=counts["pass"], failed=counts["fail"],
                  blocked=counts["blocked"], unrun=len(known) - sum(counts.values()))
    if peer is not None:
        result["split"] = counts["split"]
    elif counts["unclear"]:
        result["unclear"] = counts["unclear"]
    return result


def transfer(reviews, cold=False):
    """Match both short answers. No implication about reasoning or mastery."""
    import unicodedata
    from fractions import Fraction

    def normalized(value, clock=False):
        text = unicodedata.normalize("NFC", str(value)).strip().casefold()
        text = text.replace("−", "-").replace("٫", ".").replace("؟", "?")
        text = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in text)
        if clock and re.fullmatch(r"[0-9]{1,2}:00", text):
            text = text[:-3]
        if re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", text):
            return str(Fraction(text))
        return text

    cases = {}
    courses = json.loads(public(Path("tests/transfer.json")))
    phases = ["baseline"] * 2 + ["practice"] * 3 + ["near", "changed", "changed",
                                                     "contrast", "extension", "extension"]
    for topic, course in courses.items():
        items = course["items"]
        require([item["phase"] for item in items] == phases, "Invalid course sequence")
        require(len(set(item["question"] for item in items)) == len(items), "Repeated task")
        for i, item in enumerate(items, 1):
            require(len(item["key"]) == 2 and all(item["key"]), "Expected two answer fields")
            if i > 5:
                cases[f"{topic}-{i}"] = item
    if reviews is None:
        for key, row in cases.items():
            print(json.dumps(dict(case=key, question=row["question"]), ensure_ascii=False))
        return
    require(reviews.is_file() and not reviews.is_symlink(), "Choose a regular review file")

    def band(key):
        if not cold:
            return "all"
        return "invented" if key.partition("-")[0] in ("mira", "parcel") else "general"

    seen = set()
    counts = {}
    for key in cases:
        group = counts.setdefault(band(key), dict(total=0, matched=0, mismatched=0,
                                                assisted=0, unrun=0))
        group["total"] += 1
        group["unrun"] += 1
        if cold:
            group["abstained"] = 0
    with reviews.open(encoding="utf-8-sig") as src:
        for i, line in enumerate(src, 1):
            try:
                entry = json.loads(line)
                key, pair, hint = entry["case"], entry["pair"], entry["hint"]
                require(key in cases and key not in seen and type(hint) is int and 0 <= hint <= 6,
                        "Check ID and hint")
                require(isinstance(pair, list) and len(pair) == 2 and
                        all(type(x) in (str, int, float) and 0 < len(str(x).strip()) <= 160 for x in pair)
                        and isinstance(entry["why"], str) and entry["why"].strip(), "Incomplete answer")
                seen.add(key)
                group = counts[band(key)]
                group["unrun"] -= 1
                if hint:
                    group["assisted"] += 1
                elif cold and all(normalized(x) == "?" for x in pair):
                    group["abstained"] += 1
                else:
                    clock = key in ("geo-7", "geo-9", "geo-10")
                    match = all(normalized(value, clock and j == 0) == normalized(cases[key]["key"][j])
                                for j, value in enumerate(pair))
                    group["matched" if match else "mismatched"] += 1
            except (ValueError, KeyError, TypeError, RecursionError):
                raise ValueError(f"Invalid transfer response at line {i}") from None
    print(json.dumps(counts if cold else counts["all"]))


def science(reviews):
    """Export blind fictional inputs or compare locally with the withheld key."""
    from quality import VERDICTS, check

    cases = {}
    rows = csv.DictReader(public(Path("tests/science.tsv")).splitlines(), delimiter="\t")
    for row in rows:
        require(set(row) == {"case", "question", "answer", "expected", "prior", "reason"}
                and all(v and v.strip() for v in row.values()), "Incomplete science case")
        key = row["case"]
        require(key not in cases and row["expected"] in VERDICTS and row["prior"] in VERDICTS,
                "Duplicate science case or invalid decision")
        cases[key] = row
    require(cases, "No science cases")
    if reviews is None:
        for row in cases.values():
            print(json.dumps({k: row[k] for k in ("case", "question", "answer")}, ensure_ascii=False))
        return
    require(reviews.is_file() and not reviews.is_symlink(), "Choose a regular review file")
    seen = set()
    matched = 0
    with reviews.open(encoding="utf-8-sig") as src:
        for i, line in enumerate(src, 1):
            try:
                data = json.loads(line)
                require(isinstance(data, dict), "Expected a review")
                key = data.pop("case", None)
                require(isinstance(key, str) and key in cases and key not in seen,
                        "Unknown or repeated case")
                seen.add(key)
                row = cases[key]
                require(not data.keys() & {"prior", "question", "answer"}, "Do not replace fixture data")
                result = check(dict(data, question=row["question"], answer=row["answer"], prior=row["prior"]))
                matched += result["verdict"] == row["expected"]
            except (ValueError, RecursionError):
                raise ValueError(f"Invalid science review at line {i}") from None
    print(json.dumps(dict(total=len(cases), matched=matched, mismatched=len(seen)-matched,
                          unrun=len(cases)-len(seen))))


CONVERSATIONS = {"first-lessons": "first_lessons.json", "continuity": "continuity.json",
                 "journeys": "journeys.json", "panel": "panel.json",
                 "return": "return.json"}


def conversations(suite):
    """Keep ordered messages together and the reviewer notes out of the tutor export."""
    data = json.loads(public(Path("tests") / CONVERSATIONS[suite]))
    require(isinstance(data, list) and data, f"Expected cases for {suite}")
    seen = set()
    for row in data:
        require(isinstance(row, dict) and all(isinstance(row.get(k), str) and row[k].strip()
                for k in ("id", "expect", "reject")), f"Incomplete rubric for {suite}")
        name, turns = row["id"], row.get("turns")
        require(re.fullmatch(r"[a-z][a-z0-9-]*", name) and name not in seen and
                row["expect"] != row["reject"] and isinstance(turns, list) and turns and
                all(isinstance(t, str) and t.strip() for t in turns), f"Invalid conversation {name}")
        seen.add(name)
        digest = hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()[:16]
        yield dict(case=f"{name}-{digest}", turns=turns)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "context", "lessons", "prompts", "rubric", "score",
                                           "science", "transfer", *CONVERSATIONS))
    parser.add_argument("--reviews", type=Path, help="Local reviewer decisions in JSON Lines")
    parser.add_argument("--cold", action="store_true", help="Separate invented rules and abstentions")
    parser.add_argument("--peer", type=Path, help="Independent judgments on the same replies")
    parser.add_argument("--group", choices=GROUPS, help="Primary collection")
    parser.add_argument("--flow", help="Decision, including shared cases, e.g. LF18")
    args = parser.parse_args()
    try:
        require(args.peer is None or args.action == "score" or
                (args.action in CONVERSATIONS and args.reviews),
                "Use --peer FILE with score or a conversation suite and --reviews")
        require(not args.cold or (args.action == "transfer" and args.reviews),
                "Use --cold with transfer --reviews FILE")
        if args.action in CONVERSATIONS:
            require(not (args.group or args.flow), "Conversations are outside the flow inventory")
            cases = list(conversations(args.action))
            if args.reviews:
                print(json.dumps(score(cases, args.reviews, args.peer)))
            else:
                for case in cases:
                    print(json.dumps(case, ensure_ascii=False))
            return 0
        if args.action in ("science", "transfer"):
            require(not (args.group or args.flow), "Use this benchmark without group or flow filters")
            if args.action == "science":
                science(args.reviews)
            else:
                transfer(args.reviews, args.cold)
            return 0
        if args.action == "lessons":
            require(not (args.group or args.flow or args.reviews),
                    "Use lessons without group, flow or review filters")
            for turn in list(lesson_turns()):
                print(json.dumps(turn, ensure_ascii=False))
            return 0
        if args.action == "context":
            require(args.group and not args.flow, "Use context with --group and without --flow")
        cases = [row for row in inventory()
                 if (not args.group or row["group"] == args.group)
                 and (not args.flow or args.flow in row["flows"])]
        require(cases, "No cases match that selection")
        require(bool(args.reviews) == (args.action == "score"), "Only score requires --reviews FILE")
        if args.action == "score":
            print(json.dumps(score(cases, args.reviews, args.peer)))
        elif args.action == "context":
            print(context(cases, args.group))
        elif args.action == "check":
            print(f"{len(cases)} cases, {sum(len(r['flows']) for r in cases)} references")
            print("Baseline audit", dict(Counter(r["before"] for r in cases)))
            print("Checked IDs, references and case structure. No tutor was run.")
        else:
            for row in cases:
                if args.action == "prompts":
                    row = {k: row[k] for k in ("case", "prompt")}
                print(json.dumps(row, ensure_ascii=False))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Benchmark error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
