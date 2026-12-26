"""Public behavior of the offline fictional learning trials."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools" / "study.py"


class Study(unittest.TestCase):
    def run_cli(self, stage, records=None, valid=True):
        args = [sys.executable, "-B", str(TOOL), stage]
        if records is not None:
            args.append("--score")
        proc = subprocess.run(args, input="\n".join(map(json.dumps, records or [])),
                              capture_output=True, text=True, timeout=10)
        self.assertNotIn("Traceback", proc.stderr)
        self.assertEqual(proc.returncode, 0 if valid else 1, proc.stderr)
        if valid:
            return [json.loads(line) for line in proc.stdout.splitlines()]

    def test_isolated_stages_and_stale_answers(self):
        bank = json.loads(Path(__file__).with_name("study.json").read_text(encoding="utf-8"))
        seen = set()
        for phase in ["lesson", "near", "transfer", "return14", "return28"]:
            rows = self.run_cli(phase)
            self.assertEqual([r["text"] for r in rows], [r[phase] for r in bank])
            self.assertTrue(all(set(r) == {"case", "text"} for r in rows))
            for r in rows:
                self.assertNotIn(r["case"], seen)
                seen.add(r["case"])
        stale = dict(case=rows[0]["case"], answer="?", aided=False)
        self.run_cli("transfer", [stale], valid=False)
        self.run_cli("lesson", [], valid=False)

    def test_first_response_and_resources(self):
        rows = self.run_cli("near")
        data = [dict(case=r["case"], answer=a, aided=bool(i == 2))
                for i, (r, a) in enumerate(zip(rows, ["nela-tukvo", "d3", "23", "?"]))]
        self.assertEqual(self.run_cli("near", data), [
            dict(total=8, matched=1, mismatched=1, assisted=1, abstained=1, unrun=4)])
        self.run_cli("near", [*data, data[0]], valid=False)
        for key, value in (("answer", ""), ("aided", 0), ("case", "wrong")):
            self.run_cli("near", [dict(data[0], **{key: value})], valid=False)
        duplicate = '{"case":"%s","answer":"x","answer":"y","aided":false}' % data[0]["case"]
        self.run_cli("near", [duplicate], valid=False)
