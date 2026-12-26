"""Run the offline quality gate for a generated code-plus-animation HTML demo.

This gate checks observable contract markers and JavaScript syntax. It cannot prove
browser rendering, animation timing, or whether a model made a pedagogically sound
choice. Those still need review in a permitted preview surface.
"""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
import re
from pathlib import Path
import subprocess
import sys
import tempfile


REQUIRED_IDS = ("back", "next", "reset", "stop")


class MarkerParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.tags = []
        self.text = []
        self.live = False

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if attrs.get("aria-live"):
            self.live = True

    def handle_data(self, data):
        self.text.append(data)


def check(path: Path):
    text = path.read_text(encoding="utf-8")
    parser = MarkerParser()
    parser.feed(text)
    failures = []

    def require(condition, message):
        if not condition:
            failures.append(message)

    require(not re.search(r"(?:https?:)?//[A-Za-z0-9]", text), "external URL or protocol-relative URL")
    require(not re.search(r"\b(eval|fetch|XMLHttpRequest)\s*\(", text), "dynamic execution or network call")
    require(all(identifier in parser.ids for identifier in REQUIRED_IDS), "missing reversible control")
    require(parser.live, "missing aria-live status")
    require("prefers-reduced-motion" in text, "missing reduced-motion handling")
    require("transcript" in parser.ids or "Text state" in text or "Text fallback" in text,
            "missing text-equivalent state")
    require("predict" in text.lower() or "prediction" in text.lower(), "missing learner prediction")
    require("snapshot" in text.lower() and "before" in text.lower() and "after" in text.lower(),
            "missing static before/after snapshot")
    require(len(re.findall(r"data-(?:step|line)=", text)) >= 2, "fewer than two trace states")
    require("textContent" in text and "classList" in text, "code and state are not visibly synchronized")
    require("clearTimeout" in text and ("stopButton" in text or "cancelMotion" in text or
                                         re.search(r"function\s+(?:cancel|stop)\s*\(", text)),
            "stop control is not wired to motion cancellation")

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", text, flags=re.S | re.I)
    if scripts:
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as handle:
            handle.write("\n".join(scripts))
            script_path = Path(handle.name)
        try:
            result = subprocess.run(["node", "--check", str(script_path)], capture_output=True,
                                    text=True, timeout=10)
            require(result.returncode == 0, "JavaScript syntax check failed")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            failures.append("node --check unavailable")
        finally:
            script_path.unlink(missing_ok=True)
    else:
        failures.append("no script block")
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args(argv)
    failed = False
    for path in args.files:
        try:
            failures = check(path)
        except (OSError, UnicodeError) as exc:
            failures = [str(exc)]
        if failures:
            failed = True
            print(f"FAIL {path}")
            for failure in failures:
                print(f"  - {failure}")
        else:
            print(f"PASS {path}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
