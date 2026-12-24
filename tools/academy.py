"""Read local SenPai Academy Markdown records. No model, network or file writes."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys
import unicodedata


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path):
    require(not path.is_symlink() and path.is_file(), f"Missing or unsafe file: {path.name}")
    return path.read_text(encoding="utf-8-sig")


def fields(lines, required, optional=()):
    values = {}
    for line in lines:
        if not line.strip():
            continue
        match = re.fullmatch(r"- ([A-Za-z]+):[ \t]+(.+)", line)
        require(match, "Expected one '- Label: value' per line")
        key, value = match.groups()
        require(key in required or key in optional, f"Unexpected field: {key}")
        require(key not in values, f"Repeated field: {key}")
        require(value.strip() and not re.fullmatch(r"\[[^\]\[]*\]", value.strip()),
                f"Empty or placeholder value: {key}")
        values[key] = value.strip()
    for key in required:
        require(key in values, f"Missing field: {key}")
    return values


def number(raw, highest, label):
    require(raw in [str(i) for i in range(highest + 1)], f"Invalid {label}")
    return int(raw)


@dataclass(frozen=True)
class Skill:
    name: str
    level: int
    hint: int
    interval: int
    due: int
    error: str
    retest: str


def observation(name, lines, session, previous, exam):
    entry = fields(lines, ("Level", "Hint", "Evidence"),
                   ("Transfer", "Error", "Retest", "Resolved"))
    level = number(entry["Level"], 4, "Level")
    hint = number(entry["Hint"], 6, "Hint")
    require(not exam or hint == 0, "Aided assessment must be practice")
    require(level < 3 or not hint, "Independent work cannot include hints")
    require(level != 2 or hint, "Assisted work needs a hint level")
    require(level != 4 or "Transfer" in entry, "Missing transfer evidence")
    require(("Error" in entry) == ("Retest" in entry), "Pair Error with Retest")
    error = previous.error if previous else ""
    retest = previous.retest if previous else ""
    if "Resolved" in entry:
        require(error and level >= 3 and "Error" not in entry,
                "Recovery needs an earlier open error and a fresh independent success")
        error, retest = "", ""
    if "Error" in entry:
        error, retest = entry["Error"], entry["Retest"]
    gap = (1, 1, 1, 2, 4)[level]
    if previous and min(level, previous.level) >= 3:
        gap = min(8, max(gap, 2 * previous.interval))
    if error:
        gap = 1
    return Skill(name, level, hint, gap, session + gap, error, retest)


def parse(text, session, skills):
    lines = text.splitlines()
    require(lines and lines[0] == f"# Session {session}", "Incorrect session heading")
    blocks = [[]]
    names = []
    for line in lines[1:]:
        if line == "## Reflection":
            break
        if line.startswith("## Skill: "):
            name = line[len("## Skill: "):].strip()
            require(name and not name.startswith("["), "Missing skill name")
            require(not any(unicodedata.category(c) == "Cc" for c in name),
                    "Control character in skill name")
            names.append(name)
            blocks.append([])
        else:
            blocks[-1].append(line)
    header = fields(blocks[0], ("Goal", "Assessment", "Teaching", "Next"),
                    ("Challenge", "Result", "Critique"))
    require(header["Assessment"] in ("practice", "solo", "peer"), "Unknown assessment")
    exam = header["Assessment"] != "practice"
    if exam:
        require(all(k in header for k in ("Challenge", "Result", "Critique")),
                "Incomplete assessment")
    require(names, "No observations")
    changes = {}
    for name, block in zip(names, blocks[1:]):
        key = unicodedata.normalize("NFC", name).casefold()
        require(key not in changes, "Repeated skill")
        changes[key] = observation(name, block, session, skills.get(key), exam)
    skills.update(changes)
    return exam


def inspect(root):
    require(root.is_dir() and not root.is_symlink(), "Choose a course folder")
    require(read(root / "PROFILE.md").strip(), "Empty profile")
    checkpoint = read(root / "NEXT.md").splitlines()
    require(checkpoint and checkpoint[0] == "# Course checkpoint", "Invalid checkpoint")
    stop = next((i for i, line in enumerate(checkpoint) if line.startswith("## ")),
                len(checkpoint))
    state = fields(checkpoint[1:stop], ("After", "State", "Next"))
    require(state["State"] in ("ready", "paused"), "Invalid state")
    history = root / "sessions"
    require(not history.is_symlink() and (not history.exists() or history.is_dir()),
            "Unsafe sessions directory")
    records = list(history.glob("*.md"))
    require(all(re.fullmatch(r"[0-9]{4,}\.md", p.name) for p in records),
            "Unexpected Markdown filename in sessions")
    skills = {}
    last_exam = 0
    for i, path in enumerate(sorted(records, key=lambda p: int(p.stem)), start=1):
        require(path.name == f"{i:04d}.md", f"Expected session {i:04d}.md")
        try:
            if parse(read(path), i, skills):
                last_exam = i
        except ValueError as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    require(state["After"] == str(len(records)), "Checkpoint and history disagree")
    return len(records) + 1, state["State"], last_exam + 4, skills


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", type=Path, default=Path(".academy"), nargs="?")
    args = parser.parse_args()
    try:
        session, state, exam, skills = inspect(args.course)
    except (ValueError, OSError) as exc:
        print(f"Check your records: {exc}", file=sys.stderr)
        return 1
    print(f"Session {session} ({state}) | assessment " +
          ("due now" if session >= exam else f"in session {exam}"))
    for s in sorted(skills.values(), key=lambda s: (not s.error, s.due, s.name)):
        tag = "open error" if s.error else "due" if s.due <= session else "upcoming"
        print(f"{s.name} | level {s.level} | hint {s.hint} | review {s.due} ({tag})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
