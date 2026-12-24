"""Exercise the vault CLI in disposable workspaces using only fictional data."""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

from tools.academy import inspect


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools" / "vault.py"
FIXTURE = ROOT / "tests" / "fixtures" / "course"


def snapshot(folder):
    """Capture content, including empty directories, without following links."""
    entries = {}
    for path in folder.rglob("*"):
        key = path.relative_to(folder)
        if path.is_symlink():
            entries[key] = path.readlink()
        else:
            entries[key] = path.read_bytes() if path.is_file() else None
    return entries


class VaultCLI(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name).resolve()
        self.vault = self.work / "Academy"
        self.home = self.vault / "Home.md"
        self.courses = self.vault / "Courses"
        self.legacy = self.work / ".academy"

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-B", str(CLI), *args],
            cwd=self.work, text=True, encoding="utf-8", capture_output=True,
            timeout=15,
        )
        log = result.stdout + result.stderr
        self.assertNotIn("Traceback (most recent call last)", log)
        self.assertEqual(result.returncode == 0, success, f"{args}: {log}")

    def targets(self, note):
        resolved = set()
        for href in re.findall(r"\]\(([^)]+)\)", note.read_text(encoding="utf-8")):
            dest = (note.parent / unquote(href.split("#", 1)[0])).resolve()
            self.assertIn(self.vault, dest.parents, href)
            self.assertTrue(dest.is_file(), f"{note.name} -> {href}")
            resolved.add(dest)
        return resolved

    def link(self, path, target):
        try:
            path.symlink_to(target, target_is_directory=target.is_dir())
        except (NotImplementedError, OSError):
            self.skipTest("symlinks unavailable")

    def test_four_courses_one_home(self):
        titles = {"japanese": "日本語", "design": "طراحی", "rust": "Rust",
                  "french": "Français"}
        for slug, title in titles.items():
            self.cli("new", slug, title)
        links = self.targets(self.home)
        home = self.home.read_text(encoding="utf-8")
        for slug, title in titles.items():
            course = self.courses / slug
            self.assertIn(title, home)
            self.assertIn(course / "Overview.md", links)
            self.assertIn(course / "NEXT.md", self.targets(course / "Overview.md"))
            self.assertEqual(inspect(course)[:2], (1, "ready"))

        # Record one completed lesson in one course only.
        others = {s: snapshot(self.courses / s) for s in titles if s != "japanese"}
        japanese = self.courses / "japanese"
        session = japanese / "sessions" / "0001.md"
        shutil.copyfile(FIXTURE / "sessions" / "0001.md", session)
        checkpoint = japanese / "NEXT.md"
        progress = checkpoint.read_text(encoding="utf-8").replace("After: 0", "After: 1")
        checkpoint.write_text(progress, encoding="utf-8")
        before = snapshot(self.vault)
        self.cli("check", success=False)
        self.assertEqual(before, snapshot(self.vault))
        self.cli("refresh")
        self.assertIn(session, self.targets(japanese / "Overview.md"))
        for slug, original in others.items():
            self.assertEqual(original, snapshot(self.courses / slug))
        self.cli("check")

    def test_idempotent_refresh_and_read_only_check(self):
        self.cli("new", "rust-101", "Rust 101")
        before = snapshot(self.vault)
        self.cli("refresh")
        self.cli("check")
        self.assertEqual(before, snapshot(self.vault))

    def test_import_preserves_paused_work(self):
        shutil.copytree(FIXTURE, self.legacy)
        original = snapshot(self.legacy)
        self.cli("import-legacy", "spanish", "Español")
        course = self.courses / "spanish"
        self.assertEqual(snapshot(self.legacy), original)
        self.assertEqual(inspect(course), inspect(self.legacy))
        self.assertEqual(inspect(course)[:3], (4, "paused", 4))
        self.assertIn("Español", self.home.read_text(encoding="utf-8"))
        self.assertIn("one bunch of roses", (course / "NEXT.md").read_text(encoding="utf-8"))
        links = self.targets(course / "Overview.md")
        for note in (self.legacy / "sessions").glob("*.md"):
            imported = course / "sessions" / note.name
            self.assertIn(imported, links)
            self.assertEqual(imported.read_bytes(), note.read_bytes())
        before = snapshot(self.work)
        self.cli("import-legacy", "spanish", "Other title", success=False)
        self.assertEqual(snapshot(self.work), before)

    def test_pause_keeps_session_number_and_notes(self):
        self.cli("new", "french", "Français")
        course = self.courses / "french"
        checkpoint = course / "NEXT.md"
        pending = checkpoint.read_text(encoding="utf-8").replace("State: ready", "State: paused")
        pending += "\nPending question about quantity. Highest hint 2.\n"
        checkpoint.write_text(pending, encoding="utf-8")
        self.cli("refresh")
        self.assertEqual(inspect(course)[:2], (1, "paused"))
        self.assertEqual(checkpoint.read_text(encoding="utf-8"), pending)
        self.cli("check")

    def test_reject_invalid_slugs(self):
        for slug in ("../escape", "a/b", "bad--id", "two words", "Upper", "語", "con", "com1"):
            with self.subTest(slug=slug):
                self.cli("new", slug, "Course", success=False)
        self.assertFalse((self.vault / "escape").exists())
        self.assertFalse(self.courses.exists() and any(self.courses.iterdir()))

    def test_duplicate_course_keeps_original(self):
        self.cli("new", "rust", "Original")
        before = snapshot(self.vault)
        self.cli("new", "rust", "Replacement", success=False)
        self.assertEqual(before, snapshot(self.vault))

    def test_existing_unmanaged_home_is_not_claimed(self):
        self.vault.mkdir()
        self.home.write_text("# Personal home\n", encoding="utf-8")
        self.cli("new", "design", "Design", success=False)
        self.assertEqual(self.home.read_text(encoding="utf-8"), "# Personal home\n")

    def test_edited_index_protected(self):
        self.cli("new", "rust", "Rust")
        note = self.courses / "rust" / "Overview.md"
        original = note.read_text(encoding="utf-8")
        self.assertIn("Rust", original)
        note.write_text(original.replace("Rust", "Personal draft"), encoding="utf-8")
        before = snapshot(self.vault)
        self.cli("check", success=False)
        self.cli("refresh", success=False)
        self.assertEqual(before, snapshot(self.vault))

    def test_invalid_record_never_replaces_dashboard(self):
        self.cli("new", "design", "Design")
        orphan = self.courses / "design" / "sessions" / "0002.md"
        shutil.copyfile(FIXTURE / "sessions" / "0002.md", orphan)
        before = snapshot(self.vault)
        self.cli("refresh", success=False)
        self.assertEqual(before, snapshot(self.vault))

    def test_invalid_import_leaves_source_alone(self):
        shutil.copytree(FIXTURE, self.legacy)
        (self.legacy / "NEXT.md").write_text("# Incomplete\n", encoding="utf-8")
        before = snapshot(self.legacy)
        self.cli("import-legacy", "spanish", "Español", success=False)
        self.assertEqual(snapshot(self.legacy), before)
        self.assertFalse((self.courses / "spanish").exists())

    def test_linked_courses_directory_blocked(self):
        outside = self.work / "outside"
        outside.mkdir()
        self.vault.mkdir()
        self.link(self.courses, outside)
        self.cli("new", "design", "Design", success=False)
        self.assertEqual(snapshot(outside), {})

    def test_linked_dashboard_blocked(self):
        self.cli("new", "japanese", "日本語")
        outside = self.work / "outside.md"
        self.home.rename(outside)
        self.link(self.home, outside)
        before = snapshot(self.work)
        self.cli("refresh", success=False)
        self.assertEqual(before, snapshot(self.work))

    def test_ignore_rules_keep_vault_local(self):
        shutil.copyfile(ROOT / ".gitignore", self.work / ".gitignore")
        subprocess.run(["git", "init", "-q"], cwd=self.work, check=True)
        probes = ["Academy/Home.md", "Academy/Courses/rust/sessions/0001.md",
                  ".obsidian/workspace.json", "examples/obsidian/.obsidian/app.json"]
        ignored = subprocess.check_output(
            ["git", "check-ignore", "--no-index", *probes, "examples/obsidian/Home.md"],
            cwd=self.work, text=True,
        )
        self.assertEqual(ignored.splitlines(), probes)


if __name__ == "__main__":
    unittest.main()
