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
