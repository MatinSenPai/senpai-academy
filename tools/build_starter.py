"""Build the public Markdown starter from an explicit list of distribution files."""
import argparse
from io import BytesIO
from pathlib import Path
import posixpath
import re
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from updates import PROJECT, ROOT, VERSION, read_starter, version

# Never walk the working tree. A private note can live beside a public file.
FILES = """
AGENTS.md CLAUDE.md GEMINI.md LICENSE OBSIDIAN.md PRIVACY.md SECURITY.md SPEC.md
VERSION UPDATES.md docs/PERMISSIONS.md skills/README.md
skills/adaptive-incremental-reading/SKILL.md
skills/adaptive-incremental-reading/references/edition.md skills/adaptive-incremental-reading/references/editorial.md
skills/assess/DESIGN.md skills/assess/EVIDENCE.md skills/assess/REPORT.md skills/assess/SKILL.md
skills/correction/SKILL.md skills/course-transfer/SKILL.md
skills/finish/CHALLENGE.md skills/finish/OUTPUTS.md skills/finish/SKILL.md skills/finish/TRANSITION.md
skills/interactive-explanation/BUILD.md skills/interactive-explanation/SKILL.md
skills/plan/SKILL.md skills/plan/route.md
skills/practice/SKILL.md skills/practice/exercises.md skills/practice/feedback.md skills/practice/projects.md
skills/review/SKILL.md skills/review/cards.md skills/review/exam.md skills/review/methods.md skills/review/return.md
skills/session-handoff/SKILL.md skills/teach/SKILL.md skills/teach/methods.md skills/teach/reflection.md
adapters/CHAT.md adapters/README.md adapters/REPLY.md
teaching/MENTOR.md teaching/PLAYBOOK.md teaching/QUALITY.md teaching/ROLES.md teaching/ROUTE.md teaching/SUBJECTS.md teaching/TRANSFER.md
templates/NEXT.md templates/PROFILE.md templates/SESSION.md
tools/QUALITY.md tools/README.md tools/STATE.md tools/TRANSFER.md
""".split()


def render(name, source, tag):
    path = ROOT / source
    if path.resolve(strict=True) != path:
        raise ValueError(f"linked source {source}")
    text = path.read_text(encoding="utf-8")

    def rewrite(match):
        link = match.group(1)
        if link.startswith(("#", "https://", "mailto:")):
            return match.group()
        raw, mark, section = link.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), raw))
        if target == "adapters/STARTER.md":
            return "](../README.md)"
        if target in FILES or target == "README.md":
            return match.group()
        if target.startswith(("/", "..")) or not (ROOT / target).is_file():
            raise ValueError(f"unresolved target {target} in {name}")
        return f"](https://github.com/{PROJECT}/blob/{tag}/{target}{mark}{section})"

    # Preserve examples of link syntax in code.
    parts = re.split(r"(```.*?```|`[^`\n]*`)", text, flags=re.DOTALL)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"\]\(([^ )]+)\)", rewrite, parts[i])
    return "".join(parts)


def build(tag):
    version(tag)
    docs = {name: render(name, name, tag) for name in FILES}
    docs["README.md"] = render("README.md", "adapters/STARTER.md", tag)
    docs["START.txt"] = (f"SenPai Academy v{VERSION} | Markdown starter\n"
                         "Open this folder in a fresh chat and ask your agent to read AGENTS.md.\n"
                         f"Supplementary links outside this starter point to {tag}.\n")
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, text in sorted(docs.items()):
            info = ZipInfo("senpai-academy/" + name)
            archive.writestr(info, text, compress_type=ZIP_DEFLATED)
    data = buffer.getvalue()
    read_starter(data, "v" + VERSION)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--link-tag", default="v" + VERSION, help="published tag for optional external files")
    args = parser.parse_args()
    try:
        data = build(args.link_tag)
        with args.output.open("xb") as stream:
            stream.write(data)
        print(f"v{VERSION} starter: {len(data)} bytes")
    except (OSError, ValueError) as exc:
        sys.exit(f"Cannot build starter: {exc}")


if __name__ == "__main__":
    main()
