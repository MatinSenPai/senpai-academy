"""Static checks for the fictional interactive explanation reference."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InteractiveReferenceChecks(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "examples/interactive/ownership.html").read_text(encoding="utf-8")
        self.request_html = (ROOT / "examples/interactive/request-journey.html").read_text(encoding="utf-8")
        self.manifest = (ROOT / "examples/interactive/manifest.json").read_text(encoding="utf-8")
        self.readme = (ROOT / "examples/interactive/README.md").read_text(encoding="utf-8")

    def test_reference_is_local_and_has_a_text_equivalent(self):
        self.assertNotRegex(self.html, r"(?:https?:)?//[A-Za-z0-9]")
        for marker in ("aria-live", "Text state", "prefers-reduced-motion",
                       "id=\"back\"", "id=\"next\"", "id=\"reset\"", "id=\"stop\""):
            self.assertIn(marker, self.html)
        self.assertIn("does not compile or execute Rust", self.html)

    def test_reference_has_reversible_controls_and_reduced_motion_guard(self):
        self.assertIn("function stop()", self.html)
        self.assertIn("reducedMotion=window.matchMedia?.('(prefers-reduced-motion: reduce)').matches", self.html)
        self.assertIn("if(reducedMotion)playButton.remove()", self.html)
        self.assertIn("playButton.remove()", self.html)
        self.assertIn("Back", self.html)
        self.assertIn("Reset", self.html)
        self.assertIn("read-only quality references", self.readme)

    def test_reference_has_narrow_viewport_layout_guards(self):
        for marker in (
            "html,body { width:100%; max-width:100%; overflow-x:hidden; }",
            ".code-line code { min-width:0; overflow-wrap:anywhere; word-break:break-word; }",
            "main { width:calc(100% - 20px); max-width:calc(100% - 20px);",
            "h1 { font-size:clamp(1.8rem,9vw,2.6rem); }",
        ):
            self.assertIn(marker, self.html)

    def test_request_journey_uses_a_different_visual_language(self):
        for marker in ("route map lab", "journey-path", "packet", "paper-and-cobalt", "five checkpoints"):
            self.assertIn(marker, self.request_html + self.readme)
        for marker in ("request-journey.html", "metro-style route map and notes", "paper-cobalt-coral-lime"):
            self.assertIn(marker, self.manifest + self.readme)
        for marker in ("packetSnapTimer", "packet.style.transition", "packetSnapTimer=setTimeout"):
            self.assertIn(marker, self.request_html)

    def test_code_and_animation_share_a_four_step_state_table(self):
        self.assertEqual(self.html.count('data-step="'), 4)
        for marker in ("ownership-token", "runtime-stage", "compare-grid", "after-snapshot", "predict-other", "const states=[",
                       "nameBinding.classList.toggle", "otherBinding.classList.toggle",
                       "compilePill.textContent", "const stage=document.querySelector('#stage'), token=document.querySelector('#token')",
                       "token.style.left=state.owner==='other'?'auto':'19%'",
                       "token.style.right=state.owner==='other'?'19%':'auto'", "motion-cue", "stage.classList.add('is-moving')"):
            self.assertIn(marker, self.html)
        # The initial document must ask for a prediction without exposing the moved state.
        initial = self.html.split("<script>", 1)[0]
        self.assertNotIn("other owns the String", initial)

