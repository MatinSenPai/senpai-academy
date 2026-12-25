"""Preview Academy Native UTF-8 JSON Lines cards locally without showing answers or saving."""

import argparse
import json
from pathlib import Path
import sys
import unicodedata


FORMATS = {"basic", "reverse", "cloze", "contrast", "sequence", "scenario", "error", "diagram"}
REQUIRED = {"id", "skill", "format", "front", "back"}


def unique_fields(pairs):
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError("repeated field")
    return values


def parse(raw):
    try:
        card = json.loads(raw, object_pairs_hook=unique_fields)
    except (json.JSONDecodeError, RecursionError):
        raise ValueError("invalid JSON") from None
    if not isinstance(card, dict) or not REQUIRED <= card.keys() <= REQUIRED | {"source"}:
        raise ValueError("expected five required fields and optional source")
    for value in card.values():
        if not isinstance(value, str) or not value.strip():
            raise ValueError("expected nonempty text")
        try:
            value.encode("utf-8")
        except UnicodeError:
            raise ValueError("invalid Unicode") from None
    if card["format"] not in FORMATS:
        raise ValueError("unknown card format")
    return card


def scan(path, label, cards, cues):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"{label} must be a regular file")
    unchanged = issues = 0
    start = len(cards)
    with path.open(encoding="utf-8-sig") as source:
        for index, line in enumerate(source, 1):
            try:
                card = parse(line)
                key = card["id"]
                if key in cards:
                    if cards[key] != card:
                        raise ValueError("ID conflict, retain the original")
                    unchanged += 1
                    continue
                # Preserve case and internal spacing. A code example may depend on both.
                cue = unicodedata.normalize("NFC", card["front"].strip())
                if cue in cues:
                    raise ValueError("same cue under a different ID, confirm variation")
                cues.add(cue)
                cards[key] = card
            except ValueError as exc:
                print(f"{label} line {index} · {exc}", file=sys.stderr)
                issues += 1
    return len(cards) - start, unchanged, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("incoming", type=Path)
    parser.add_argument("--against", type=Path, help="Current collection for this course")
    args = parser.parse_args()
    cards, cues = {}, set()
    try:
        if args.against and scan(args.against, "current", cards, cues)[2]:
            return 1
        new, unchanged, issues = scan(args.incoming, "incoming", cards, cues)
    except (UnicodeError, OSError):
        print("Cannot read the selected UTF-8 collection.", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    print(f"Preview · {new} new · {unchanged} unchanged · {issues} need review. Nothing saved.")
    return int(issues > 0)


if __name__ == "__main__":
    sys.exit(main())
