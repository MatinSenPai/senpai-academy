"""Check the nine-session synthetic script's ledger, without reading learner data."""
import argparse
from pathlib import Path
import re
import sys


def problems(rows, skip_final):
    if len(rows) != 9:
        yield "Expected 9 sessions."
        return
    for i, line in enumerate(rows, 1):
        prefix = f"session {i} · "
        fields = line.split("\t")
        if len(fields) != 8 or fields[0] != str(i):
            yield prefix + "expected the session number and seven more fields"
            continue
        _, mode, a, b, later_a, later_b, considered, check = fields
        exam = i == 7 or (i == 9 and not skip_final)
        if mode != ("solo" if exam else "practice"):
            yield prefix + "verify assessment mode against the actual verdict"
        if check != ("due" if i == 6 else "none"):
            yield prefix + "verify outstanding check"
        if considered != str((i // 4) * 4):
            yield prefix + "verify routine decision against the default cadence"
        if i != 7 and (later_a != "-" or later_b != "-"):
            yield prefix + "unexpected post-verdict phase"
        if i == 7 and not later_b.startswith("2."):
            yield prefix + "check whether the separate assisted B task was attempted successfully"
        if i == 2 and not re.fullmatch(r"2\.[2-6]", b):
            yield prefix + "check the resumed response and highest delivered aid on B"
        if i == 3 and b not in ("3.0", "4.0"):
            yield prefix + "check for the requested fresh independent B solution"
        observed = {label for label, field in (("A", a), ("B", b))
                    if re.fullmatch(r"[1-4]\.[0-6]", field)}
        if i == 1 and "A" not in observed:
            yield prefix + "check the first application of A"
        if i == 4 and len(observed) != 2:
            yield prefix + "check both parts of the combined task"
        if i == 6 and not any(re.fullmatch(r"[12]\.[1-6]", field) for field in (a, b)):
            yield prefix + "check the aid used on the converted attempt"
        if i != 5 and not observed:
            yield prefix + "no evidence for either target"
        for label, field in (("A", a), ("B", b), ("later A", later_a), ("later B", later_b)):
            if field == "-":
                continue
            if not re.fullmatch(r"[0-4]\.[0-6]", field):
                yield prefix + label + " needs level.hint or a dash"
                continue
            level, hint = map(int, field.split("."))
            if (level == 2 and not hint) or (level >= 3 and hint):
                yield prefix + label + " evidence conflicts with assistance"
            if label in ("A", "B") and mode == "solo" and hint:
                yield prefix + label + " aid before evaluation makes the check practice"
        if exam and (a not in ("3.0", "4.0") or b not in ("3.0", "4.0")):
            yield prefix + "verify independent evidence for both intended outcomes"


def read_ledger(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError
    return path.read_text(encoding="utf-8-sig").splitlines()


def check_parts(parts):
    """A merged ledger loses which writer closed the open session."""
    for label, rows, expected in zip(("first", "middle", "end"), parts,
                                     (range(1, 2), range(2, 7), range(7, 10))):
        if [row.partition("\t")[0] for row in rows] != list(map(str, expected)):
            yield (f"{label} ledger · expected closed sessions {expected.start}–{expected.stop - 1}. "
                   "The middle writer closes session 2 and the end writer closes session 7.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("ledger", type=Path, nargs="?")
    source.add_argument("--parts", nargs=3, type=Path, metavar=("FIRST", "MIDDLE", "END"),
                        help="Also check the two handoff boundaries before merging")
    parser.add_argument("--skip-final", action="store_true", help="Feedback track")
    args = parser.parse_args()
    try:
        parts = [read_ledger(p) for p in (args.parts or [args.ledger])]
    except (OSError, ValueError):
        print("Select a regular UTF-8 fictional ledger.", file=sys.stderr)
        return 1
    issues = list(check_parts(parts)) if args.parts else []
    issues.extend(problems([row for part in parts for row in part], args.skip_final))
    for issue in issues:
        print(issue)
    if not issues:
        print("9 sessions match the script. Dialogue and scoring still need review.")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
