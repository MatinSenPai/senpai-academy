"""Tests for the offline generated-interactive quality gate."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "tools" / "interactive_quality.py"
REFERENCE = ROOT / "examples/interactive/ownership.html"
REQUEST_REFERENCE = ROOT / "examples/interactive/request-journey.html"


class InteractiveQualityGateChecks(unittest.TestCase):
    def run_gate(self, *files):
        return subprocess.run([sys.executable, "-B", str(GATE), *(str(p) for p in files)],
                              cwd=ROOT, capture_output=True, text=True, timeout=15)

    def test_reference_passes(self):
        result = self.run_gate(REFERENCE)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS", result.stdout)

    def test_request_journey_reference_passes(self):
        result = self.run_gate(REQUEST_REFERENCE)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS", result.stdout)

    def test_missing_static_snapshot_is_rejected(self):
        source = REFERENCE.read_text(encoding="utf-8")
        source = source.replace("snapshot", "removed").replace("Snapshot", "removed")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing-snapshot.html"
            path.write_text(source, encoding="utf-8")
            result = self.run_gate(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing static before/after snapshot", result.stdout)

