"""Replay a fictional volunteer coordinator course through both public CLIs.

The simulation supplies the teaching decisions. It checks their consequences
without running a tutor or measuring the quality of a model's answers.
"""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parents[1] / "tools"


def observation(skill, level, hint, evidence, extra=""):
    return (f"## Skill: {skill}\n- Level: {level}\n- Hint: {hint}\n"
            f"- Evidence: {evidence}\n{extra}\n")


class VolunteerCoordinator(unittest.TestCase):
    def cli(self, tool, *args):
        run = subprocess.run([sys.executable, "-B", str(TOOLS / tool), *args],
                             text=True, capture_output=True, timeout=10, cwd=self.vault.parent)
        self.assertEqual(run.returncode, 0, run.stderr)
        return run.stdout

    def vault_command(self, *args):
        return self.cli("vault.py", "--vault", str(self.vault), *args)

    def view(self, flag):
        return self.cli("academy.py", flag, str(self.course))

    def checkpoint(self, count, protocol="", pause=""):
        state = "paused" if pause else "ready"
        (self.course / "NEXT.md").write_text(
            f"# Course checkpoint\n- After: {count}\n- State: {state}\n"
            "- Next: Ask for an owner and deadline\n\n## Protocol\n"
            f"- Format: 0.4\n{protocol}{pause}", encoding="utf-8")

    def close(self, n, blocks, assessment="practice"):
        with (self.course / "sessions" / f"{n:04d}.md").open("x", encoding="utf-8") as file:
            file.write(f"# Session {n}\n- Goal: Write a volunteer request\n"
                       f"- Assessment: {assessment}\n- Teaching: Test without a model\n"
                       f"- Next: Try another audience\n\n{blocks}\n## Reflection\n"
                       "Check for ambiguity in a new message. [Course](../Overview.md)\n")
        self.checkpoint(n, "- Considered: 4\n" if n > 4 else "")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.vault = Path(tmp.name).resolve() / "Academy"
        self.course = self.vault / "Courses" / "volunteers"
        self.vault_command("new", "volunteers", "Coordinating volunteers")
        self.profile = self.course / "PROFILE.md"
        self.profile.write_text("# Coordinating volunteers\n- Course status: active\n"
                                "## Milestones\n- [ ] Write an actionable message\n",
                                encoding="utf-8")
        self.close(1, observation("Owner", 2, 2, "Named a person after a cue",
                                  "- Error: Vague recipient\n- Retest: Route an alert"))
        self.assertIn("review 2 (open error)", self.view("--progress"))
        self.close(2, observation("Owner", 3, 0, "Explained who could act on the alert",
                                  "- Resolved: Identified a specific volunteer independently"))
        self.close(3, observation("Deadline", 2, 1, "Added a time after a question"))
        self.close(4, observation("Tone", 3, 0, "Justified respectful language"))
        progress = self.view("--progress")
        self.assertIn("Owner | Independent in session 2 | hint 0 | review 4 (due)", progress)
        self.assertIn("Deadline | Assisted in session 3 | hint 1 | review 4 (due)", progress)
        self.assertIn("consider now", self.view("--next"))

    def test_choose_review_instead_of_exam(self):
        self.checkpoint(4, "- Considered: 4\n- Check: none\n")
        self.assertRegex(self.view("--next"), r"Optional review · (Owner|Deadline)")
        self.vault_command("refresh")
        page = (self.course / "Overview.md").read_text(encoding="utf-8")
        self.assertIn("reviews_due: 2", page)
        self.assertIn("consider after 8 completed", page)

    def test_review_vacation_does_not_cancel_the_assessment_decision(self):
        self.checkpoint(4, "- Considered: 0\n\n## Review holds\n- return: *\n")
        self.assertIn("consider now", self.view("--next"))
        self.assertIn("consider now", self.view("--progress"))
        self.vault_command("refresh")
        page = (self.course / "Overview.md").read_text(encoding="utf-8")
        self.assertIn("reviews_due: 0", page)
        self.assertIn("consider now", page)
        self.assertNotIn("Optional review", page)
        self.checkpoint(4, "- Considered: 4\n\n## Review holds\n- return: *\n")
        self.assertIn("paused", self.view("--next"))

    def test_handoff_catches_a_close_count_copied_into_open_session(self):
        body = ("\n## Unfinished task\n- Mode: practice\n- Open: {}\n- Task: B5 message\n"
                "- Aids: One outline, then a smaller cue\n- Criterion: Give a time\n"
                "- Hint: 4\n- Move: Draft pending\n")
        for value in ("4", "6", "005", "five"):
            self.checkpoint(4, "- Considered: 4\n", body.format(value))
            result = subprocess.run(
                [sys.executable, "-B", str(TOOLS / "academy.py"), "--doctor", str(self.course)],
                capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Open must be After + 1", result.stderr)
            self.assertIn("Verify checkpoint", self.view("--next"))
        self.checkpoint(4, "- Considered: 4\n", body.format(5))
        self.assertIn("4 completed", self.view("--doctor"))
        self.assertIn("Resume", self.view("--next"))
        self.assertIn("Session 5 (paused)", self.view("--progress"))

    def test_missing_routine_decision_survives_voluntary_test_and_graduation(self):
        self.close(5, observation("Owner", 3, 0, "Explained recipient"),
                   assessment="solo\n- Challenge: New team\n- Result: Met\n"
                              "- Critique: Check a shift change")
        self.checkpoint(5, "- Considered: 0\n")
        self.assertIn("decision after session 4", self.view("--doctor"))
        self.assertIn("consider now", self.view("--next"))
        self.profile.write_text(self.profile.read_text(encoding="utf-8").replace(
            "status: active", "status: completed"), encoding="utf-8")
        self.assertIn("decision after session 4", self.view("--doctor"))
        self.assertIn("off", self.view("--next"))
        self.checkpoint(5, "- Considered: 5\n")
        self.assertIn("0 warnings", self.view("--doctor"))

    def test_timeline_preserves_unaided_then_assisted_and_missing(self):
        self.close(5, observation("Deadline", 3, 0, "Explained local noon")
                   + "## After assessment\n"
                   + observation("مهلت", 2, 1, "Named zone with help", "- Id: deadline"),
                   assessment="solo\n- Challenge: Time zones\n- Result: Met\n"
                              "- Critique: Check a remote team")
        self.close(6, observation("مهلت", 0, 0, "Audio unavailable", "- Id: deadline")
                   + observation("Owner", 3, 0, "Explained ownership"))
        timeline = self.view("--history")
        self.assertIn("5 | solo | Deadline | Independent | H0 | Explained local noon", timeline)
        self.assertIn("5 | later practice | مهلت | Assisted | H1 | Named zone with help", timeline)
        self.assertIn("6 | practice | مهلت | Unknown | H0 | Audio unavailable", timeline)
        heatmap = self.view("--heatmap")
        self.assertIn("مهلت | - | - | A | - | I/A | ?", heatmap)
        self.assertNotIn("Deadline |", heatmap)
        self.assertNotIn("Explained local noon", heatmap)
        self.assertIn("Assisted in session 5", self.view("--progress"))
        self.checkpoint(6, "- Check: due\n")
        for flag in ("--heatmap", "--history"):
            output = self.view(flag)
            self.assertIn("withheld", output)
            for clue in ("Deadline", "مهلت", "noon", "Assisted", "Owner"):
                self.assertNotIn(clue, output)

    def test_return_conversion_recheck_appeal_and_graduation(self):
        # A long absence and a different task preserve the original due dates.
        self.checkpoint(4, "- Considered: 4\n\n## Review holds\n- return: *\n")
        self.close(5, observation("Heading", 3, 0, "Explained the audience in the title"))
        self.checkpoint(5, "- Considered: 4\n\n## Review holds\n- return: *\n")
        self.assertIn("review 4 (deferred)", self.view("--progress"))
        # A cue for B before grading makes the whole check practice.
        self.close(6, observation("Owner", 3, 0, "Explained who could act before any help")
                   + observation("Deadline", 2, 2, "Correct after a concept hint"))
        self.checkpoint(6, "- Considered: 4\n- Check: due\n")
        self.assertIn("independent check", self.view("--next"))
        self.assertIn("withheld", self.view("--history"))
        # The next check is already judged. The exercise after it is still open.
        self.checkpoint(6, "- Considered: 4\n- Check: due\n",
                        "\n## Unfinished task\n- Open: 7\n- Mode: practice\n- AfterExam: yes\n"
                        "- Task: P7 adapt the local time\n- Criterion: Usable date\n"
                        "- Hint: 2\n- Aids: Concept cue\n- Move: Awaiting revision\n"
                        "## Pending evidence\n- Verdict: E7 both independent with reasons\n")
        self.assertIn("6 completed", self.view("--doctor"))
        self.assertIn("Resume", self.view("--next"))
        self.assertIn("evaluated, pending close", self.view("--progress"))
        self.close(7, observation("Owner", 3, 0, "Justified the recipient")
                   + observation("Deadline", 3, 0, "Justified local date")
                   + "## After assessment\n"
                   + observation("Deadline", 2, 2, "Revised after time zone cue"),
                   assessment="solo\n- Challenge: New brief\n- Result: Met both\n"
                              "- Critique: Try multiple deadlines")
        self.assertIn("consider after 8", self.view("--progress"))
        self.assertIn("Deadline | Assisted in session 7 | hint 2 | review 8",
                      self.view("--progress"))
        self.assertIn("I/A", self.view("--heatmap"))
        # A correction to practice counts once and does not create an exam.
        self.close(8, observation("Deadline", 3, 0, "Original UTC equivalent accepted on appeal"))
        self.assertIn("consider now", self.view("--next"))
        self.checkpoint(8, "- Considered: 8\n- Check: due\n")
        self.close(9, observation("Owner", 4, 0, "Reassigned by shift",
                                  "- Transfer: Used a new roster")
                   + observation("Deadline", 3, 0, "Explained UTC time"),
                   assessment="solo\n- Challenge: Final handoff\n- Result: Met both\n"
                              "- Critique: Revisit overload")
        self.checkpoint(9, "- Considered: 8\n- Check: none\n")
        self.profile.write_text(self.profile.read_text(encoding="utf-8").replace(
            "status: active", "status: completed"), encoding="utf-8")
        self.vault_command("refresh")
        self.vault_command("check")
        self.assertIn("off", self.view("--next"))
        self.assertIn("9 completed", self.view("--doctor"))
        self.assertIn("7 | solo | Deadline | Independent", self.view("--history"))
        self.assertIn("reviews_due: 0", (self.vault / "Home.md").read_text(encoding="utf-8"))

    def test_skip_and_vacation_do_not_reschedule_or_repeat_offers(self):
        self.checkpoint(4, "- Considered: 4\n")
        observed = self.view("--next")
        self.assertIn("Deadline", observed)
        history = self.course / "sessions"
        original = {f.name: f.read_bytes() for f in history.iterdir()}
        for hold, allowed, due in (("return: deadline", "Owner", 1),
                                  ("9999-12-31: *", "paused", 0),
                                  ("2001-01-01: *", "Deadline", 2)):
            self.checkpoint(4, "- Considered: 4\n\n## Review holds\n- " + hold + "\n")
            self.assertIn(allowed, self.view("--next"))
            self.assertIn("Deadline | Assisted in session 3 | hint 1 | review 4", self.view("--progress"))
            self.vault_command("refresh")
            self.assertIn(f"reviews_due: {due}", (self.vault / "Home.md").read_text())
            self.vault_command("check")
        self.checkpoint(4, "- Considered: 4\n- Check: due\n\n## Review holds\n- return: *\n")
        self.assertIn("independent check", self.view("--next"))
        self.checkpoint(4, "- Considered: 4\n")
        self.assertEqual(self.view("--next"), observed)
        self.assertEqual(original, {f.name: f.read_bytes() for f in history.iterdir()})

    def test_partial_hold_never_repeats_a_stale_free_text_suggestion(self):
        for holds, expected in (("- return: deadline", "Owner"),
                                ("- return: deadline\n- return: owner", "deferred")):
            self.checkpoint(4, "- Considered: 4\n\n## Review holds\n" + holds + "\n")
            checkpoint = self.course / "NEXT.md"
            original = checkpoint.read_text().replace("Ask for an owner and deadline",
                                                      "STALE · مرور زمان تحویل")
            checkpoint.write_text(original, encoding="utf-8")
            self.vault_command("refresh")
            self.assertIn(expected, self.view("--next"))
            for text in (self.view("--progress"), self.view("--next"),
                         (self.course / "Overview.md").read_text()):
                self.assertNotIn("STALE", text)
            self.assertEqual(original, checkpoint.read_text())

    def test_completed_course_stops_prompts_with_practice_still_paused(self):
        self.checkpoint(4, "- Considered: 4\n",
                        "\n## Unfinished task\n- Mode: practice\n- Task: Role-play\n"
                        "- Criterion: Give a time\n- Aids: Hint\n"
                        "- Hint: 1\n- Move: One attempt, feedback pending\n")
        text = self.profile.read_text(encoding="utf-8")
        self.profile.write_text(text.replace("status: active", "status: completed"), encoding="utf-8")
        self.assertIn("off", self.view("--next"))
        self.vault_command("refresh")
        for text in (self.view("--progress"), (self.course / "Overview.md").read_text(),
                     (self.vault / "Home.md").read_text()):
            self.assertNotIn("Resume", text)
            self.assertNotIn("Ask for an owner", text)
        self.assertIn("Hint: 1", (self.course / "NEXT.md").read_text())

    def test_requested_maintenance_check_precedes_any_targeted_review(self):
        text = self.profile.read_text(encoding="utf-8")
        self.profile.write_text(text.replace("status: active", "status: maintenance"), encoding="utf-8")
        self.checkpoint(4, "- Check: due\n")
        self.assertIn("independent check", self.view("--next"))
        self.vault_command("refresh")
        for output in (self.view("--progress"), self.view("--mermaid"),
                       (self.course / "Overview.md").read_text()):
            self.assertNotIn("Deadline", output)
            self.assertNotIn("actionable", output)
            self.assertNotIn("consider now", output)
        self.checkpoint(4, "- Check: none\n")
        self.assertIn("Optional review", self.view("--next"))

    def test_pause_transfer_later_coaching_and_maintenance(self):
        self.checkpoint(4, "- Considered: 4\n- Check: due\n",
                        "\n## Unfinished task\n- Mode: assessment\n- Task: Remote team\n"
                        "- Criterion: Name an owner and a deadline\n- Aids: None\n"
                        "- Hint: 0\n- Move: Submitted. Awaiting evaluation.\n")
        self.assertIn("Resume", self.view("--next"))
        self.vault_command("refresh")
        page = (self.course / "Overview.md").read_text(encoding="utf-8")
        self.assertIn("completed: 4", page)
        for output in (page, self.view("--progress"), self.view("--mermaid")):
            for clue in ("owner", "deadline", "actionable", "volunteer request"):
                self.assertNotIn(clue, output.lower())

        # A local handoff becomes a remote one. Only the deadline needs coaching.
        self.close(5, observation("Owner", 4, 0, "Explained the on-call rotation",
                                  "- Transfer: Chose the awake regional lead")
                   + observation("Deadline", 1, 0, "Left the time zone ambiguous")
                   + "## After assessment\n"
                   + observation("Deadline", 2, 2, "Added UTC after a cue"),
                   assessment="solo\n- Challenge: Remote handoff\n- Result: Partial\n"
                              "- Critique: Use a new time zone next time")
        progress = self.view("--progress")
        self.assertIn("Owner | Transfer in session 5 | hint 0 | review 9", progress)
        self.assertIn("Deadline | Assisted in session 5 | hint 2 | review 6", progress)
        history = self.course / "sessions"
        original = (history / "0005.md").read_bytes()
        profile = self.profile.read_text(encoding="utf-8")
        for status in ("completed", "maintenance"):
            self.profile.write_text(profile.replace("status: active", f"status: {status}"),
                                    encoding="utf-8")
            if status == "completed":
                self.assertIn("off", self.view("--next"))
            else:
                self.assertRegex(self.view("--next"), r"Optional review · (Deadline|Tone)")
        self.close(6, observation("Deadline", 3, 0, "Explained a fresh time-zone conversion"))
        self.assertIn("Tone", self.view("--next"))  # The other due skill remains.
        self.profile.write_text(profile.replace("status: active", "status: completed"),
                                encoding="utf-8")
        self.vault_command("refresh")
        self.vault_command("check")
        self.assertIn("reviews_due: 0", (self.vault / "Home.md").read_text(encoding="utf-8"))
        self.assertIn("Deadline | Independent in session 6", self.view("--progress"))
        self.assertEqual((history / "0005.md").read_bytes(), original)
