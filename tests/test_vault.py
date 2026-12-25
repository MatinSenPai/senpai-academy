"""Exercise the vault CLI in disposable workspaces using only fictional data."""

import os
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
        return log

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

    def test_default_from_checkout_uses_private_home(self):
        project = self.work / "project"
        tools = project / "tools"
        tools.mkdir(parents=True)
        for filename in ("vault.py", "academy.py"):
            shutil.copyfile(CLI.parent / filename, tools / filename)
        home = self.work / "private"
        home.mkdir()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        subprocess.run([sys.executable, "-B", str(tools / "vault.py"), "new", "rust", "Rust"],
                       env=env, cwd=project, check=True, capture_output=True, timeout=10)
        self.assertFalse((project / "Academy").exists())
        self.assertTrue((home / "Academy/Home.md").is_file())
        (project / "Academy").mkdir()
        run = subprocess.run([sys.executable, "-B", str(tools / "vault.py"), "refresh"],
                             env=env, cwd=project, text=True, capture_output=True, timeout=10)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("--vault", run.stderr)

    def test_import_preserves_paused_work(self):
        shutil.copytree(FIXTURE, self.legacy)
        checkpoint = self.legacy / "NEXT.md"
        checkpoint.write_bytes(b"\xef\xbb\xbf" + checkpoint.read_bytes().replace(b"\n", b"\r\n"))
        original = snapshot(self.legacy)
        self.cli("import-legacy", "spanish", "Español")
        course = self.courses / "spanish"
        self.assertEqual(snapshot(self.legacy), original)
        self.assertEqual(inspect(course), inspect(self.legacy))
        self.assertEqual(inspect(course)[:3], (4, "paused", 4))
        self.assertIn("Español", (course / "PROFILE.md").read_text(encoding="utf-8"))
        self.assertIn("Course · spanish", self.home.read_text(encoding="utf-8"))
        self.assertIn("one bunch of roses", (course / "NEXT.md").read_text(encoding="utf-8"))
        self.assertEqual((self.legacy / "NEXT.md").read_bytes(), (course / "NEXT.md").read_bytes())
        page = (course / "Overview.md").read_text(encoding="utf-8")
        self.assertIn("[Resume session 4](NEXT.md)", page)
        self.assertIn("Combined challenge", page)
        for clue in ("closest noun", "bunch of flowers", "stallholder", "Agreement",
                     "Price questions", "bag of apples", "Assisted", "Independent"):
            self.assertNotIn(clue, page)
        links = self.targets(course / "Overview.md")
        for note in (self.legacy / "sessions").glob("*.md"):
            imported = course / "sessions" / note.name
            self.assertIn(imported, links)
            self.assertEqual(imported.read_bytes(), note.read_bytes())
        before = snapshot(self.work)
        self.cli("import-legacy", "spanish", "Other title", success=False)
        self.assertEqual(snapshot(self.work), before)

    def test_import_accepts_header_spacing_like_inspector(self):
        self.cli("new", "math", "Math")
        (self.legacy / "sessions").mkdir(parents=True)
        shutil.copyfile(FIXTURE / "PROFILE.md", self.legacy / "PROFILE.md")
        lesson = (FIXTURE / "sessions" / "0001.md").read_text(encoding="utf-8")
        for key, gap in (("space", " "), ("tab", "\t"), ("several", "   ")):
            with self.subTest(gap=gap):
                (self.legacy / "sessions" / "0001.md").write_text(
                    lesson.replace("- Goal: ", "- Goal:" + gap), encoding="utf-8")
                (self.legacy / "NEXT.md").write_text(
                    f"# Course checkpoint\n\n- After: 1\n- State: ready\n- Next:{gap}Try another shop.\n",
                    encoding="utf-8")
                self.cli("import-legacy", key, key.title())
                course = self.courses / key
                self.assertEqual(inspect(course), inspect(self.legacy))
                page = (course / "Overview.md").read_text(encoding="utf-8")
                self.assertIn("01 · Ask how much a single item costs.", page)
                self.assertIn("> Try another shop.", page)
                self.assertNotIn("## Milestones", page)
        self.cli("refresh")
        self.cli("new", "other", "Other")
        self.cli("check")

    def test_interrupted_import_is_retryable(self):
        self.cli("new", "math", "Math")
        shutil.copytree(FIXTURE, self.legacy)
        before = snapshot(self.work)
        script = """
from pathlib import Path
import sys
sys.path.insert(0, sys.argv[1])
import vault
fault = sys.argv[2]
read = Path.read_bytes
def fail(path):
    if path.name == "0002.md":
        if fault == "interrupt":
            raise OSError("fictional interrupted copy")
        return b"corrupted lesson"
    return read(path)
Path.read_bytes = fail
sys.argv = ["vault", "import-legacy", "spanish", "Spanish"]
sys.exit(vault.main())
"""
        for fault, reason in (("interrupt", "fictional interrupted copy"), ("corrupt", "0002.md")):
            with self.subTest(fault=fault):
                run = subprocess.run([sys.executable, "-B", "-c", script, str(CLI.parent), fault],
                                     cwd=self.work, text=True, capture_output=True, timeout=15)
                self.assertNotEqual(run.returncode, 0)
                self.assertIn(reason, run.stderr)
                self.assertNotIn("Traceback", run.stderr)
                self.assertEqual(snapshot(self.work), before)
                self.cli("refresh")
        self.cli("import-legacy", "spanish", "Spanish")
        self.cli("check")

    def test_interrupted_home_update_only_needs_refresh(self):
        self.cli("new", "math", "Math")
        shutil.copytree(FIXTURE, self.legacy)
        old_home = self.home.read_bytes()
        script = """
import sys
sys.path.insert(0, sys.argv[1])
import vault
def fail(*args):
    raise OSError("fictional index interruption")
vault.os.replace = fail
sys.argv = ["vault", "import-legacy", "spanish", "Spanish"]
sys.exit(vault.main())
"""
        run = subprocess.run([sys.executable, "-B", "-c", script, str(CLI.parent)],
                             cwd=self.work, text=True, capture_output=True, timeout=15)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("fictional index interruption", run.stderr)
        self.assertIn("run refresh", run.stderr)
        self.assertEqual(self.home.read_bytes(), old_home)
        course = self.courses / "spanish"
        self.assertTrue((course / "Overview.md").is_file())
        self.assertEqual(inspect(course), inspect(self.legacy))
        before = snapshot(course)
        self.cli("refresh")
        self.cli("check")
        self.assertEqual(snapshot(course), before)
        self.assertIn(course / "Overview.md", self.targets(self.home))

    def test_last_course_moved_empties_only_managed_home(self):
        self.cli("refresh", success=False)
        self.assertFalse(self.vault.exists())
        self.cli("new", "math", "Fictional title")
        (self.courses / "math").rename(self.work / "archive")
        self.cli("check", success=False)
        self.assertIn("Fictional title", self.home.read_text(encoding="utf-8"))
        self.cli("refresh")
        home = self.home.read_text(encoding="utf-8")
        self.assertIn("courses: 0", home)
        self.assertIn("reviews_due: 0", home)
        self.assertNotIn("Fictional title", home)
        self.assertNotIn("Courses/math", home)
        self.cli("check")
        self.home.write_text("# Personal home\n", encoding="utf-8")
        self.cli("refresh", success=False)
        self.assertEqual(self.home.read_text(encoding="utf-8"), "# Personal home\n")

    def test_examples_are_read_only(self):
        self.cli("new", "math", "Math")
        demo = self.work / "examples" / "obsidian"
        shutil.copytree(self.vault, demo)
        self.cli("--vault", str(demo), "check")
        shutil.copytree(FIXTURE, self.legacy)
        (demo / "Courses" / "math").rename(self.work / "archive")
        before = snapshot(self.work)
        for args in (("refresh",), ("new", "french", "French"),
                     ("import-legacy", "spanish", "Spanish")):
            self.assertIn("read-only", self.cli("--vault", "examples/obsidian", *args,
                                                 success=False))
            self.assertEqual(snapshot(self.work), before)

    def test_legacy_and_vault_must_be_disjoint(self):
        shutil.copytree(FIXTURE, self.legacy)
        before = snapshot(self.work)
        for path in (".academy", ".academy/nested", str(self.work)):
            with self.subTest(path=path):
                self.cli("--vault", path, "import-legacy", "spanish", "Spanish", success=False)
                self.assertEqual(snapshot(self.work), before)

    def test_pause_keeps_session_number_and_notes(self):
        self.cli("new", "french", "Français")
        course = self.courses / "french"
        checkpoint = course / "NEXT.md"
        pending = checkpoint.read_text(encoding="utf-8").replace("State: ready", "State: paused")
        pending += ("\n## Unfinished task\n\n- Mode: practice\n- Task: Ask for quantities.\n"
                    "- Aids: None\n- Criterion: Name each amount.\n- Hint: 2\n"
                    "- Move: Named the first amount.\n")
        checkpoint.write_text(pending, encoding="utf-8")
        self.cli("refresh")
        self.assertEqual(inspect(course)[:2], (1, "paused"))
        self.assertEqual(checkpoint.read_text(encoding="utf-8"), pending)
        self.cli("check")

    def test_milestones_and_cues_hidden_during_early_assessment(self):
        self.cli("new", "spanish", "Spanish")
        course = self.courses / "spanish"
        profile = course / "PROFILE.md"
        checkpoint = course / "NEXT.md"
        overview = course / "Overview.md"
        plan = profile.read_text(encoding="utf-8")
        self.assertTrue(plan.startswith("# Spanish\n"))
        self.assertNotIn("- Format:", plan)
        profile.write_text(plan + "\n- [x] Market visit — ask a price (session 1)\n"
                           "- [ ] New stall — explain [why](wrong.md)\n", encoding="utf-8")
        session = course / "sessions" / "0001.md"
        lesson = (FIXTURE / "sessions" / "0001.md").read_text(encoding="utf-8")
        session.write_text(lesson + "\n## Reflection\n\n[Back](../Overview.md)\n", encoding="utf-8")
        ready = checkpoint.read_text(encoding="utf-8").replace("After: 0", "After: 1")
        self.assertIn("## Protocol\n\n- Format: 0.4\n", ready)
        checkpoint.write_text(ready, encoding="utf-8")
        self.cli("refresh")
        page = overview.read_text(encoding="utf-8")
        self.assertIn("1 of 2 completed", page)
        self.assertIn("Done · Market visit", page)
        self.assertIn("> ```mermaid\n> flowchart TD", page)
        self.assertIn("M1 --> M2", page)
        self.assertIn("[Lesson 1](sessions/0001.md)", page)
        self.assertIn("Planned · New stall", page)
        self.assertIn("Price questions", page)
        self.assertIn(session, self.targets(overview))
        pending = ready.replace("State: ready", "State: paused") + (
            "\n## Unfinished task\n\n- Mode: assessment\n- Aids: None\n"
            "- Task: Ask for fruit.\n- Criterion: Explain the verb.\n"
            "- Hint: 0\n- Move: No response yet.\n")
        checkpoint.write_text(pending, encoding="utf-8")
        self.cli("refresh")
        page = overview.read_text(encoding="utf-8")
        self.assertIn("[Resume session 2](NEXT.md)", page)
        self.assertIn(session, self.targets(overview))
        for cue in ("mermaid", "Market visit", "New stall", "Price questions", "single item",
                    "Choose one small task", "Assisted", "Ask for fruit"):
            self.assertNotIn(cue, page)
        self.assertEqual(checkpoint.read_text(encoding="utf-8"), pending)
        self.cli("check")

    def test_title_cannot_give_away_the_answer_during_a_check(self):
        clue = "درصد متوالی، پایه عوض می‌شود"
        self.cli("new", "math", clue)
        course = self.courses / "math"
        checkpoint = course / "NEXT.md"
        ready = checkpoint.read_text(encoding="utf-8")
        for due in (True, False):
            checkpoint.write_text(ready.replace("- Format: 0.4", "- Format: 0.4\n- Check: due")
                                  if due else ready, encoding="utf-8")
            self.cli("refresh")
            for path in (self.home, course / "Overview.md"):
                self.assertEqual(clue in path.read_text(encoding="utf-8"), not due)
            self.assertIn(course / "Overview.md", self.targets(self.home))
            self.assertIn(clue, (course / "PROFILE.md").read_text(encoding="utf-8"))

    def test_finish_maintenance_stop_reuses_history(self):
        self.cli("new", "spanish", "Spanish")
        course = self.courses / "spanish"
        profile, checkpoint = course / "PROFILE.md", course / "NEXT.md"
        template = profile.read_text(encoding="utf-8")
        self.assertIn("- Course status: active", template)
        shutil.copyfile(FIXTURE / "sessions/0001.md", course / "sessions/0001.md")
        checkpoint.write_text(checkpoint.read_text(encoding="utf-8").replace(
            "After: 0", "After: 1"), encoding="utf-8")
        saved = checkpoint.read_bytes(), snapshot(course / "sessions")
        for status, due in [("completed", 0), ("maintenance", 1), ("completed", 0)]:
            profile.write_text(template.replace("status: active", f"status: {status}"),
                               encoding="utf-8")
            self.cli("refresh")
            self.cli("check")
            self.assertIn(f"reviews_due: {due}", self.home.read_text(encoding="utf-8"))
            page = (course / "Overview.md").read_text(encoding="utf-8")
            self.assertIn(f"course_status: {status}", page)
            self.assertNotIn("Start session", page)
            self.assertEqual(saved, (checkpoint.read_bytes(), snapshot(course / "sessions")))
            if not due:
                self.assertNotIn("Revisit", page)
            else:
                self.assertIn("Price questions", page)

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
