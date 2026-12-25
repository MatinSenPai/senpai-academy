"""Regression tests use only the fictional course."""
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.academy import inspect, parse

FIXTURE = Path(__file__).parent / "fixtures" / "course"


def lesson(n, *, skill="Agreement", level=3, hint=0, exam="practice", extra=""):
    assessment = ""
    if exam != "practice":
        assessment = "- Challenge: New stall\n- Result: Assessed\n- Critique: Remove cues"
    return f"""# Session {n}

- Goal: Choose the verb
- Teaching: Test the cue
- Next: Change the context
- Assessment: {exam}
{assessment}

## Skill: {skill}

- Level: {level}
- Hint: {hint}
- Evidence: Answered and explained
{extra}
"""


class Inspector(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.course = Path(temp.name) / "course"
        shutil.copytree(FIXTURE, self.course)
        self.history = self.course / "sessions"
        self.checkpoint = self.course / "NEXT.md"

    def test_pause_no_write(self):
        def snapshot():
            return {p: p.read_bytes() for p in self.course.rglob("*") if p.is_file()}
        before = snapshot()
        n, state, exam, skills = inspect(self.course)
        self.assertEqual((n, state, exam), (4, "paused", 4))
        self.assertEqual(skills["price questions"].due, 4)
        self.assertEqual(skills["agreement"].due, 4)
        self.assertEqual(snapshot(), before)

    def test_missing_session(self):
        (self.history / "0002.md").rename(self.history / "0004.md")
        with self.assertRaisesRegex(ValueError, "Expected session"):
            inspect(self.course)

    def test_partial_close(self):
        (self.history / "0004.md").write_text(lesson(4), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "disagree"):
            inspect(self.course)

    def close_four(self, text):
        (self.history / "0004.md").write_text(text, encoding="utf-8")
        data = self.checkpoint.read_text(encoding="utf-8")
        self.checkpoint.write_text(data.replace("After: 3", "After: 4")
                                   .replace("paused", "ready"), encoding="utf-8")
        return inspect(self.course)

    def test_aided_practice_carries_exam_and_error(self):
        _, _, exam, skills = self.close_four(lesson(4, level=2, hint=1))
        self.assertEqual(exam, 4)
        self.assertEqual(skills["agreement"].due, 5)
        self.assertTrue(skills["agreement"].error)
        self.assertEqual(skills["price questions"].due, 4)

    def test_evaluated_failure_counts(self):
        _, _, exam, skills = self.close_four(lesson(4, level=1, exam="solo"))
        self.assertEqual(exam, 8)
        self.assertTrue(skills["agreement"].error)

    def test_fresh_recovery(self):
        _, _, exam, skills = self.close_four(lesson(
            4, exam="peer", extra="- Resolved: Explained the new unit"))
        self.assertEqual(exam, 8)
        self.assertFalse(skills["agreement"].error)
        self.assertEqual(skills["agreement"].due, 6)

    def test_invalid_claims(self):
        for change in (dict(hint=1), dict(hint=7), dict(level=2),
                       dict(level=5), dict(level=4), dict(level=2, hint=1, exam="solo"),
                       dict(extra="- Resolved: No old error"), dict(extra="- Level: 3"),
                       dict(extra="- Error: No retest"), dict(exam="claimed")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                parse(lesson(1, **change), 1, {})

    def test_hint_cannot_close_error(self):
        with self.assertRaisesRegex(ValueError, "Recovery"):
            self.close_four(lesson(4, level=2, hint=1, extra="- Resolved: Copied"))

    def test_spacing_cap_and_reset(self):
        skills = {}
        for n, due in ((1, 3), (3, 7), (7, 15), (15, 23)):
            parse(lesson(n), n, skills)
            self.assertEqual(skills["agreement"].due, due)
        parse(lesson(23, level=2, hint=4), 23, skills)
        self.assertEqual(skills["agreement"].due, 24)

    def test_transfer_and_unicode(self):
        skills = {}
        parse(lesson(1, skill="حرکت", level=4, extra="- Transfer: Changed task"), 1, skills)
        self.assertEqual(skills["حرکت"].due, 5)

    def test_duplicate_skill(self):
        with self.assertRaisesRegex(ValueError, "Repeated skill"):
            parse(lesson(1) + "## Skill: AGREEMENT\n", 1, {})

    def test_reflection_cannot_hide_observations(self):
        body = lesson(4, exam="solo") + "\n## Reflection\n"
        assisted = "## Skill: Price questions\n- Level: 2\n- Hint: 1\n- Evidence: Cued"
        with self.assertRaisesRegex(ValueError, "0004.md: line .*Reflection"):
            self.close_four(body + assisted)
        for fence in ("```", "~~~"):
            self.assertTrue(parse(body + fence + "md\n" + assisted + "\n" + fence, 4, {}))

    def test_mix_evaluation_with_later_practice(self):
        post = "\n## After assessment\n## Skill: Agreement\n- Level: 2\n- Hint: 1\n- Evidence: Cue"
        _, _, exam, skills = self.close_four(lesson(4, exam="solo", level=1) + post)
        self.assertEqual(exam, 8)
        self.assertEqual(skills["agreement"].due, 5)
        self.assertEqual(skills["agreement"].hint, 1)
        with self.assertRaises(ValueError):
            parse(lesson(1) + post, 1, {})
        with self.assertRaises(ValueError):
            parse(lesson(1, exam="solo", level=2, hint=1) + post, 1, {})

    def test_only_one_spacing_increment_per_session(self):
        skills = {}
        parse(lesson(1), 1, skills)
        post = "\n## After assessment\n## Skill: Agreement\n- Level: 3\n- Hint: 0\n- Evidence: New task"
        parse(lesson(3, exam="solo") + post, 3, skills)
        self.assertEqual(skills["agreement"].due, 7)

    def test_unknown_alone_does_not_finish_exam(self):
        with self.assertRaisesRegex(ValueError, "evaluated"):
            parse(lesson(4, level=0, exam="peer"), 4, {})

    def test_unavailable_followup_keeps_the_last_observed_result(self):
        skills = {}
        missing = ("## Skill: Agreement\n- Level: 0\n- Hint: 0\n"
                   "- Evidence: Recording unavailable\n")
        parse(lesson(1, exam="solo") + "\n## After assessment\n" + missing, 1, skills)
        first = skills["agreement"]
        self.assertEqual((first.level, first.observed, first.due), (3, 1, 3))
        parse(lesson(2) + missing.replace("Agreement", "Listening"), 2, skills)
        self.assertEqual(skills["listening"].level, 0)
        self.assertEqual(skills["agreement"].due, 6)
        parse(lesson(3, skill="Price") + missing, 3, skills)
        self.assertEqual((skills["agreement"].level, skills["agreement"].observed,
                          skills["agreement"].due), (3, 2, 6))
        with self.assertRaisesRegex(ValueError, "evaluated"):
            parse(lesson(4, exam="solo", level=0), 4, skills)

    def test_explicit_stable_identity_after_language_change(self):
        skills = {}
        parse(lesson(1, skill="Price questions"), 1, skills)
        parse(lesson(3, skill="پرسیدن قیمت", extra="- Id: Price questions"), 3, skills)
        self.assertEqual(list(skills), ["price questions"])
        self.assertEqual(skills["price questions"].name, "پرسیدن قیمت")
        self.assertEqual(skills["price questions"].due, 7)

    def test_linked_history(self):
        link = self.history / "0004.md"
        try:
            link.symlink_to(self.history / "0001.md")
        except OSError:
            self.skipTest("symlinks unavailable")
        with self.assertRaisesRegex(ValueError, "unsafe"):
            inspect(self.course)


if __name__ == "__main__":
    unittest.main()
