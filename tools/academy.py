"""Read local SenPai Academy Markdown records. No model, network or file writes."""

import argparse
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path
import re
import sys
from typing import Optional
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
    observed: int
    evidence: str
    choice: str = "active"
    held: bool = False


def observation(name, entry, session, previous, exam, prior):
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
    if prior and min(level, prior.level) >= 3:
        gap = min(8, max(gap, 2 * prior.interval))
    if error:
        gap = 1
    return Skill(name, level, hint, gap, session + gap, error, retest,
                 session, entry["Evidence"])


def prose_lines(lines):
    """Yield numbered Markdown lines outside fenced examples."""
    fence = None
    for pos, line in enumerate(lines, 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"[ \t]*", line):
                fence = None
            continue
        opening = re.match(r" {0,3}(\x60{3,}|~{3,})", line)
        if opening:
            mark = opening[1]
            fence = re.escape(mark[0]) + "{%d,}" % len(mark)
        else:
            yield pos, line


def sections(lines):
    current = ""
    parts = {current: []}
    for _, line in prose_lines(lines):
        if line.startswith("## "):
            current = line[3:].strip()
            parts.setdefault(current, [])
        else:
            parts[current].append(line)
    return parts


def identity(name):
    require(name and not name.startswith("["), "Missing skill name")
    require(not any(unicodedata.category(c) == "Cc" for c in name),
            "Control character in skill name")
    return unicodedata.normalize("NFC", name).casefold()


def replay(text, session, skills, history=None):
    lines = text.splitlines()
    require(lines and lines[0] == f"# Session {session}", "Incorrect session heading")
    header_lines = []
    current = header_lines
    phases = [[]]
    reflection = []
    for pos, line in enumerate(lines[1:], 2):
        if line == "## Reflection":
            for offset, note in prose_lines(lines[pos:]):
                require(not re.match(r"^ {0,3}##\s+(?:Skill:|Reflection\b|After assessment\b)", note),
                        f"line {pos + offset}: misplaced record heading after Reflection")
                reflection.append(note)
            break
        if line == "## After assessment":
            require(len(phases) == 1 and phases[0], "Expected one completed assessment first")
            phases.append([])
            current = []
        elif line.startswith("## Skill: "):
            name = line[len("## Skill: "):].strip()
            current = []
            phases[-1].append((name, current))
        else:
            require(phases[-1] or len(phases) == 1 or not line.strip(),
                    "Expected skill after assessment")
            current.append(line)

    header = fields(header_lines, ("Goal", "Assessment", "Teaching", "Next"),
                    ("Challenge", "Result", "Critique"))
    require(header["Assessment"] in ("practice", "solo", "peer"), "Unknown assessment")
    exam = header["Assessment"] != "practice"
    if exam:
        require(all(k in header for k in ("Challenge", "Result", "Critique")),
                "Incomplete assessment")
    require(exam or len(phases) == 1, "After assessment requires an evaluation")
    changes = {}
    for index, blocks in enumerate(phases):
        require(blocks, "No observations")
        graded = exam and index == 0
        phase = {}
        labels = set()
        for name, block in blocks:
            label = identity(name)
            require(label not in labels, "Repeated skill")
            labels.add(label)
            entry = fields(block, ("Level", "Hint", "Evidence"),
                           ("Id", "Transfer", "Error", "Retest", "Resolved"))
            key = identity(entry.get("Id", name))
            require(key not in phase, "Repeated skill")
            # Carry open errors across phases, but advance the interval only once.
            prior = skills.get(key)
            latest = changes.get(key, prior)
            phase[key] = observation(name, entry, session, latest, graded, prior)
        if graded:
            require(any(s.level for s in phase.values()), "No evaluated attempt in assessment")
        # Validate this phase on its own. An unavailable attempt cannot pass
        # an exam using older evidence or move the last observed review date.
        for key, result in phase.items():
            if history is not None:
                stage = "later practice" if index else header["Assessment"]
                history.append((key, stage, result))
            if result.level or (key not in skills and key not in changes):
                changes[key] = result
    skills.update(changes)
    return header, reflection


def parse(text, session, skills):
    """Compatibility entry point for callers that only need the assessment flag."""
    header, _ = replay(text, session, skills)
    return header["Assessment"] != "practice"


@dataclass(frozen=True)
class Milestone:
    text: str
    done: bool


@dataclass(frozen=True)
class Course:
    number: int
    state: str
    exam: Optional[int]
    skills: dict
    next_move: str
    title: str
    goals: tuple
    milestones: tuple
    modern: bool
    mode: str
    problems: tuple
    warnings: tuple
    consider_after: Optional[int] = None
    status: str = "active"
    reviews_paused: bool = False

    @property
    def ordered(self):
        return sorted(self.skills.values(), key=lambda s: (
            s.choice != "active", not s.error, s.due, s.name))

    def in_queue(self, skill):
        return self.status != "completed" and skill.choice in ("active", "maintenance")

    def reviewing(self, skill):
        return self.in_queue(skill) and not skill.held

    @property
    def has_holds(self):
        return self.reviews_paused or any(s.held for s in self.skills.values())

    @property
    def show_next_move(self):
        return (self.status != "completed" and
                (self.state == "paused" or (self.status == "active" and not self.has_holds)))

    @property
    def due(self):
        return [s for s in self.ordered if self.reviewing(s) and s.due <= self.number]

    @property
    def exam_due(self):
        return self.exam is not None and self.number >= self.exam

    @property
    def needs_decision(self):
        return (self.status == "active" and self.consider_after is not None
                and self.number - 1 >= self.consider_after)

    @property
    def withhold_cues(self):
        return self.mode in ("assessment", "uncertain") or (
            self.mode != "evaluated" and self.exam_due)

    @property
    def assessment_status(self):
        if self.mode == "uncertain":
            return "status unclear, verify checkpoint"
        if self.mode == "evaluated":
            return "evaluated, pending close"
        if self.mode == "assessment":
            return "in progress"
        if self.exam_due:
            return "due now"
        if self.status != "active":
            return "on request"
        if self.consider_after is not None:
            if self.needs_decision:
                return "consider now"
            return f"consider after {self.consider_after} completed sessions"
        return f"in session {self.exam}"


def check_pause(parts, problems, adaptive, after):
    """Strict checks are opt-in. Older checkpoints can contain free text."""
    try:
        optional = ("AfterExam", "Open") if adaptive else ("AfterExam",)
        pause = fields(parts.get("Unfinished task", []),
                       ("Mode", "Task", "Aids", "Criterion", "Hint", "Move"), optional)
        if "Open" in pause:
            require(pause["Open"] == str(int(after) + 1), "Open must be After + 1")
        require(pause["Mode"] in ("practice", "assessment", "evaluated"), "Invalid Mode")
        hint = number(pause["Hint"], 6, "Hint")
        require(pause["Mode"] == "practice" or hint == 0, "Aided assessment must be practice")
        if "AfterExam" in pause:
            require(pause["Mode"] == "practice" and pause["AfterExam"] == "yes",
                    "AfterExam is only for practice after an evaluation")
        # A verdict must survive both the pause at grading and any later coaching.
        evaluated = pause["Mode"] == "evaluated" or "AfterExam" in pause
        if adaptive:
            verdicts = [line for line in parts.get("Pending evidence", [])
                        if line.startswith("- Verdict:")]
            if evaluated:
                try:
                    decision = fields(verdicts, ("Verdict",))["Verdict"]
                    require(decision.casefold() not in {"none", "pending", "n/a", "-", "—"},
                            "Verdict must give the completed decision")
                except ValueError as exc:
                    raise ValueError(f"Pending evidence must retain one Verdict: {exc}") from exc
            elif pause["Mode"] == "assessment" and verdicts:
                raise ValueError("An open assessment cannot already have a Verdict")
            elif pause["Mode"] == "practice" and verdicts:
                raise ValueError("Practice with a retained Verdict needs AfterExam: yes. "
                                 "Verify the original evaluation before resuming.")
    except ValueError as exc:
        problems.append(f"NEXT.md: unfinished task: {exc}")
        return "uncertain"  # Withhold cues when the mode is uncertain.
    return "evaluated" if evaluated else pause["Mode"]


def review_holds(lines, skills):
    """Filter offers without changing observed evidence or the original due dates."""
    today = date.today()
    held = set()
    for line in lines:
        if not line.strip():
            continue
        match = re.fullmatch(r"- (return|[0-9]{4}-[0-9]{2}-[0-9]{2}): (.+)", line)
        require(match, "Use '- return: skill-id' or '- YYYY-MM-DD: *' under Review holds")
        until, target = match.groups()
        key = identity(target.strip())
        require(key == "*" or key in skills, "Unknown skill in Review holds")
        if until == "return" or today < date.fromisoformat(until):
            held.add(key)
    return held


def course_files(root):
    require(root.is_dir() and not root.is_symlink(), "Choose a course folder")
    profile = read(root / "PROFILE.md")
    checkpoint = read(root / "NEXT.md")
    in_vault = root.resolve().parent.name == "Courses"
    history = root / "sessions"
    require(not history.is_symlink() and (not history.exists() or history.is_dir()),
            "Unsafe sessions directory")
    records = list(history.glob("*.md"))
    require(all(re.fullmatch(r"[0-9]{4,}\.md", p.name) for p in records),
            "Unexpected Markdown filename in sessions")
    records.sort(key=lambda p: int(p.stem))
    for i, path in enumerate(records, 1):
        require(path.name == f"{i:04d}.md", f"Expected session {i:04d}.md")
    return profile, checkpoint, [read(p) for p in records], in_vault


def load_course(root, history_rows=None):
    return course_from_records(*course_files(root), history_rows, root.name)


def course_from_records(profile_text, checkpoint_text, records, in_vault, history_rows=None,
                        fallback_title="Course"):
    """Use the same validation for saved records and proposed transitions."""
    profile = profile_text.splitlines()
    require(any(line.strip() for line in profile), "Empty profile")
    title = profile[0][2:].strip() if profile[0].startswith("# ") else fallback_title
    milestones = tuple(Milestone(m[2].strip(), m[1].lower() == "x")
                       for line in sections(profile).get("Milestones", [])
                       if (m := re.fullmatch(r"- \[([ xX])\] (.+)", line)))
    checkpoint = checkpoint_text.splitlines()
    require(checkpoint and checkpoint[0] == "# Course checkpoint", "Invalid checkpoint")
    stop = next((i for i, line in enumerate(checkpoint) if line.startswith("## ")),
                len(checkpoint))
    state = fields(checkpoint[1:stop], ("After", "State", "Next"))
    require(state["State"] in ("ready", "paused"), "Invalid state")
    parts = sections(checkpoint[stop:])
    modern = "Protocol" in parts
    adaptive = False
    if modern:
        protocol = fields(parts["Protocol"], ("Format",), ("Cadence", "Considered", "Check"))
        adaptive = protocol["Format"] == "0.4"
        require(adaptive or protocol == {"Format": "0.3"}, "Unsupported course format")
    problems, warnings = [], []
    mode = ""
    if state["State"] == "paused":
        if modern:
            mode = check_pause(parts, problems, adaptive, state["After"])
        else:
            warnings.append("Legacy pause: verify task, last move, highest help, aids and mode manually.")
    elif modern and any(s.strip() for key in ("Unfinished task", "Pending evidence")
                        for s in parts.get(key, [])):
        problems.append("NEXT.md: ready checkpoint still contains pending work")
        mode = "uncertain"
    skills, goals = {}, []
    last_exam = 0
    for i, text in enumerate(records, 1):
        path = Path(f"{i:04d}.md")
        try:
            header, reflection = replay(text, i, skills, history_rows)
            goals.append(header["Goal"])
            if header["Assessment"] != "practice":
                last_exam = i
            elif adaptive and "Result" in header:
                # Resolving an inconsistent record needs the original attempt.
                # Do not silently promote a practice session to an assessment.
                problems.append(f"{path.name}: practice contains an assessment Result. "
                                "Verify the original verdict and help before continuing.")
                mode = "uncertain"
            if not any(line.strip() for line in reflection):
                (problems if modern else warnings).append(f"{path.name}: missing reflection")
            if in_vault and not any(
                    re.search(r"\[[^\]]+\]\(\.\./Overview\.md\)", line) for line in reflection):
                (problems if modern else warnings).append(f"{path.name}: missing overview link")
        except ValueError as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    require(state["After"] == str(len(records)), "Checkpoint and history disagree")
    exam, consider_after, status = last_exam + 4, None, "active"
    holds = set()
    if not modern and state["State"] == "paused" and len(records) + 1 < exam:
        # Old checkpoints use a prose practice marker. Unknown pauses may be
        # early exams. Keep generated views neutral until the Mentor verifies.
        unfinished = "\n".join(parts.get("Unfinished task", [])).strip()
        if not re.search(r"(?:^|\s)(?:This is practice\.|- Mode: practice)$", unfinished):
            mode = "uncertain"
    if adaptive:
        statuses = [line.partition(":")[2].strip() for _, line in prose_lines(profile)
                    if line.startswith("- Course status:")]
        require(len(statuses) <= 1, "Repeated Course status")
        if statuses:
            status = statuses[0]
            require(status in ("active", "completed", "maintenance"), "Invalid Course status")
        selected = set()
        for line in sections(profile).get("Review choices", []):
            if not line.strip():
                continue
            match = re.fullmatch(r"- (active|maintenance|dormant|archived): (.+)", line)
            require(match, "Expected '- state: skill-id' under Review choices")
            key = identity(match[2].strip())
            require(key in skills and key not in selected, "Unknown or repeated review skill")
            selected.add(key)
            skills[key] = replace(skills[key], choice=match[1])
        holds = review_holds(parts.get("Review holds", []), skills)
        for key in skills:
            if "*" in holds or key in holds:
                skills[key] = replace(skills[key], held=True)
        # A periodic decision is independent of an actual, outstanding test.
        cadence = protocol.get("Cadence", "4")
        considered = protocol.get("Considered", "0")
        require(re.fullmatch(r"[1-9][0-9]{0,3}", cadence), "Invalid Cadence")
        require(re.fullmatch(r"0|[1-9][0-9]*", considered)
                and int(considered) <= len(records), "Invalid Considered")
        require(protocol.get("Check", "none") in ("none", "due"), "Invalid Check")
        consider_after = int(considered) + int(cadence)
        if len(records) > consider_after:
            warnings.append(f"Verify the last assessment decision after session {consider_after}. "
                            "No later consideration is recorded. No test scheduled by this warning.")
        exam = len(records) + 1 if protocol.get("Check") == "due" else None
    if modern and not milestones and status == "active":
        warnings.append("No roadmap yet. Agree on a first milestone when ready.")
    return Course(len(records) + 1, state["State"], exam, skills,
                  state["Next"], title, tuple(goals), milestones, modern, mode,
                  tuple(problems), tuple(warnings), consider_after, status, "*" in holds)


def inspect(root):
    course = load_course(root)
    return course.number, course.state, course.exam, course.skills


LEVELS = ("Unknown", "Studied", "Assisted", "Independent", "Transfer")


def safe_text(value):
    return "".join(c if c.isprintable() or c == "\u200c" else " " for c in value)


def diagram(course):
    """Emit a copyable, linear plan. Never interpolate Markdown as graph syntax."""
    lines = ["```mermaid", "flowchart TD"]
    if course.withhold_cues:
        label = "Verify assessment status" if course.mode == "uncertain" else "Independent assessment"
        lines.append(f'    A["{label}"]')
    else:
        for i, step in enumerate(course.milestones, 1):
            # Keep identifiers, edges and styles entirely under our control.
            label = "".join(c if c.isalnum() or c in " ,.-،\u200c" or
                            unicodedata.category(c).startswith("M") else " " for c in step.text)
            label = " ".join(label.split())[:90]
            mark = "Done" if step.done else "Planned"
            lines.append(f'    M{i}["{i}. {mark} · {label}"]')
            if i > 1:
                lines.append(f"    M{i - 1} --> M{i}")
            if step.done:
                lines.append(f"    style M{i} fill:#dcfce7,stroke:#15803d,color:#14532d")
    return "\n".join([*lines, "```"])


def next_action(course):
    """Return one safe suggestion. The Mentor makes the educational judgment."""
    if course.mode == "uncertain":
        return "Verify checkpoint before continuing."
    if course.status == "completed" and course.mode != "assessment":
        return "Study complete. Ongoing reviews are off."
    if course.state == "paused":
        return "Resume the pending attempt or evaluation first."
    if course.exam_due:
        return "Offer an independent check before targeted coaching."
    if course.needs_decision:
        return "Assessment · consider now whether new evidence is needed."
    if course.reviews_paused:
        return "Review suggestions paused."
    due = course.due
    if due:
        return "Optional review · " + safe_text(due[0].name)
    if course.has_holds:
        return "Review deferred. No other review due."
    if course.status == "maintenance":
        return "Maintenance · no review due."
    return safe_text(course.next_move)


def progress(course, detailed):
    number = course.number
    status = course.assessment_status
    print(f"Session {number} ({course.state}) | assessment {status}")
    if course.consider_after is not None:
        print(f"Course status: {course.status}")
    if detailed:
        steps = course.milestones
        if steps:
            print(f"{sum(m.done for m in steps)}/{len(steps)} milestones checked in the plan")
        else:
            print("No milestones set yet.")
    if course.withhold_cues:
        if course.mode == "uncertain":
            print("Review details withheld. Verify checkpoint before continuing.")
        elif course.status == "completed":
            print("Review details withheld. Study complete. Ongoing reviews are off.")
        else:
            print("Review details withheld. Resume unfinished work first, otherwise offer the challenge.")
        return
    if detailed:
        for step in steps:
            print(("[x] " if step.done else "[ ] ") + safe_text(step.text))
        if course.show_next_move:
            print("Next · " + safe_text(course.next_move))
        elif course.has_holds and course.status != "completed":
            print("Next · " + next_action(course))
        print("Latest evidence")
        if not course.skills:
            print("No completed attempts yet.")
    if course.status == "completed":
        print("Study complete. Ongoing reviews are off.")
    for s in course.ordered:
        tag = "open error" if s.error else "due" if s.due <= number else "upcoming"
        level = f"{LEVELS[s.level]} in session {s.observed}" if detailed else f"level {s.level}"
        when = f"{s.due} ({tag})" if course.reviewing(s) else "off"
        if s.held and course.in_queue(s):
            when = f"{s.due} (deferred)"
        print(f"{safe_text(s.name)} | {level} | hint {s.hint} | review {when}")
        if detailed:
            print("  " + safe_text(s.evidence))


def evidence_view(course, history, heatmap):
    """Keep unknown observations and both phases visible without changing scheduling."""
    if course.withhold_cues:
        print("Evidence withheld pending assessment or checkpoint verification.")
        return
    if not history:
        print("No completed observations yet.")
        return
    if not heatmap:
        print("Session | Phase | Skill | Evidence level | Help | Observation")
        for _, phase, s in history:
            print(f"{s.observed} | {phase} | {safe_text(s.name)} | {LEVELS[s.level]} | "
                  f"H{s.hint} | {safe_text(s.evidence)}")
        return

    symbols = "?SAIT"
    print(" · ".join(f"{code} {level}" for code, level in zip(symbols, LEVELS)))
    print("- No entry · / separates evaluation and later practice")
    cells = {}
    for key, _, s in history:
        cells.setdefault((key, s.observed), []).append(symbols[s.level])
    sessions = range(1, course.number)
    print("Skill | " + " | ".join(map(str, sessions)))
    for key, skill in course.skills.items():
        row = ("/".join(cells.get((key, i), ("-",))) for i in sessions)
        print(safe_text(skill.name) + " | " + " | ".join(row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", type=Path, default=Path(".academy"), nargs="?")
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--doctor", action="store_true", help="Check pause and lesson structure")
    view.add_argument("--progress", action="store_true", help="Show plan and latest evidence")
    view.add_argument("--next", action="store_true", help="Suggest one next move without changing records")
    view.add_argument("--mermaid", action="store_true", help="Print a Markdown roadmap")
    view.add_argument("--history", action="store_true", help="Show observations in session order")
    view.add_argument("--heatmap", action="store_true", help="Compare evidence by skill and session")
    args = parser.parse_args()
    try:
        history = [] if args.history or args.heatmap else None
        course = load_course(args.course, history)
        if args.doctor:
            for warning in course.warnings:
                print(f"Warning · {warning}")
            for problem in course.problems:
                print(f"Error · {problem}", file=sys.stderr)
            if course.problems:
                return 1
            print(f"OK · {len(course.goals)} completed · {len(course.warnings)} warnings")
        elif history is not None:
            evidence_view(course, history, args.heatmap)
        elif args.next:
            print(next_action(course))
        elif args.mermaid:
            require(course.milestones or course.withhold_cues,
                    "No milestones set yet. Use a checklist under ## Milestones in PROFILE.md.")
            print(diagram(course))
        else:
            progress(course, args.progress)
    except (ValueError, OSError) as exc:
        print(f"Check your records: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
