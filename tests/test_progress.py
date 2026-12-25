"""Learner-facing views on copies of public fictional records."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "academy.py"


class CourseViews(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.course = Path(temp.name) / "Courses" / "design"
        shutil.copytree(ROOT / "examples/obsidian/Courses/design", self.course)
        self.profile = self.course / "PROFILE.md"
        self.checkpoint = self.course / "NEXT.md"
        self.checkpoint.write_text("# Course checkpoint\n- After: 1\n- State: ready\n"
                                   "- Next: Sketch a phone poster\n\n## Protocol\n"
                                   "- Format: 0.3\n", encoding="utf-8")
        self.profile.write_text("# Poster\n## Milestones\n"
                                "- [x] Group dates (session 1)\n"
                                "- [ ] طراحی برای موبایل\n"
                                "- [ ] Explain to a reader\n", encoding="utf-8")

    def cli(self, option, status=0):
        before = {p: p.read_bytes() for p in self.course.rglob("*") if p.is_file()}
        run = subprocess.run([sys.executable, "-B", str(SCRIPT), option, str(self.course)],
                             text=True, capture_output=True, timeout=10)
        self.assertEqual(run.returncode, status, run.stdout + run.stderr)
        self.assertNotIn("Traceback", run.stderr)
        self.assertEqual(before, {p: p.read_bytes() for p in self.course.rglob("*") if p.is_file()})
        return run.stdout + run.stderr

    def pause(self, mode="practice", hint=2):
        data = self.checkpoint.read_text(encoding="utf-8").replace("State: ready", "State: paused")
        self.checkpoint.write_text(data.split("## Unfinished task")[0] + f"\n## Unfinished task\n- Mode: {mode}\n"
                                   "- Aids: Paper\n- Task: Make a poster\n- Criterion: Group dates\n"
                                   f"- Hint: {hint}\n- Move: Predicted a gap\n", encoding="utf-8")

    def test_open_session_preserves_completed_and_pending_attempts(self):
        vault = Path(self.course.parents[1]) / "sample"
        shutil.copytree(ROOT / "tests/fixtures/vault", vault)
        self.course = vault / "Courses" / "feedback"
        checkpoint = (self.course / "NEXT.md").read_text(encoding="utf-8")
        self.assertIn("0 warnings", self.cli("--doctor"))
        progress = self.cli("--progress")
        self.assertIn("Session 2 (paused)", progress)
        self.assertIn("Independent in session 1 | hint 0 | review 3", progress)
        self.assertIn("Assisted in session 1 | hint 1 | review 2", progress)
        self.assertIn("- Hint: 2", checkpoint)
        self.assertIn("## Pending evidence", checkpoint)
        self.assertIn("A ·", checkpoint)
        self.assertIn("B ·", checkpoint)
        run = subprocess.run([sys.executable, "-B", str(ROOT / "tools/vault.py"),
                              "--vault", str(vault.resolve()), "check"],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("0 updated", run.stdout)

    def test_progress_distinguishes_steps_from_evidence(self):
        output = self.cli("--progress")
        for text in ("1/3 milestones", "طراحی برای موبایل", "Proximity", "Independent",
                     "session 1", "review 3", "Sketch a phone poster"):
            self.assertIn(text, output)
        self.assertNotIn("%", output)

    def current(self, count=4, protocol=""):
        lesson = (self.course / "sessions/0001.md").read_text(encoding="utf-8")
        for i in range(2, count + 1):
            (self.course / f"sessions/{i:04d}.md").write_text(
                lesson.replace("Session 1", f"Session {i}"), encoding="utf-8")
        self.checkpoint.write_text(
            f"# Course checkpoint\n- After: {count}\n- State: ready\n"
            "- Next: Sketch a phone poster\n\n## Protocol\n- Format: 0.4\n" + protocol,
            encoding="utf-8")

    def test_need_review_is_not_an_exam(self):
        self.current(3)
        self.assertIn("consider after 4 completed", self.cli("--progress"))
        self.current()
        view = self.cli("--progress")
        self.assertIn("consider now", view)
        self.assertIn("Proximity", view)
        self.assertIn("Group dates", self.cli("--mermaid"))
        self.current(protocol="- Considered: 4\n")
        self.assertIn("consider after 8 completed", self.cli("--progress"))
        self.current(protocol="- Cadence: 2\n- Considered: 4\n")
        self.assertIn("consider after 6 completed", self.cli("--progress"))
        self.current(protocol="- Check: due\n")
        self.assertNotIn("Proximity", self.cli("--progress"))
        self.assertNotIn("Group dates", self.cli("--mermaid"))
        self.current()
        self.pause("assessment", 0)
        self.assertNotIn("Proximity", self.cli("--progress"))

    def test_diagram_preserves_unicode_without_raw_directives(self):
        with self.profile.open("a", encoding="utf-8") as file:
            file.write('- [ ] A"] --> B["<b> %%{init: }%%\n')
        output = self.cli("--mermaid")
        self.assertIn("flowchart TD", output)
        self.assertIn("طراحی برای موبایل", output)
        self.assertIn("M1 --> M2", output)
        self.assertEqual(output.count("-->"), 3)
        self.assertNotIn("<", output)
        self.assertNotIn("%%", output)

    def test_next_move_and_retirement_never_discard_evidence(self):
        self.current()
        self.assertIn("consider now", self.cli("--next"))
        self.current(protocol="- Considered: 4\n")
        # The next observation is not due yet. Use an older, unchanged skill.
        first = self.course / "sessions/0001.md"
        first.write_text(first.read_text(encoding="utf-8").replace(
            "## Reflection", "## Skill: المان\n- Id: layout\n- Hint: 0\n"
            "- Level: 3\n- Evidence: Compared shapes\n\n## Reflection"), encoding="utf-8")
        original = self.profile.read_text(encoding="utf-8")
        for status, item, expected in (
                ("completed", "active", "off"),
                ("maintenance", "active", "المان"),
                ("maintenance", "archived", "no review due"),
                ("active", "dormant", "phone poster"),
                ("maintenance", "maintenance", "المان")):
            self.profile.write_text(original + f"\n- Course status: {status}\n"
                                    f"## Review choices\n- {item}: layout\n", encoding="utf-8")
            self.assertIn(expected, self.cli("--next"))
            self.assertIn("Compared shapes", self.cli("--progress"))
        self.pause("assessment", 0)
        self.assertNotIn("المان", self.cli("--next"))

    def test_bad_schedule_fields_do_not_activate_review(self):
        for field in ("- Check: yes", "- Considered: 5", "- Cadence: 0", "- Check: due\n- Check: none"):
            self.current(protocol=field + "\n")
            self.assertIn("Check your records", self.cli("--doctor", 1))
        self.current()
        with self.profile.open("a", encoding="utf-8") as file:
            file.write("- Course status: completed\n- Course status: maintenance\n")
        self.assertIn("Repeated Course status", self.cli("--doctor", 1))

    def test_completion_stops_offers_and_keeps_possible_rechecks_neutral(self):
        self.current(protocol="- Check: due\n")
        with self.profile.open("a", encoding="utf-8") as file:
            file.write("- Course status: completed\n")
        self.assertIn("off", self.cli("--next"))
        self.assertNotIn("Proximity", self.cli("--progress"))
        self.assertNotIn("Group dates", self.cli("--mermaid"))
        self.assertNotIn("offer the challenge", self.cli("--progress"))
        self.current(protocol="- Check: none\n")
        self.assertIn("Proximity", self.cli("--progress"))
        self.pause("assessment", 0)
        self.assertIn("Resume", self.cli("--next"))
        self.assertNotIn("Proximity", self.cli("--progress"))

    def test_unstructured_early_pause_avoids_cues(self):
        self.checkpoint.write_text("# Course checkpoint\n- After: 1\n- State: paused\n"
                                   "- Next: Sketch a phone poster\n## Unfinished task\n"
                                   "Assessment in progress, response pending evaluation.\n",
                                   encoding="utf-8")
        for option in ("--progress", "--mermaid", "--next"):
            output = self.cli(option)
            for clue in ("phone", "Proximity", "dates"):
                self.assertNotIn(clue, output)

    def test_no_invented_milestones(self):
        self.profile.write_text("# No plan yet\n", encoding="utf-8")
        self.assertIn("No milestones", self.cli("--progress"))
        self.assertIn("No milestones", self.cli("--mermaid", 1))

    def test_pause_doctor(self):
        self.pause()
        self.assertIn("OK", self.cli("--doctor"))
        data = self.checkpoint.read_text(encoding="utf-8")
        self.checkpoint.write_text(data.split("## Unfinished task")[0], encoding="utf-8")
        self.assertIn("unfinished task", self.cli("--doctor", 1))

    def test_exam_has_no_cues_in_views(self):
        self.pause("assessment", 0)
        for option in ("--progress", "--mermaid"):
            view = self.cli(option)
            self.assertIn("assessment", view)
            for cue in ("phone", "Proximity", "dates", "موبایل"):
                self.assertNotIn(cue, view)
        self.pause("assessment", 2)
        self.assertIn("Aided assessment", self.cli("--doctor", 1))

    def test_stale_ready_does_not_expose_challenge_clues(self):
        self.pause("assessment", 0)
        data = self.checkpoint.read_text(encoding="utf-8").replace("State: paused", "State: ready")
        self.checkpoint.write_text(data, encoding="utf-8")
        self.assertIn("pending work", self.cli("--doctor", 1))
        for option in ("--progress", "--mermaid"):
            self.assertNotIn("Proximity", self.cli(option))
            self.assertNotIn("Group dates", self.cli(option))

    def test_practice_after_exam_requires_a_retained_verdict(self):
        self.current(1, "- Check: due\n")
        self.pause("practice\n- AfterExam: yes", 1)
        paused = self.checkpoint.read_text(encoding="utf-8")
        for missing in ("", "## Pending evidence\n\n", "## Pending evidence\n[verdict]\n",
                        "## Pending evidence\n- [One short entry per earlier attempt.]\n",
                        "## Pending evidence\nA1 · Practice completed\n",
                        "## Pending evidence\n- Verdict: [missing]\n"):
            self.checkpoint.write_text(paused + missing, encoding="utf-8")
            self.assertIn("Pending evidence", self.cli("--doctor", 1))
            self.assertIn("Verify checkpoint", self.cli("--next"))
            self.assertNotIn("Proximity", self.cli("--progress"))
            self.assertNotIn("Group dates", self.cli("--mermaid"))
        self.checkpoint.write_text(paused + "## Pending evidence\n"
                                   "- Verdict: A1 · H0. Passed on paper. Explained grouping.\n",
                                   encoding="utf-8")
        self.assertIn("OK", self.cli("--doctor"))
        self.assertIn("evaluated, pending close", self.cli("--progress"))

    def test_evaluated_pause_does_not_restart_exam(self):
        self.pause("evaluated", 0)
        first = (self.course / "sessions/0001.md").read_text(encoding="utf-8")
        for i in (2, 3):
            (self.course / f"sessions/{i:04d}.md").write_text(
                first.replace("Session 1", f"Session {i}"), encoding="utf-8")
        data = self.checkpoint.read_text(encoding="utf-8").replace("After: 1", "After: 3")
        self.checkpoint.write_text(data, encoding="utf-8")
        for mode in ("evaluated", "practice\n- AfterExam: yes"):
            self.checkpoint.write_text(data.replace("Mode: evaluated", "Mode: " + mode),
                                       encoding="utf-8")
            self.assertIn("OK", self.cli("--doctor"))
            self.assertIn("evaluated, pending close", self.cli("--progress"))
            self.assertIn("Group dates", self.cli("--mermaid"))
        self.checkpoint.write_text(data.replace("Hint: 0", "Hint: 2"), encoding="utf-8")
        self.assertIn("Aided assessment", self.cli("--doctor", 1))

    def test_current_evaluation_requires_a_recoverable_verdict_even_before_practice(self):
        self.current(1, "- Check: due\n")
        self.pause("evaluated", 0)
        paused = self.checkpoint.read_text(encoding="utf-8")
        decision = "- Verdict: E7 · Only the first requirement was met.\n"
        for content in ("", decision * 2, "```\n" + decision + "```\n"):
            self.checkpoint.write_text(paused + "## Pending evidence\n" + content,
                                       encoding="utf-8")
            self.assertIn("Verdict", self.cli("--doctor", 1))
            self.assertIn("Verify checkpoint", self.cli("--next"))
            for flag in ("--mermaid", "--progress", "--history", "--heatmap"):
                self.assertNotIn("Proximity", self.cli(flag))
        self.checkpoint.write_text(paused + "## Pending evidence\n" + decision,
                                   encoding="utf-8")
        self.assertIn("evaluated, pending close", self.cli("--progress"))
        self.assertIn("OK", self.cli("--doctor"))

    def test_pause_must_not_lose_the_after_exam_marker(self):
        self.current(1)
        self.pause("practice", 2)
        paused = self.checkpoint.read_text(encoding="utf-8")
        self.checkpoint.write_text(paused + "## Pending evidence\n"
                                   "- Verdict: E1 · Passed independently before coaching.\n",
                                   encoding="utf-8")
        self.assertIn("AfterExam", self.cli("--doctor", 1))
        self.assertIn("Verify checkpoint", self.cli("--next"))
        for flag in ("--progress", "--history", "--heatmap", "--mermaid"):
            self.assertNotIn("Proximity", self.cli(flag))
        self.checkpoint.write_text(paused + "## Pending evidence\n"
                                   "- P1 · Poster layout, assisted practice.\n",
                                   encoding="utf-8")
        self.assertIn("OK", self.cli("--doctor"))

    def test_no_verdict_cannot_enable_post_exam_practice(self):
        self.current(1, "- Check: due\n")
        self.pause("practice\n- AfterExam: yes", 2)
        paused = self.checkpoint.read_text(encoding="utf-8") + "## Pending evidence\n"
        for value in ("none", "PENDING", "n/a", "—"):
            with self.subTest(value=value):
                self.checkpoint.write_text(paused + f"- Verdict: {value}\n", encoding="utf-8")
                self.assertIn("Verdict", self.cli("--doctor", 1))
                self.assertIn("Verify checkpoint", self.cli("--next"))
        self.checkpoint.write_text(paused + "- Verdict: No criteria met. E1 was assessed.\n",
                                   encoding="utf-8")
        self.assertIn("OK", self.cli("--doctor"))

    def test_completed_verdict_in_practice_requires_reconciliation(self):
        self.current(1)
        path = self.course / "sessions/0001.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("- Assessment: practice",
                                     "- Assessment: practice\n- Challenge: Final\n"
                                     "- Result: Passed\n- Critique: Use a new layout"),
                        encoding="utf-8")
        self.assertIn("0001.md: practice", self.cli("--doctor", 1))
        self.assertIn("Verify checkpoint", self.cli("--next"))
        for flag in ("--progress", "--history", "--heatmap"):
            self.assertNotIn("Proximity", self.cli(flag))

    def test_backlink_and_legacy_warning(self):
        lesson = self.course / "sessions/0001.md"
        text = lesson.read_text(encoding="utf-8")
        lesson.write_text(text.replace("../Overview.md", "../missing.md"), encoding="utf-8")
        self.assertIn("overview link", self.cli("--doctor", 1))
        relative = subprocess.run([sys.executable, "-B", str(SCRIPT), "--doctor", "."],
                                  cwd=self.course, text=True, capture_output=True, timeout=10)
        self.assertIn("overview link", relative.stderr)
        data = self.checkpoint.read_text(encoding="utf-8").split("## Protocol")[0]
        self.checkpoint.write_text(data, encoding="utf-8")
        self.assertIn("Warning", self.cli("--doctor"))
