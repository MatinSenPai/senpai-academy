"""Build a linked Markdown study vault. Python 3.9+, standard library only."""

import argparse
import hashlib
import html
import os
from pathlib import Path
import re
import sys
import tempfile

from academy import inspect, read, require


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


def title_of(course):
    line = read(course / "PROFILE.md").splitlines()[0]
    return plain(line[2:]) if line.startswith("# ") else plain(course.name)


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
    number, state, exam, skills = inspect(course)
    name = title_of(course)
    next_move = next(line[8:] for line in read(course / "NEXT.md").splitlines()
                     if line.startswith("- Next: "))
    lessons = []
    for i in range(number - 1, 0, -1):
        path = f"sessions/{i:04d}.md"
        lines = read(course / path).splitlines()
        goal = next(line[8:] for line in lines if line.startswith("- Goal: "))
        lessons.append(f"- [{i:02d} · {plain(goal)}]({path})")
    due = sum(s.due <= number for s in skills.values())
    label = "Resume" if state == "paused" else "Start"
    page = [
        "---", "tags:", "  - academy/course", f"course_id: \"{course.name}\"",
        f"completed: {number - 1}", f"reviews_due: {due}", f"status: {state}", "---",
        "", f"# {name}", "", "[All courses](../../Home.md) · [Plan](PROFILE.md) · "
        f"[{label} session {number}](NEXT.md)", "",
        f"> [!tip] {label} here", f"> {plain(next_move)}", "",
        "## Lessons", "", *(lessons or ["Your first completed lesson will appear here."]),
        "", "## Review", "", "Combined challenge " +
        ("due now." if number >= exam else f"in session {exam}."),
    ]
    if skills:
        page += ["", "| Skill | Evidence | Review |", "| --- | --- | --- |"]
        for s in sorted(skills.values(), key=lambda s: (not s.error, s.due, s.name)):
            level = ("Unknown", "Studied", "Assisted", "Independent", "Transfer")[s.level]
            when = "Now" if number >= s.due else f"Session {s.due}"
            page.append(f"| {plain(s.name)} | {level} | {when} |")
        for s in skills.values():
            if s.error:
                page += ["", f"> [!question] Revisit {plain(s.name)}",
                         f"> {plain(s.error)}", ">", f"> {plain(s.retest)}"]
    page += ["", "*Generated index. Keep your own thoughts in separate notes.*"]
    link = f"Courses/{course.name}"
    row = (f"| [{name}]({link}/Overview.md) | {number - 1} | {due} | "
           f"[{label} {number}]({link}/NEXT.md) |")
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
        "Open a course for its lessons. Use the last column to pick up your work.", "",
        "| Course | Lessons | Reviews due | Session |", "| --- | ---: | ---: | --- |",
        *rows, "", "Each subject keeps its own practice history and review schedule.", "",
        "*Generated index. Keep personal notes outside this page.*"
    ]
    targets[vault / "Home.md"] = dashboard("\n".join(home))
    return [(path, body, unchanged(path)) for path, body in targets.items()]


def add(vault, key, title, legacy):
    course = vault / "Courses" / slug(key)
    require(title.strip() and len(title) <= 120 and len(title.splitlines()) == 1
            and not any(c in title for c in "\r\n[]<>|\x00"),
            "Provide a plain, single-line title.")
    pages(vault)  # Validate existing notes and index ownership before writing.
    require(not course.exists() and not course.is_symlink(), "Course already exists")
    contents = {
        "PROFILE.md": f"# {title}\n\n[Course overview](Overview.md)\n\n## Goal\n\n"
                      "Agree on one outcome with your mentor.\n\n## Milestones\n",
        "NEXT.md": "# Course checkpoint\n\n- After: 0\n- State: ready\n"
                   "- Next: Choose one small task to try independently.\n\n"
                   "## Review queue\n\n[Course overview](Overview.md)\n\n"
                   "First combined challenge in session 4.\n\n## Teaching notes\n",
    }
    source = Path(".academy")
    if legacy:
        count = inspect(source)[0] - 1
        contents["PROFILE.md"] = f"# {title}\n\n" + read(source / "PROFILE.md")
        contents["NEXT.md"] = read(source / "NEXT.md")
    course.mkdir(parents=True, exist_ok=False)
    (course / "sessions").mkdir()
    for path, value in contents.items():
        write(course / path, value, None)
    if legacy:
        for i in range(1, count + 1):
            note = f"sessions/{i:04d}.md"
            with (course / note).open("xb") as f:
                f.write((source / note).read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path("Academy"),
                        help="A dedicated study folder, default Academy/")
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("new", "import-legacy"):
        p = commands.add_parser(name)
        p.add_argument("slug")
        p.add_argument("title")
    commands.add_parser("check", help="Read only, fail on stale indexes")
    commands.add_parser("refresh", help="Rebuild owned indexes from Markdown")
    args = parser.parse_args()
    vault = args.vault
    try:
        require(".." not in vault.parts and str(vault) not in (".", vault.anchor),
                "Use a dedicated study folder")
        for path in (vault, *vault.parents):
            require(not path.is_symlink(), f"Linked path: {path}")
        if args.action in ("new", "import-legacy"):
            add(vault, args.slug, args.title, args.action == "import-legacy")
        planned = pages(vault)
        require(len(planned) > 1, "No courses found. Start with new <id> <title>.")
        changes = [(p, body, old) for p, body, old in planned if old != body]
        if args.action == "check":
            require(not changes, "Outdated indexes. Run refresh.")
        else:
            for path, body, old in changes:
                write(path, body, old)
        print(f"{len(planned) - 1} courses | {len(changes)} updated | {vault / 'Home.md'}")
    except (ValueError, OSError) as exc:
        print(f"Vault: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
