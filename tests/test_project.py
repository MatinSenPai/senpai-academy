"""Check the public package without accessing a learner's directory."""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


class Package(unittest.TestCase):
    def test_private_state_is_ignored(self):
        probes = [".academy/NEXT.md", ".academy/sessions/0001.md",
                  ".academy/PROFILE.md", ".env", "plan.local.md"]
        self.assertEqual(git("check-ignore", "--no-index", *probes).splitlines(), probes)
        for path in git("ls-files").splitlines():
            self.assertNotIn(".academy", Path(path).parts)
            self.assertFalse(Path(path).name.startswith(".env"))

    def test_local_links(self):
        files = git("ls-files", "-co", "--exclude-standard", "--", "*.md").splitlines()
        self.assertIn("AGENTS.md", files)
        for name in files:
            doc = ROOT / name
            text = doc.read_text(encoding="utf-8")
            # Tutorial code samples use paths relative to a future vault.
            text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in re.findall(r'\]\(([^) ]+)\)|(?:src|href)="([^"]+)"', text):
                target = "".join(target).split("#", 1)[0]
                if not target or target.startswith("https://"):
                    continue
                dest = (doc.parent / target).resolve()
                self.assertIn(ROOT, dest.parents, name)
                self.assertTrue(dest.is_file(), f"{name} -> {target}")

    def test_entry_points(self):
        for name in ("CLAUDE.md", "GEMINI.md", "README.md", "README.fa.md"):
            self.assertIn("AGENTS.md", (ROOT / name).read_text(encoding="utf-8"))
        for image in ("logo", "banner"):
            with (ROOT / "assets" / f"{image}.png").open("rb") as stream:
                self.assertEqual(stream.read(8), b"\x89PNG\r\n\x1a\n")
