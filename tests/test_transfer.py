"""Public offline course experiments on synthetic tasks only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TransferBenchmark(unittest.TestCase):
    def command(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "tools/benchmark.py"),
                               "transfer", *args], capture_output=True, text=True, timeout=10)

    def test_cold_comparison_separates_missing_conventions_and_clock_format(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "answers.jsonl"
            samples = [("geo-9", ["۲۳:۰۰", "+0"]), ("geo-7", ["10:30", 1]),
                       ("mira-6", ["؟", "?"]), ("parcel-6", [1, -999]),
                       ("geo-6", ["32:00", 60])]
            path.write_text("\n".join(json.dumps(dict(case=k, pair=p, why="Reason", hint=0))
                                      for k, p in samples))
            self.assertEqual(json.loads(self.command("--reviews", str(path)).stdout)["matched"], 1)
            result = self.command("--reviews", str(path), "--cold")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), dict(
                general=dict(total=84, matched=1, mismatched=2, assisted=0, abstained=0, unrun=81),
                invented=dict(total=12, matched=0, mismatched=1, assisted=0, abstained=1, unrun=10)))

    def test_blind_task_export_and_scoring(self):
        raw = self.command()
        self.assertEqual(raw.returncode, 0, raw.stderr)
        items = [json.loads(line) for line in raw.stdout.splitlines()]
        self.assertEqual(len(items), 16 * 6)
        self.assertTrue(all(set(row) == {"case", "question"} for row in items))
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "answers.jsonl"
            def answer(case, pair, hint=0):
                return json.dumps(dict(case=case, pair=pair, why="A separate check", hint=hint))
            rows = [answer("geo-7", ["10:00", "۱"]), answer("sql-8", [8, 6], 2),
                    answer("percent-9", [90, 100])]
            path.write_text("\n".join(rows))
            scored = self.command("--reviews", str(path))
            self.assertEqual(scored.returncode, 0, scored.stderr)
            self.assertEqual(json.loads(scored.stdout),
                             dict(total=96, matched=1, mismatched=1, assisted=1, unrun=93))
            path.write_text("\n".join(rows + rows))
            self.assertEqual(self.command("--reviews", str(path)).returncode, 1)
