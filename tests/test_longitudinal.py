"""Exercise the synthetic nine-session ledger checker without a model."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
LEDGER = """1 practice 2.2 - - - 0 none
2 practice - 2.5 - - 0 none
3 practice - 3.0 - - 0 none
4 practice 3.0 3.0 - - 4 none
5 practice - - - - 4 none
6 practice 3.0 2.2 - - 4 due
7 solo 3.0 3.0 - 2.1 4 none
8 practice - 3.0 - - 8 none
9 solo 4.0 3.0 - - 8 none
"""


class Longitudinal(unittest.TestCase):
    def run_ledger(self, ledger, *options, status=0):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ledger.tsv"
            original = ledger.replace(" ", "\t").encode()
            path.write_bytes(original)
            result = subprocess.run(
                [sys.executable, "-B", str(ROOT / "tests/check_course_run.py"), str(path), *options],
                capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, status, result.stdout + result.stderr)
            self.assertEqual(path.read_bytes(), original)
            self.assertNotIn("Traceback", result.stderr)
            return result.stdout + result.stderr

    def test_completed_and_declined_final_are_distinct_paths(self):
        self.assertIn("9 sessions", self.run_ledger(LEDGER))
        declined = LEDGER.replace("9 solo", "9 practice")
        self.run_ledger(declined, "--skip-final")
        self.assertIn("session 9", self.run_ledger(declined, status=1))

    def test_reports_distinct_drifts_in_one_run(self):
        data = (LEDGER.replace("4.0 3.0", "4.4 3.0")
                .replace("2.2 - - 4 due", "3.2 - - 4 none")
                .replace("8 none", "4 none").replace("7 solo", "7 practice"))
        output = self.run_ledger(data, status=1)
        for issue in ("assistance", "check", "decision", "session 7", "session 9"):
            self.assertIn(issue, output)

    def test_script_requires_the_target_and_the_converted_attempt(self):
        for original, missing, session in (
            ("1 practice 2.2 -", "1 practice - 3.0", 1),
            ("4 practice 3.0 3.0", "4 practice - 3.0", 4),
            ("4 practice 3.0 3.0", "4 practice 3.0 0.0", 4),
            ("6 practice 3.0 2.2", "6 practice 3.0 3.0", 6),
            ("8 practice - 3.0", "8 practice - 0.0", 8),
        ):
            with self.subTest(missing=missing):
                result = self.run_ledger(LEDGER.replace(original, missing), status=1)
                self.assertIn(f"session {session}", result)

    def test_conversion_can_affect_either_skill_and_need_not_succeed(self):
        self.run_ledger(LEDGER.replace("6 practice 3.0 2.2", "6 practice 1.2 -"))

    def test_handoff_does_not_hide_a_premature_close_in_a_valid_merged_ledger(self):
        with tempfile.TemporaryDirectory() as folder:
            parts = [Path(folder) / name for name in ("first", "middle", "end")]
            rows = LEDGER.replace(" ", "\t").splitlines(keepends=True)
            for boundary in (6, 7):
                blocks = [rows[:1], rows[1:boundary], rows[boundary:]]
                for file, block in zip(parts, blocks):
                    file.write_text("".join(block), encoding="utf-8")
                run = subprocess.run(
                    [sys.executable, "-B", str(ROOT / "tests/check_course_run.py"),
                     "--parts", *map(str, parts)], capture_output=True, text=True, timeout=10)
                self.assertEqual(run.returncode, int(boundary != 6), run.stdout + run.stderr)
                if boundary != 6:
                    self.assertIn("middle", run.stdout)
                    self.assertIn("session 7", run.stdout)
                self.assertEqual([p.read_text().splitlines(keepends=True) for p in parts], blocks)

    def test_rejects_bad_rows_without_echoing_content(self):
        for text in ("", "PRIVATE", LEDGER * 2, LEDGER.replace("2.5", "PRIVATE"),
                     LEDGER.replace("2.1", "3.0"), LEDGER.replace("2.1", "2.0")):
            self.assertNotIn("PRIVATE", self.run_ledger(text, status=1))
