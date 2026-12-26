"""Optional Mentor state transitions for a single authorized 0.4 Markdown course."""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

from academy import (course_files, course_from_records, fields, identity, number,
                     observation, prose_lines, read, replay, require)
from effectiveness import check_probe, labels, report
from quality import VERDICTS, check as check_review


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def split_notes(text):
    """Retain custom sections and fenced examples when editing the checkpoint."""
    lines = text.splitlines()
    starts = [(i - 1, line[3:].strip()) for i, line in prose_lines(lines) if line.startswith("## ")]
    parts = {}
    for index, (pos, key) in enumerate(starts):
        require(key and key not in parts, "Resolve duplicate checkpoint headings first")
        end = starts[index + 1][0] if index + 1 < len(starts) else len(lines)
        parts[key] = "\n".join(lines[pos + 1:end]).strip("\n")
    return parts


def bullet(data):
    return "\n".join(f"- {k}: {v}" for k, v in data.items())


def describe(event):
    return "### " + event["op"] + "\n" + bullet(
        {k.capitalize(): v for k, v in event.items() if k != "op"})


def parse_log(text):
    events = []
    for line in text.splitlines():
        if line.startswith("### "):
            events.append({"op": line[4:]})
        elif line.strip():
            key, sep, value = line[2:].partition(": ")
            require(events and line.startswith("- ") and sep and key.lower() not in events[-1],
                    "Verify the pending attempt log manually")
            events[-1][key.lower()] = value
    return events


def validate(event, required, optional=""):
    need = set(required.split())
    require(need <= event.keys() <= need | {"op", *optional.split()},
            "Check required and optional event fields")
    for value in event.values():
        require(isinstance(value, str) and value.strip() == value and value
                and value.splitlines() == [value] and "\x00" not in value,
                "Use nonempty single-line text")


class Lesson:
    def __init__(self, index, skills, seen=()):
        self.index = index
        self.skills = dict(skills)
        self.events = []
        self.task = {}
        self.hint = 0
        self.ids = set()
        self.items = set(seen)
        self.repeat = False
        self.mode = "ready"
        self.move = "No submission yet"
        self.verdict = None
        self.phases = [{}]
        self.observed = set()

    def can_judge(self):
        """Return whether this assessment has at least one usable observation."""
        return (self.mode == "assessment" and bool(self.observed)
                and any(int(row["Level"]) for _, row in self.phases[0].values()))

    def add(self, raw):
        require(isinstance(raw, dict), "Expected an event")
        e = dict(raw)
        op = e.get("op")
        if op == "start":
            require(not self.task or self.observed, "Record the current attempt first")
            require(self.mode != "assessment", "Protect the unfinished assessment")
            if self.mode == "evaluated":
                self.phases.append({})
            if e.get("mode") == "assessment":
                require(not self.task, "Start a new session before an assessment")
            self.observed.clear()
            validate(e, "id task criterion aids", "mode item")
            keys = labels(e)
            self.repeat = any(kind == "item" and (kind, value) in self.items
                              for kind, value in keys)
            self.same_prompt = bool(keys & self.items)
            self.items.update(keys)
            key = identity(e["id"])
            require(key not in self.ids, "Reuse move for revisions")
            require(all(old["task"].casefold() != e["task"].casefold()
                        for old in self.events if old["op"] == "start"),
                    "Use a fresh task for another attempt")
            self.ids.add(key)
            self.mode = e.get("mode", "practice")
            require(self.mode in ("practice", "assessment"), "Invalid starting mode")
            self.hint, self.task, self.move = 0, e, "No submission yet"
        elif op == "move":
            validate(e, "text")
            require(self.task and not self.observed, "No open unrecorded attempt")
            self.move = e["text"]
        elif op == "aid":
            e["hint"] = str(e.get("hint", ""))
            validate(e, "hint source")
            require(self.mode == "practice" and not self.observed, "Practice required before aid")
            self.hint = max(self.hint, number(e["hint"], 6, "hint"))
        elif op == "convert":
            validate(e, "")
            require(self.mode == "assessment" and not self.observed,
                    "Convert before recording the assessment")
            self.mode = "practice"
        elif op == "judge":
            validate(e, "result critique", "reviewer")
            require(e["result"].casefold() not in {"none", "pending", "n/a", "-", "—"},
                    "Give a completed decision")
            require(self.can_judge(),
                    "Need observed unaided assessment evidence")
            self.verdict = dict(Assessment="peer" if "reviewer" in e else "solo",
                                Challenge=self.task["task"], Result=e["result"], Critique=e["critique"])
            self.mode = "evaluated"
        elif op == "observe":
            require(self.mode != "evaluated", "Open separate practice after a verdict")
            require(self.task, "No open attempt")
            if "review" in e:
                report = e.pop("review")
                require("finding" not in e, "Do not override the review finding")
                e["finding"] = check_review(report)["verdict"]
                require(report["question"] == self.task["task"],
                        "The review must match this exact task")
            validate(e, "skill outcome evidence",
                     "transfer error retest resolved finding probe rubric access reasoning on gap")
            check_probe(e, self.task, self.hint, self.same_prompt)
            if "probe" in e and self.same_prompt:
                require(e["outcome"] in ("unknown", "recognized"),
                        "A repeated prompt cannot show independent application")
            if self.same_prompt and e["outcome"] == "transfer":
                require(False, "A repeated prompt cannot show independent transfer")
            key = identity(e["skill"])
            require(key not in self.observed, "Duplicate observation for this attempt")
            outcome = e["outcome"]
            levels = {"unknown": 0, "recognized": 1, "applied": 2 if self.hint else 3,
                      "transfer": 4}
            require(outcome in levels, "Invalid outcome")
            if "finding" in e:
                verdict = e["finding"]
                require(verdict in VERDICTS, "Invalid review finding")
                require(verdict != "unknown" or (outcome == "unknown" and "error" not in e),
                        "Missing evidence cannot establish a learner error or success")
                require(verdict == "yes" or levels[outcome] <= 1,
                        "Check each credited skill separately before awarding application")
            require(not self.repeat or levels[outcome] <= 1,
                    "Repeated item supports recognition at most. Use a fresh item for independence")
            require(("transfer" in e) == (outcome == "transfer") and
                    (outcome != "transfer" or not self.hint), "Transfer needs fresh unaided evidence")
            row = dict(Level=str(levels[outcome]), Hint=str(self.hint), Evidence=e["evidence"])
            for name in ("error", "retest", "resolved", "transfer"):
                if name in e:
                    row[name.capitalize()] = e[name]
            phase = self.phases[-1]
            previous = self.skills.get(key)
            current = observation(e["skill"], row, self.index, previous,
                                  self.mode == "assessment", None)
            if key in phase:
                earlier = phase[key][1]
                if "Error" in earlier:
                    require("Resolved" not in row, "Retest a new error in a fresh session")
                    for field in ("Error", "Retest"):
                        row.setdefault(field, earlier[field])
                if "Resolved" in earlier:
                    require(current.level >= 3 and not current.error,
                            "Close after recovery before more practice on this skill")
                    row["Resolved"] = earlier["Resolved"]
            if key not in phase or current.level:
                phase[key] = (e["skill"], row)
            if current.level or previous is None:
                self.skills[key] = current
            self.observed.add(key)
        else:
            raise ValueError("Unknown attempt event")
        self.events.append(e)

    def close(self, event, vault):
        validate(event, "goal teaching next reflection")
        require(self.task and self.observed, "No open attempt with recorded work")
        require(self.mode != "assessment", "Evaluation required before close")
        require(any(int(row["Level"]) for phase in self.phases for _, row in phase.values()),
                "No observed work")
        header = dict(Goal=event["goal"], Assessment="practice",
                      Teaching=event["teaching"], Next=event["next"])
        header.update(self.verdict or {})
        chunks = [f"# Session {self.index}", bullet(header)]
        for i, phase in enumerate(self.phases):
            if i:
                chunks.append("## After assessment")
            for name, row in phase.values():
                chunks.append(f"## Skill: {name}\n\n" + bullet(row))
        chunks.extend(["## Reflection", event["reflection"]])
        chunks.extend(map(describe, self.events))
        if vault:
            chunks.append("[Course](../Overview.md)")
        return "\n\n".join(chunks) + "\n"

    def pending(self):
        if not self.task:
            return {}
        t = self.task
        task = dict(Open=self.index, Mode=self.mode, Task=t["id"] + " · " + t["task"],
                    Criterion=t["criterion"], Aids=t["aids"], Hint=self.hint, Move=self.move)
        log = "\n\n".join(map(describe, self.events))
        if self.verdict:
            log = "- Verdict: " + self.verdict["Result"] + "\n\n" + log
            if self.mode == "practice":
                task["AfterExam"] = "yes"
        return {"Unfinished task": bullet(task), "Pending evidence": log}


def recorded_items(records):
    for text in records:
        header, _, reflection = text.partition("\n## Reflection\n")
        # A handwritten exam may have a Challenge but no attempt log.
        challenge = re.search(r"(?m)^- Challenge:[ \t]+(.+)$", header)
        if challenge:
            yield from labels({"task": challenge[1]})
        start = False
        for _, line in prose_lines(reflection.splitlines()):
            if line.startswith("#") or not line.strip():
                start = line == "### start"
            elif start and line.lower().startswith(("- item:", "- task:")):
                field, _, value = line[2:].partition(":")
                yield from labels({field.lower(): value.strip()})


def restore(parts, course, records):
    lesson = Lesson(course.number, course.skills, recorded_items(records))
    if course.state == "paused":
        text = parts.get("Pending evidence", "")
        if text.startswith("- Verdict: "):
            text = text.partition("\n")[2]
        for event in parse_log(text):
            lesson.add(event)
        require(lesson.task and all(parts.get(k) == v for k, v in lesson.pending().items()),
                "Manual pause or inconsistent log. Reconcile in Markdown before applying changes")
    return lesson


def revision(root, snapshot):
    return digest([str(root.resolve()), *snapshot])


def receipt(root, request, snapshot):
    """Bind the retry to the saved contents, excluding the receipt itself."""
    profile, checkpoint, records, vault = snapshot
    pattern = r"(?m)(^## Last transition\n\n- Receipt: )[0-9a-f]{64}$"
    clean, count = re.subn(pattern, r"\1", checkpoint)
    require(count == 1, "Verify the transition receipt in Markdown")
    return digest([request, revision(root, (profile, clean, records, vault))])


def next_turn(course, lesson, manual):
    """Keep the immediate decision separate from scheduling and prior verdicts."""
    if manual:
        return "reconcile"
    if lesson.mode == "assessment":
        if lesson.can_judge():
            return "await_verdict"
        return "repair_assessment" if lesson.observed else "protect_test"
    if lesson.mode == "evaluated":
        return "preserve_verdict"
    if lesson.mode == "practice":
        if lesson.observed:
            return "preserve_observation"
        return "resume_assisted" if lesson.hint else "resume_practice"
    if course.status == "completed":
        return "complete"
    if course.exam_due:
        return "offer_check"
    return "consider_check" if course.needs_decision else "continue"


def summary(root, snapshot, course, lesson, result):
    protocol = fields(split_notes(snapshot[1])["Protocol"].splitlines(),
                      ("Format",), ("Cadence", "Considered", "Check"))
    return dict(result=result, revision=revision(root, snapshot), after=course.number - 1,
                action=next_turn(course, lesson, result == "manual"),
                open=course.number if lesson.task else None, mode=lesson.mode,
                hint=lesson.hint, check="due" if course.exam_due else "none",
                considered=int(protocol.get("Considered", 0)), held=course.has_holds,
                evaluated=bool(lesson.verdict), assessment=course.assessment_status,
                consider=course.needs_decision, status=course.status)


@contextmanager
def lock(root, writing):
    if not writing:
        yield
        return
    path = root / ".academy-state.lock"
    try:
        path.mkdir(mode=0o700)
    except FileExistsError:
        raise ValueError("Another writer or interrupted lock. Verify before retrying") from None
    try:
        yield
    finally:
        path.rmdir()


def install(path, content, previous=None):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".academy-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as out:
            out.write(content)
            out.flush()
            os.fsync(out.fileno())
        if previous is None:
            os.link(tmp, path)  # Atomic create, never replace an existing session.
        else:
            require(read(path) == previous, "Concurrent edit. Reconcile first")
            os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)
    require(read(path) == content, "Write could not be verified")


def checked(snapshot):
    course = course_from_records(*snapshot)
    require(not course.problems and course.consider_after is not None,
            "Need a consistent format 0.4 course. Check --doctor or continue in Markdown")
    return course


def schedule(skills):
    return "\n".join(
        f"- {key} · session {s.observed} · interval {s.interval} · due {s.due}"
        + (f" · {s.error} · {s.retest}" if s.error else "")
        for key, s in skills.items())


def transition(root, request=None, apply=False):
    require(root.is_dir() and not root.is_symlink(), "Choose a real course folder")
    with lock(root, apply):
        actual = before = course_files(root)
        profile, checkpoint, records, vault = before
        # A previous close may have committed the session, but not NEXT.md.
        orphan = None
        if request and records and f"- After: {len(records) - 1}" in checkpoint.split("## ")[0].splitlines():
            orphan = records[-1]
            records = records[:-1]
            before = (profile, checkpoint, records, vault)
        course = checked(before)
        parts = split_notes(checkpoint)
        try:
            lesson = restore(parts, course, records)
        except ValueError:
            if request is not None or course.state != "paused":
                raise ValueError("Reconcile the manual pause in Markdown before writing") from None
            pause = fields(parts["Unfinished task"].splitlines(),
                           ("Mode", "Task", "Aids", "Criterion", "Hint", "Move"),
                           ("Open", "AfterExam"))
            status = summary(root, before, course, Lesson(course.number, course.skills), "manual")
            status.update(open=course.number, hint=int(pause["Hint"]), mode=pause["Mode"],
                          evaluated=course.mode == "evaluated")
            return status
        if request is None:
            return summary(root, before, course, lesson, "current")
        require(isinstance(request, dict) and
                {"revision", "events"} <= request.keys() <=
                {"revision", "events", "intent", "reported_hints"}
                and isinstance(request["events"], list) and request["events"], "Invalid request")
        intent = request.get("intent", "auto")
        require(intent in ("auto", "close", "pause", "update"), "Invalid intent")
        reports = request.get("reported_hints", [])
        require(isinstance(reports, list) and all(type(h) is int and 1 <= h <= 6 for h in reports),
                "Use levels 1 to 6 for newly reported hints")
        missing = reports.copy()
        if not orphan and "Last transition" in parts and request["revision"] != revision(root, before):
            if parts["Last transition"] == "- Receipt: " + receipt(root, request, before):
                return summary(root, before, course, lesson, "unchanged")
        require(request["revision"] == revision(root, before), "Stale revision. Read status first")
        require("Last transition" not in parts or
                re.fullmatch(r"- Receipt: [0-9a-f]{64}", parts["Last transition"]),
                "Move manual notes out of Last transition first")
        parts["Last transition"] = "- Receipt: " + "0" * 64
        protocol = fields(parts["Protocol"].splitlines(), ("Format",),
                          ("Cadence", "Considered", "Check"))
        note = None
        next_move = course.next_move
        for e in request["events"]:
            require(isinstance(e, dict), "Expected an event")
            op = e.get("op")
            if op == "consider":
                validate(e, "check")
                require(course.status == "active" and not lesson.task and
                        len(records) >= int(protocol.get("Considered", 0)) +
                        int(protocol.get("Cadence", 4)), "No routine decision due")
                require(e["check"] in ("due", "none"), "Invalid check")
                protocol["Considered"] = len(records)
                if e["check"] == "due":
                    protocol["Check"] = "due"
            elif op == "defer":
                validate(e, "")
                require(not lesson.task, "Resolve the current task before deferring a new check")
                protocol["Check"] = "due"
            elif op == "cancel":
                validate(e, "")
                require(not lesson.task and protocol.get("Check") == "due",
                        "No cancellable check")
                protocol["Check"] = "none"
            elif op in ("hold", "release"):
                validate(e, "skill until" if op == "hold" else "skill")
                lines = [line for line in parts.get("Review holds", "").splitlines()
                         if line.strip() and identity(line.partition(": ")[2]) != identity(e["skill"])]
                if op == "hold":
                    lines.append(f"- {e['until']}: {e['skill']}")
                parts["Review holds"] = "\n".join(lines)
            elif note:
                raise ValueError("Only one session per request")
            elif op == "close":
                note = lesson.close(e, vault)
                if lesson.verdict:
                    protocol["Check"] = "none"
                records = records + [note]
                next_move = e["next"]
                parts.pop("Unfinished task", None)
                parts.pop("Pending evidence", None)
                parts["Teaching notes"] = (parts.get("Teaching notes", "") +
                                           f"\n- Session {course.number} · {e['teaching']}").strip()
                lesson = Lesson(course.number + 1, {})
            else:
                if course.status == "completed" and not lesson.verdict and not lesson.task:
                    require(op == "start" and e.get("mode") == "assessment",
                            "Agree on reopening or maintenance before new practice")
                lesson.add(e)
                if e["op"] == "convert":
                    protocol["Check"] = "due"
                if e["op"] == "aid" and int(e["hint"]) in missing:
                    missing.remove(int(e["hint"]))
        require(not missing, "Record every newly reported hint as an aid with its own source")
        if intent == "close":
            require(note, "Requested close missing. Check the actual submission and criterion")
        elif intent in ("pause", "update"):
            require(not note, "No session closure requested")
            require(intent != "pause" or lesson.task, "Pause needs an open task")
        parts["Protocol"] = bullet(protocol)
        require(orphan is None or note == orphan, "Interrupted close differs. Reconcile manually")
        parts.update(lesson.pending())
        head = bullet(dict(After=len(records), State="paused" if lesson.task else "ready",
                           Next="Resume the open attempt" if lesson.task else next_move))
        if note:
            require("Scheduled reviews" not in parts or
                    parts["Scheduled reviews"] == schedule(course.skills),
                    "Reconcile edited Scheduled reviews before updating")
            skills = dict(course.skills)
            replay(note, course.number, skills)
            parts["Scheduled reviews"] = schedule(skills)
        updated = "# Course checkpoint\n\n" + head + "\n"
        for name, body in parts.items():
            updated += f"\n## {name}\n\n{body}\n"
        token = receipt(root, request, (profile, updated, records, vault))
        prefix = "## Last transition\n\n- Receipt: "
        updated = updated.replace(prefix + "0" * 64, prefix + token)
        after = (profile, updated, records, vault)
        course = checked(after)
        restore(parts, course, records)
        if apply:
            require(course_files(root) == actual, "Course changed. Retry with current status")
            if note and orphan is None:
                folder = root / "sessions"
                folder.mkdir(exist_ok=True)
                require(not folder.is_symlink(), "Unsafe sessions directory")
                install(folder / f"{len(records):04d}.md", note)
            require(course_files(root) == (profile, checkpoint, records, vault),
                    "History changed before checkpoint. Reconcile first")
            install(root / "NEXT.md", updated, checkpoint)
        result = summary(root, after, course, lesson, "saved" if apply else "preview")
        if not apply:
            result["revision"] = request["revision"]
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--preview", action="store_true")
    group.add_argument("--apply", action="store_true")
    group.add_argument("--effectiveness", action="store_true")
    args = parser.parse_args()
    try:
        if args.effectiveness:
            snapshot = course_files(args.course)
            print(json.dumps(report(checked(snapshot), snapshot[2])))
            return 0
        event = json.load(sys.stdin) if args.preview or args.apply else None
        require(isinstance(event, dict) or not (args.preview or args.apply), "Invalid input")
        print(json.dumps(transition(args.course, event, args.apply)))
    except (OSError, UnicodeError, RecursionError, json.JSONDecodeError):
        print("Read or write incomplete. Check saved records before retrying.", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
