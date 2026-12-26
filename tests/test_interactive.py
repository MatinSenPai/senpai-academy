"""Static checks for the fictional interactive explanation reference."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InteractiveReferenceChecks(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "examples/interactive/ownership.html").read_text(encoding="utf-8")
        self.readme = (ROOT / "examples/interactive/README.md").read_text(encoding="utf-8")

    def test_reference_is_local_and_has_a_text_equivalent(self):
        self.assertNotRegex(self.html, r"(?:https?:)?//[A-Za-z0-9]")
        for marker in ("aria-live", "Text state", "prefers-reduced-motion",
                       "id=\"back\"", "id=\"next\"", "id=\"reset\"", "id=\"stop\""):
            self.assertIn(marker, self.html)
        self.assertIn("does not compile or execute Rust", self.html)

    def test_reference_has_reversible_controls_and_reduced_motion_guard(self):
        self.assertIn("function stop()", self.html)
        self.assertIn("if(window.matchMedia?.('(prefers-reduced-motion: reduce)').matches)", self.html)
        self.assertIn("playButton.remove()", self.html)
        self.assertIn("Back", self.html)
        self.assertIn("Reset", self.html)
        self.assertIn("read-only quality references", self.readme)

