"""Build a linked Markdown study vault. Python 3.9+, standard library only."""

import argparse
import hashlib
import html
import os
from pathlib import Path
import re
import sys
import tempfile

from academy import LEVELS, diagram, load_course, next_action, read, require


def slug(value):
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) and len(value) <= 64
            and not re.fullmatch(r"con|prn|aux|nul|com\d|lpt\d", value),
            "Use a short lowercase course ID, e.g. french-101.")
    return value


def plain(value):
    # Prevent a lesson field from injecting links, embeds or table cells.
    text = html.escape(value.strip(), quote=False)
    return re.sub(r"([\\|*_\[\]#\x60~$])", lambda m: f"&#{ord(m[0])};", text)


def folders(path):
    require(not path.is_symlink() and (not path.exists() or path.is_dir()),
            f"Choose a real directory for {path.name}.")


def contains(folder, path):
    # Compare directory identities as well as handling case-insensitive filesystems.
    return folder.exists() and any(parent.exists() and parent.samefile(folder)
                                   for parent in (path, *path.parents))


def dashboard(content):
    body = content.rstrip() + "\n"
    digest = hashlib.sha256(body.encode()).hexdigest()
    return body + f"\n<!-- academy-index {digest} -->\n"


def unchanged(path):
    require(not path.is_symlink(), f"Refusing a linked index: {path}")
    if not path.exists():
        return None
    content = read(path)
    body = content.rpartition("\n<!-- academy-index ")[0]
    require(body and dashboard(body) == content,
            f"Local edits or an unmanaged file at {path}. Preserve it before rebuilding.")
    return content


def write(path, content, previous):
    if previous is None:
        with path.open("x", encoding="utf-8", newline="\n") as f:
            f.write(content)
        return
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8",
                                     newline="\n", delete=False) as f:
        tmp = Path(f.name)
        f.write(content)
    try:
        require(unchanged(path) == previous, f"Concurrent edit at {path}")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def course_page(course):
    record = load_course(course)
    number, state, skills = record.number, record.state, record.skills
    testing = record.withhold_cues
    name = f"Course · {course.name}" if testing else plain(record.title)
    lessons = []
    for i in range(number - 1, 0, -1):
        path = f"sessions/{i:04d}.md"
        title = f"Lesson {i:02d}" if testing else f"{i:02d} · {plain(record.goals[i - 1])}"
        lessons.append(f"- [{title}]({path})")
    due = len(record.due)
    label = "Resume" if state == "paused" else "Start"
    action = f"{label} session {number}"
    short = f"{label} {number}"
    if record.status != "active" and (state == "ready" or
                                      (record.status == "completed" and record.mode != "assessment")):
        action = short = "Completed" if record.status == "completed" else "Maintenance"
    metadata = [f"course_status: {record.status}"] if record.consider_after is not None else []
    page = [
        "---", "tags:", "  - academy/course", f"course_id: \"{course.name}\"",
        f"completed: {number - 1}", f"reviews_due: {due}", f"status: {state}", *metadata, "---",
        "", f"# {name}", "", "[All courses](../../Home.md) · [Plan](PROFILE.md) · "
        f"[{action}](NEXT.md)", "",
    ]
    if not testing:
        if record.show_next_move:
            page += [f"> [!tip] {label} here", f"> {plain(record.next_move)}", ""]
        else:
            page += [plain(next_action(record)), ""]
        if record.modern:
            page += ["## Milestones", ""]
            if record.milestones:
                done = sum(item.done for item in record.milestones)
                page += [f"{done} of {len(record.milestones)} completed. "
                         "This counts steps in your plan. Skill evidence is tracked separately.", ""]
                # Inline code keeps the marks readable without making this index editable.
                for item in record.milestones:
                    mark = "`[x]` Done" if item.done else "`[ ]` Planned"
                    page.append(f"- {mark} · {plain(item.text)}")
                if len(record.milestones) > 1:
                    page += ["", "> [!example]- Roadmap",
                             *("> " + line for line in diagram(record).splitlines())]
            elif record.status == "active":
                page.append("Add a milestone and its success criterion to [your plan](PROFILE.md).")
            page.append("")
    prefix = "Combined challenge " if record.consider_after is None else "Assessment · "
    schedule = prefix + record.assessment_status + "."
    page += [
        "## Lessons", "", *(lessons or ["Your first completed lesson will appear here."]),
        "", "## Review", "", schedule,
    ]
    if skills and not testing:
        page += ["", "| Skill | Evidence | Review |", "| --- | --- | --- |"]
        for s in record.ordered:
            level = LEVELS[s.level]
            if record.modern:
                level += f" · [Lesson {s.observed}](sessions/{s.observed:04d}.md)"
            when = "Now" if number >= s.due else f"Session {s.due}"
            if not record.reviewing(s):
                when = "Off"
            if s.held and record.in_queue(s):
                when = f"Deferred · due {s.due}"
            page.append(f"| {plain(s.name)} | {level} | {when} |")
        for s in skills.values():
            if s.error and record.status == "active" and record.reviewing(s):
                page += ["", f"> [!question] Revisit {plain(s.name)}",
                         f"> {plain(s.error)}", ">", f"> {plain(s.retest)}"]
    page += ["", "*Generated index. Keep your own thoughts in separate notes.*"]
    link = f"Courses/{course.name}"
    row = (f"| [{name}]({link}/Overview.md) | {number - 1} | {due} | "
           f"[{short}]({link}/NEXT.md) |")
    return dashboard("\n".join(page)), row, due


def pages(vault):
    folders(vault)
    courses = vault / "Courses"
    folders(courses)
    targets = {}
    rows = []
    total = 0
    if courses.exists():
        for course in sorted(courses.iterdir()):
            if course.name.startswith("."):
                continue
            require(not course.is_symlink(), "Linked course directory")
            if not course.is_dir():
                continue
            slug(course.name)
            doc, row, due = course_page(course)
            targets[course / "Overview.md"] = doc
            rows.append(row)
            total += due
    home = [
        "---", "tags:", "  - academy/home", f"courses: {len(rows)}",
        f"reviews_due: {total}", "---", "", "# SenPai Academy", "",
        ("Open a course for its lessons. Use the last column to pick up your work."
         if rows else "No courses here yet. Create a course to begin."), "",
        "| Course | Lessons | Reviews due | Session |", "| --- | ---: | ---: | --- |",
        *rows, "", "Each subject keeps its own practice history and review schedule.", "",
        "*Generated index. Keep personal notes outside this page.*"
    ]
    targets[vault / "Home.md"] = dashboard("\n".join(home))
    return [(path, body, unchanged(path)) for path, body in targets.items()]


def add(vault, key, title, legacy):
    course = vault / "Courses" / slug(key)
    source = Path(".academy")
    if legacy:
        folders(source)
        src, dest = source.absolute(), vault.absolute()
        require(not contains(src, dest) and not contains(dest, src),
                "Keep the vault and the legacy course in separate folders.")
    require(title.strip() and len(title) <= 120 and len(title.splitlines()) == 1
            and not any(c in title for c in "\r\n[]<>|\x00"),
            "Provide a plain, single-line title.")
    pages(vault)  # Validate existing notes and index ownership before writing.
    require(not course.exists() and not course.is_symlink(), "Course already exists")
    if legacy:
        original = load_course(source)
    course.parent.mkdir(parents=True, exist_ok=True)
    # A hidden sibling stays off the index even if the process is interrupted.
    # Use the final slug inside it so the staged Overview has its real course ID.
    with tempfile.TemporaryDirectory(dir=course.parent, prefix=".academy-") as tmp:
        staged = Path(tmp) / course.name
        (staged / "sessions").mkdir(parents=True)
        if legacy:
            write(staged / "PROFILE.md", f"# {title}\n\n" + read(source / "PROFILE.md"), None)
            (staged / "NEXT.md").write_bytes((source / "NEXT.md").read_bytes())
            for i in range(1, original.number):
                note = f"sessions/{i:04d}.md"
                (staged / note).write_bytes((source / note).read_bytes())
        else:
            write(staged / "PROFILE.md",
                  f"# {title}\n\n[Course overview](Overview.md)\n\n## Goal\n\n"
                  "- Course status: active\n\nAgree on one outcome with your mentor.\n\n## Milestones\n", None)
            write(staged / "NEXT.md",
                  "# Course checkpoint\n\n- After: 0\n- State: ready\n"
                  "- Next: Confirm the goal and first approved step with your mentor.\n\n"
                  "## Protocol\n\n- Format: 0.4\n\n"
                  "## Review queue\n\n[Course overview](Overview.md)\n\n"
                  "Consider whether an assessment would help after four completed sessions.\n\n"
                  "## Teaching notes\n", None)
        overview, _, _ = course_page(staged)
        write(staged / "Overview.md", overview, None)
        require(not course.exists() and not course.is_symlink(), "Course already exists")
        staged.rename(course)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path,
                        help="Dedicated study folder. From this checkout default to ~/Academy.")
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("new", "import-legacy"):
        p = commands.add_parser(name)
        p.add_argument("slug")
        p.add_argument("title")
    commands.add_parser("check", help="Read only, fail on stale indexes")
    commands.add_parser("refresh", help="Rebuild owned indexes from Markdown")
    args = parser.parse_args()
    vault = args.vault
    published = False
    try:
        if vault is None:
            project = Path(__file__).resolve().parents[1]
            vault = Path.cwd() / "Academy"
            if Path.cwd().is_relative_to(project):
                require(not vault.is_symlink() and not vault.exists(),
                        "Local Academy folder found. Choose --vault Academy or an explicit private path.")
                vault = Path.home() / "Academy"
        require(".." not in vault.parts and str(vault) not in (".", vault.anchor),
                "Use a dedicated study folder")
        for path in (vault, *vault.parents):
            require(not path.is_symlink(), f"Linked path: {path}")
        if args.action != "check":
            require(all(part.casefold() != "examples" for part in vault.resolve().parts),
                    "Examples are read-only. Choose a separate study folder.")
        if args.action in ("new", "import-legacy"):
            add(vault, args.slug, args.title, args.action == "import-legacy")
            published = True
        planned = pages(vault)
        # An existing, unedited Home can become empty when the last course moves.
        require(len(planned) > 1 or planned[0][2] is not None,
                "No courses found. Start with new <id> <title>.")
        changes = [(p, body, old) for p, body, old in planned if old != body]
        if args.action == "check":
            require(not changes, "Outdated indexes. Run refresh.")
        else:
            for path, body, old in changes:
                write(path, body, old)
        print(f"{len(planned) - 1} courses | {len(changes)} updated | {vault / 'Home.md'}")
    except (ValueError, OSError) as exc:
        print(f"Vault: {exc}", file=sys.stderr)
        if published:
            print("Course created. After fixing the index problem, run refresh.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
