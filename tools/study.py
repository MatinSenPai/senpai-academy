"""Offline material for isolated teaching trials. No model, network or learner record."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from academy import require

PHASES = ("near", "transfer", "return14", "return28")
BANK = Path(__file__).resolve().parents[1] / "tests" / "study.json"


def reject_duplicate_keys(pairs):
    """Reject ambiguous JSON instead of silently accepting the last duplicate."""
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key")
        result[key] = value
    return result


def items():
    require(BANK.is_file() and not BANK.is_symlink(), "Use the checked-in study bank")
    data = json.loads(BANK.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    seen = set()
    for row in data:
        require(isinstance(row, dict) and set(row) == {"id", "topic", "lesson", "answers", *PHASES}
                and isinstance(row["answers"], dict) and set(row["answers"]) == set(PHASES),
                "Check the study fields")
        texts = [row[k] for k in ("id", "topic", "lesson", *PHASES)]
        require(all(isinstance(t, str) and t.strip() for t in texts + list(row["answers"].values()))
                and row["id"] not in seen and len(set(texts[3:])) == len(PHASES),
                "Missing or duplicate study item")
        seen.add(row["id"])
        # Changing a rule, question or key invalidates earlier response files.
        digest = hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()[:16]
        yield f"{row['id']}-{digest}", row


def score(keys, replies):
    """Count first replies only. A matching string makes no claim about reasoning."""
    counts = dict(total=len(keys), matched=0, mismatched=0, abstained=0, assisted=0, unrun=len(keys))
    seen = set()
    for line in replies:
        row = json.loads(line, object_pairs_hook=reject_duplicate_keys)
        require(isinstance(row, dict) and set(row) == {"case", "answer", "aided"}
                and type(row["aided"]) is bool and isinstance(row["case"], str)
                and isinstance(row["answer"], str) and row["answer"].strip(),
                "Expected case, short answer and a boolean aided flag")
        case = row["case"]
        require(case in keys and case not in seen, "Unknown, stale or duplicate case")
        seen.add(case)
        answer = row["answer"].strip()
        if row["aided"]:
            outcome = "assisted"
        elif answer == "?":
            outcome = "abstained"
        else:
            outcome = "matched" if answer == keys[case] else "mismatched"
        counts[outcome] += 1
        counts["unrun"] -= 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("lesson", *PHASES))
    parser.add_argument("--score", action="store_true", help="Read one condition as JSON Lines on stdin")
    args = parser.parse_args()
    try:
        cases = {f"{key}-{args.phase}": row for key, row in items()}
        if args.score:
            require(args.phase != "lesson", "Score an attempt, not a lesson")
            print(json.dumps(score({k: r["answers"][args.phase] for k, r in cases.items()}, sys.stdin)))
        else:
            for key, row in cases.items():
                print(json.dumps(dict(case=key, text=row[args.phase]), ensure_ascii=False))
    except (ValueError, RecursionError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
