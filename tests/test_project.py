"""Check the public package without accessing a learner's directory."""
import os
from pathlib import Path
import re
import subprocess
import unittest
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
PRIVATE_DIRS = {".academy", ".learner", ".obsidian", ".trash", ".claude", ".codex",
                ".gemini", ".cursor", ".vscode", ".idea"}


def tracked(*patterns, deleted=False):
    # Git quotes non-ASCII names in line-oriented output. Newlines are valid too.
    options = ["--deleted"] if deleted else []
    raw = subprocess.check_output(["git", "ls-files", "-z", *options, "--", *patterns], cwd=ROOT)
    return [Path(os.fsdecode(path)) for path in raw.split(b"\0") if path]


def working_documents(pattern):
    # A moved source may still be in the index before staging. Link destinations
    # must always resolve on disk. Privacy checks still cover the entire index.
    return sorted(set(tracked(pattern)) - set(tracked(pattern, deleted=True)))


def private(path):
    # This guard must work even when someone changes .gitignore or uses git add -f.
    parts = path.as_posix().casefold().split("/")
    if parts[0] == "academy":
        return True
    return any(part in PRIVATE_DIRS or part.startswith((".academy-", ".env"))
               or part.endswith((".local.md", ".local.json", ".log")) for part in parts)


class Package(unittest.TestCase):
    def public_file(self, name, context=None):
        path = Path(os.path.normpath(name))
        self.assertFalse(path.is_absolute() or ".." in path.parts or private(path),
                         context or name)
        # A tracked link or a replaced parent directory could lead into the vault.
        current = ROOT
        for part in path.parts:
            current /= part
            self.assertFalse(current.is_symlink(), f"Unexpected symlink: {path}")
        self.assertTrue(current.is_file(), context or name)
        return current

    def test_private_state_is_ignored(self):
        found = [p.as_posix() for p in tracked() if private(p)]
        if found:
            self.fail(f"Private paths tracked by Git: {found!r}")
        probes = ["Academy/Home.md", "Academy/Courses/test/sessions/0001.md",
                  ".academy/NEXT.md", ".academy/sessions/0001.md", ".academy/PROFILE.md",
                  ".academy-backup/NEXT.md", ".learner/note.md", ".env", "plan.local.md",
                  ".obsidian/workspace.json", ".trash/removed.md"]
        ignored = subprocess.check_output(["git", "check-ignore", "--no-index", *probes],
                                          cwd=ROOT, text=True)
        self.assertEqual(ignored.splitlines(), probes)

    def test_local_links(self):
        files = [p for p in working_documents("*.md") if not private(p)]
        self.assertIn(Path("AGENTS.md"), files)
        for name in files:
            text = self.public_file(name).read_text(encoding="utf-8")
            # Tutorial code samples use paths relative to a future vault.
            text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in re.findall(r'\]\(([^) ]+)\)|(?:src|href)="([^"]+)"', text):
                target = "".join(target).split("#", 1)[0]
                if not target or target.startswith("https://"):
                    continue
                if target.startswith("mailto:"):
                    self.assertRegex(target, r"^mailto:[^@\s?]+@[^@\s?]+\.[^@\s?]+$", name)
                    continue
                self.public_file(name.parent / target, f"{name} -> {target}")

    def test_teaching_skill_index(self):
        index = self.public_file("skills/README.md").read_text(encoding="utf-8")
        cards = re.findall(r"\]\(([a-z0-9-]+)/SKILL\.md\)", index)
        self.assertTrue(cards, "No teaching procedures linked from the skill index")
        self.assertCountEqual(cards, set(cards), "Duplicate skill links")
        for path in working_documents("skills/*/SKILL.md"):
            if not private(path):
                self.assertIn(path.parent.relative_to("skills").as_posix(), cards)
        # Also validate a contributor's new card explicitly linked by the index.
        for slug in cards:
            with self.subTest(skill=slug):
                card = self.public_file(f"skills/{slug}/SKILL.md").read_text(encoding="utf-8")
                self.assertRegex(card, rf"\A---\nname: {slug}\ndescription: \S[^\n]*\n---\n")
                for heading in ("Steps", "Regression probes"):
                    self.assertIn(f"\n## {heading}\n", card)
                for label in ("Trigger", "Inputs", "Stop"):
                    self.assertRegex(card, rf"(?m)^\*\*{label}\.\*\* \S")
                for level in ("Novice", "Advanced"):
                    self.assertRegex(card, rf"(?m)^- \*\*{level}\.\*\* \S")

    def test_auto_loaded_instructions_have_no_invisible_format_controls(self):
        # A Persian non-joiner caused Hermes to discard the entire project context.
        # Limit the check to auto-loaded instructions. Normal Persian prose can use it.
        for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            text = self.public_file(name).read_text(encoding="utf-8")
            controls = [(n, f"U+{ord(ch):04X}") for n, line in enumerate(text.splitlines(), 1)
                        for ch in line if unicodedata.category(ch) == "Cf"]
            self.assertEqual(controls, [], name)

    def test_academy_routes(self):
        index = self.public_file("skills/README.md").read_text(encoding="utf-8")
        for slug in ("plan", "teach", "practice", "assess", "review", "finish",
                     "course-transfer", "session-handoff", "interactive-explanation", "correction"):
            self.assertIn(f"]({slug}/SKILL.md)", index)
        stages = re.findall(r"\b(0[0-9]|10) [A-Z]", index)
        self.assertCountEqual(stages, [f"{i:02}" for i in range(11)])

    def published_version(self):
        # Development builds still link readers to the last published download.
        current = self.public_file("VERSION").read_text(encoding="ascii").strip()
        changes = self.public_file("CHANGELOG.md").read_text(encoding="utf-8")
        headings = re.findall(r"^## v([0-9.]+) · (Unreleased|[0-9-]+) ·", changes, re.M)
        self.assertTrue(headings)
        self.assertEqual(headings[0][0], current)
        return next(v for v, date in headings if date != "Unreleased")

    def test_demo_links_match_across_languages(self):
        version = self.published_version()
        def destinations(name):
            body = self.public_file(name).read_text(encoding="utf-8")
            for anchor in ("start", "uses", "lesson", "watch", "course", "notebook", "faq"):
                self.assertEqual(body.count(f'id="{anchor}"'), 1, name)
            for anchor in re.findall(r'href="#([^"]+)"', body):
                self.assertIn(f'id="{anchor}"', body, name)
            self.assertEqual(body.count("<details>"), body.count("</details>"))
            links = set(re.findall(r'href="([^"]+)"', body))
            language = "-fa" if name == "README.fa.md" else ""
            diagram = "assets/learning-path" + (".fa" if language else "")
            self.assertIn(f'src="{diagram}.svg"', body)
            self.assertIn(f'media="(prefers-reduced-motion: reduce)" srcset="{diagram}.still.svg"', body)
            still = self.public_file(f"{diagram}.still.svg").read_text(encoding="utf-8")
            self.assertNotRegex(still, r"@keyframes|<animate|animation\s*:")
            page = "fa.html" if language else ""
            site = f"https://matinsenpai.github.io/senpai-academy/{page}"
            self.assertIn(f'id="watch" href="{site}?v={version}#film"', body)
            self.assertNotIn("assets/preview.gif", body)
            self.assertNotIn("Paper-Wave-v", body)
            film = ("https://github.com/MatinSenPai/senpai-academy/releases/"
                    f"download/v0.4.0/academy-v4{language}.mp4")
            self.assertEqual({url for url in links if url.endswith(".mp4")}, {film})
            self.assertTrue(any(link.startswith("mailto:") for link in links))
            return {url for url in links if url.startswith(("https://", "mailto:"))
                    and "github.io/" not in url and url != film}

        self.assertEqual(destinations("README.md"), destinations("README.fa.md"))

    def test_lightweight_start_in_every_language(self):
        version = self.published_version()
        guides = [Path("README.fa.md"), Path("README.md"), *tracked("docs/i18n/README.*.md")]
        self.assertGreaterEqual(len(guides), 12)
        repo = "https://github.com/MatinSenPai/senpai-academy"
        for guide in guides:
            body = self.public_file(guide).read_text(encoding="utf-8")
            with self.subTest(guide=guide):
                self.assertIn(f"{repo}/releases/download/v{version}/academy-starter.zip", body)
                self.assertIn(f"git clone --depth 1 --single-branch {repo}.git", body)
                self.assertIn(f"?v={version}#film", body)
                self.assertIn("AGENTS.md", body)
                self.assertIn("CHAT.md", body)
                self.assertIn("issues/new/choose", body)
                self.assertNotIn("archive/refs/heads/main.zip", body)

    def test_media_stays_out_of_the_checkout(self):
        # Use the index so even an accidental staged film is caught before release.
        assets = tracked("assets")
        for path in assets:
            self.assertNotIn(path.suffix.lower(), {".mp4", ".mov", ".webm"}, path)
        size = sum(self.public_file(path).stat().st_size for path in assets)
        self.assertLess(size, 3 * 1024 * 1024, "Keep large media in Releases or Pages")

    def test_entry_points(self):
        for name in ("CLAUDE.md", "GEMINI.md", "README.md", "README.fa.md"):
            self.assertIn("AGENTS.md", self.public_file(name).read_text(encoding="utf-8"))
        for image in ("logo", "senpai-academy"):
            with self.public_file(f"assets/{image}.png").open("rb") as stream:
                self.assertEqual(stream.read(8), b"\x89PNG\r\n\x1a\n")
