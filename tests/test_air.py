"""Exercise the AIR command-line helpers with fictional material."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


AIR = Path(__file__).resolve().parents[1] / "skills/adaptive-incremental-reading"


class ReadingEdition(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def helper(self, name, *args):
        return subprocess.run([sys.executable, "-B", AIR / "scripts" / name, *args],
                              cwd=self.root, capture_output=True, text=True)

    def test_source_boundaries(self):
        (self.root / "book.md").write_text("line\n" * 160 + "شکل ۱", encoding="utf-8")
        result = self.helper("extract.py", "book.md", "parts")
        self.assertEqual(result.returncode, 0, result.stderr)
        units = json.loads((self.root / "parts/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([u["locator"] for u in units], ["lines 1–160", "lines 161–161"])
        self.assertIn("inspect visuals", units[1]["flags"])

    def test_map_coverage_and_legacy_editions(self):
        schema = (AIR / "references/edition.md").read_text(encoding="utf-8")
        book = json.loads(schema.split("~~~json")[1].split("~~~")[0])
        source = self.root / "book.json"
        first = book["levels"][0]["units"]
        first.append(dict(first[0], id="queue", topic="queue", title="`Queue`",
                          delta="`Producer • Consumer`", blocks=["صف پیام را نگه می‌دارد."]))
        group = book["map"]["groups"][0]
        group["units"].append("queue")
        group["title"] = "Messages & Events"
        source.write_text(json.dumps(book), encoding="utf-8")
        result = self.helper("render.py", source, "reader.html")
        self.assertEqual(result.returncode, 0, result.stderr)
        html = (self.root / "reader.html").read_text(encoding="utf-8")
        self.assertLess(html.index('class="tree"'), html.index('<article'))
        self.assertIn('href="#unit-queue"', html)
        self.assertIn('Messages &amp; Events', html)
        self.assertIn('Producer • Consumer', html)
        self.assertNotIn('id="copy-map"', html)
        for ids in (["change"], ["change", "queue", "queue"], ["change", "missing"]):
            group["units"] = ids
            source.write_text(json.dumps(book), encoding="utf-8")
            result = self.helper("render.py", source, "invalid.html")
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((self.root / "invalid.html").exists())
        del book["map"]
        source.write_text(json.dumps(book), encoding="utf-8")
        result = self.helper("render.py", source, "legacy.html")
        self.assertEqual(result.returncode, 0, result.stderr)
        html = (self.root / "legacy.html").read_text(encoding="utf-8")
        self.assertIn('class="lead"', html)
        self.assertNotIn('class="tree"', html)

    def test_reading_paths_and_invalid_prerequisite(self):
        schema = (AIR / "references/edition.md").read_text(encoding="utf-8")
        book = json.loads(schema.split("~~~json")[1].split("~~~")[0])
        unit = book["levels"][1]["units"][0]
        unit["blocks"].append("<script>alert(1)</script>")
        source = self.root / "book.json"
        source.write_text(json.dumps(book), encoding="utf-8")
        result = self.helper("render.py", source, "reader.html")
        self.assertEqual(result.returncode, 0, result.stderr)
        html = (self.root / "reader.html").read_text(encoding="utf-8")
        self.assertIn('dir="rtl"', html)
        self.assertIn('href="#unit-change"', html)
        self.assertIn('&lt;script&gt;', html)
        self.assertNotIn('<script>alert(1)', html)
        unit["requires"] = ["missing"]
        source.write_text(json.dumps(book), encoding="utf-8")
        result = self.helper("render.py", source, "invalid.html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing or forward prerequisite", result.stderr)
        self.assertFalse((self.root / "invalid.html").exists())
