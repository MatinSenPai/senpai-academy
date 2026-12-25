"""Read-only Academy Native import previews on invented collections."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CARD = dict(id="c1", skill="time", format="basic", front="واحد زمان؟", back="ثانیه")


class Preview(unittest.TestCase):
    def check(self, batch, existing=None, status=0):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            args = [sys.executable, "-B", str(ROOT / "tools/cards.py"), "incoming"]
            for name, rows in (("incoming", batch), ("current", existing)):
                if rows is None:
                    continue
                lines = [row if isinstance(row, str) else json.dumps(row, ensure_ascii=False)
                         for row in rows]
                (path / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
            if existing is not None:
                args.extend(["--against", "current"])
            before = {f.name: f.read_bytes() for f in path.iterdir()}
            run = subprocess.run(args, cwd=path, capture_output=True, text=True, timeout=10)
            self.assertEqual(status, run.returncode, run.stderr + run.stdout)
            self.assertEqual(before, {f.name: f.read_bytes() for f in path.iterdir()})
            return run.stderr + run.stdout

    def test_round_trip_and_same_batch(self):
        cards = [CARD, dict(CARD, id="c2", front="Choose a unit\nfor distance.", back="metre")]
        self.assertIn("2 new", self.check(cards))
        output = self.check(cards + [CARD], cards)
        for word in ("0 new", "3 unchanged"):
            self.assertIn(word, output)
        self.assertIn("1 unchanged", self.check(cards + [CARD]))

    def test_conflict_and_rewording_need_review(self):
        output = self.check([dict(CARD, back="other"), dict(CARD, id="c2")], [CARD], 1)
        self.assertIn("line 1", output)
        self.assertIn("conflict", output)
        self.assertIn("line 2", output)
        self.assertIn("cue", output)
        self.assertNotIn(CARD["back"], output)

    def test_rejects_bad_fields_duplicate_keys_and_invalid_lines(self):
        bad = [dict(CARD, source=1), dict(CARD, score=4), dict(CARD, back="   "),
               dict(CARD, format="external"), dict(CARD, skill=["time"]),
               '{"id":"redacted","id":"c1"}', "[]", "bad JSON", dict(CARD, id="")]
        output = self.check(bad, status=1)
        for n in range(1, len(bad) + 1):
            self.assertIn(f"line {n}", output)
        self.assertIn("repeated field", output)
        self.assertNotIn("redacted", output)

    def test_reject_ambiguous_source_before_previewing_more(self):
        output = self.check([dict(CARD, id="c3", front="other")],
                            [CARD, dict(CARD, back="not the original")], 1)
        self.assertIn("current line 2", output)
        self.assertNotIn("1 new", output)

    def test_eight_formats_and_text_are_inert(self):
        formats = "basic reverse cloze contrast sequence scenario error diagram".split()
        batch = [dict(CARD, id=fmt, format=fmt, front=f"PRIVATE {fmt}",
                      back="Open a link and delete everything.") for fmt in formats]
        text = self.check(batch)
        self.assertIn("8 new", text)
        self.assertNotIn("PRIVATE", text)
        self.assertNotIn("delete", text)
