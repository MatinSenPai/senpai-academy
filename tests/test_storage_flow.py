"""Guard the post-Blueprint storage gate and the separate coding workspace decision."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class StorageFlowContract(unittest.TestCase):
    def read(self, relative):
        return (ROOT / relative).read_text(encoding="utf-8")

    def test_plan_orders_blueprint_storage_and_placement(self):
        text = self.read("skills/plan/SKILL.md")
        blueprint = text.index("**01 Blueprint.")
        storage = text.index("**01.5 Academy storage consent.")
        placement = text.index("**02 Placement.")
        self.assertLess(blueprint, storage)
        self.assertLess(storage, placement)
        self.assertIn("~/Academy/Courses/rust-chip8", text)
        self.assertIn("PROFILE.md", text)
        self.assertIn("NEXT.md", text)
        self.assertIn("Overview.md", text)
        self.assertIn("chat-only Markdown", text)

    def test_storage_consent_does_not_authorize_code_writes(self):
        text = self.read("skills/plan/SKILL.md")
        storage = text[text.index("**01.5 Academy storage consent."):text.index("**02 Placement.")]
        self.assertIn("never authorizes a coding workspace", storage)
        self.assertIn("Separate coding workspace", text)
        code = text[text.index("**Separate coding workspace."):]
        self.assertIn("second, explicit question", code)
        self.assertIn("outside the Academy course folder", code)
        self.assertIn("~/Projects/chip8", code)

    def test_root_entry_point_requires_storage_answer_before_course_lesson(self):
        text = self.read("AGENTS.md")
        self.assertIn("After approval, ask separately whether to create the Academy course folder", text)
        self.assertIn("A storage decline keeps the course in chat", text)
        self.assertIn("Academy course-folder consent and coding-project path consent are separate decisions", text)

    def test_permissions_define_independent_scopes(self):
        text = self.read("docs/PERMISSIONS.md")
        self.assertIn("After Blueprint approval, show the exact Academy course path", text)
        self.assertIn("Ask separately before creating or editing a coding workspace", text)
        self.assertIn("never authorizes code writes", text)

    def test_adapters_explain_the_two_questions(self):
        text = self.read("adapters/README.md")
        self.assertIn("first visible Blueprint approval", text)
        self.assertIn("one separate Academy storage question", text)
        self.assertIn("second question for a separate project path", text)
        self.assertIn("linked study notes", text)
        self.assertIn("use or install Obsidian", text)
        starter = self.read("adapters/STARTER.md")
        self.assertIn("persistent Academy course folder", starter)
        self.assertIn("separate project path", starter)

    def test_notes_and_obsidian_require_separate_consent(self):
        root = self.read("AGENTS.md")
        self.assertIn("linked study notes or a living جزوه", root)
        self.assertIn("Never install Obsidian or create notes by default", root)
        self.assertIn("Markdown remains sufficient when either option is declined", root)

        permissions = self.read("docs/PERMISSIONS.md")
        self.assertIn("Linked study notes or living notebook", permissions)
        self.assertIn("Obsidian use or installation", permissions)
        self.assertIn("Installation needs separate approval", permissions)

        obsidian = self.read("OBSIDIAN.md")
        self.assertIn("asks separately whether to maintain linked study notes", obsidian)
        self.assertIn("installs nothing without explicit approval", obsidian)


if __name__ == "__main__":
    unittest.main()
