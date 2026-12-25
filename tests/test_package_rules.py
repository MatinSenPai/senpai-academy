"""Reproduce package guard failures with invented files in disposable Git repos."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageRules(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        # A caller's index, hooks or global ignore rules must not affect these repos.
        self.env = {k: v for k, v in os.environ.items()
                    if not k.startswith(("GIT_", "PYTHON"))}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        self.git("init", "-q")
        shutil.copyfile(ROOT / ".gitignore", self.repo / ".gitignore")
        (self.repo / "tests").mkdir()
        shutil.copyfile(ROOT / "tests/test_project.py", self.repo / "tests/test_project.py")
        (self.repo / "AGENTS.md").write_text("# Test only\n", encoding="utf-8")
        self.git("add", "--", ".gitignore", "AGENTS.md")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, env=self.env, check=True)

    def check(self, name, *, fails=False):
        run = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", f"test_project.Package.{name}"],
            cwd=self.repo / "tests", env=self.env, text=True, capture_output=True, timeout=15,
        )
        self.assertIn("Ran 1 test", run.stderr)
        if fails:
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("FAIL:", run.stderr)
        else:
            self.assertEqual(run.returncode, 0, run.stderr)
        return run.stderr

    def test_forced_private_files_rejected_without_reading(self):
        paths = ["Academy/Home.md", ".academy/NEXT.md", ".academy-backup/note.md",
                 "old/.learner/attempt.md", "notes.local.md", ".env.test"]
        for path in paths:
            file = self.repo / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(b"[private-marker](missing.md)\xff")
        self.git("add", "-f", "--", *paths)
        errors = self.check("test_private_state_is_ignored", fails=True)
        for path in paths:
            self.assertIn(path, errors)
        self.assertNotIn("private-marker", errors)
        self.check("test_local_links")

    def test_public_examples_and_quoted_filenames_but_no_drafts(self):
        (self.repo / "draft.md").write_text("[draft](missing.md)", encoding="utf-8")
        example = self.repo / "examples/obsidian/Home.md"
        example.parent.mkdir(parents=True)
        example.write_text("# Fictional\n", encoding="utf-8")
        name = "راهنما.md"
        guide = self.repo / name
        guide.write_text("[Example](examples/obsidian/Home.md)", encoding="utf-8")
        self.git("add", "--", name, "examples/obsidian/Home.md")
        self.check("test_private_state_is_ignored")
        self.check("test_local_links")
        guide.write_text("[Broken](missing.md)", encoding="utf-8")
        self.assertIn("missing.md", self.check("test_local_links", fails=True))

    def test_public_symlink_cannot_expose_private_notes(self):
        (self.repo / "Academy").mkdir()
        (self.repo / "Academy/Home.md").write_text("[private-marker](missing.md)",
                                                    encoding="utf-8")
        try:
            (self.repo / "public.md").symlink_to("Academy/Home.md")
        except OSError as error:
            self.skipTest(f"Symlinks unavailable: {error}")
        self.git("add", "--", "public.md")
        errors = self.check("test_local_links", fails=True)
        self.assertIn("public.md", errors)
        self.assertNotIn("missing.md", errors)
