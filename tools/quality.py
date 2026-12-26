"""Optional, local consistency checks. Never grades a natural-language claim."""
from fractions import Fraction
import json
import re
import sys
import unicodedata


VERDICTS = ("yes", "no", "partial", "unknown")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def quoted(basis, question, answer):
    text = basis.strip()
    if not any(text in source for source in (question, answer)):
        for left, right in (("«", "»"), ('"', '"'), ("“", "”")):
            if text.startswith(left) and text.endswith(right):
                text = text[1:-1].strip()
                break
    if not text:
        return False
    before = r"(?<!\d)(?<!\d[.,٫٬/])" if text[0].isdecimal() else ""
    after = r"(?!\d|[.,٫٬/]\d)" if text[-1].isdecimal() else ""
    return any(re.search(before + re.escape(text) + after, source) for source in (question, answer))


def number(text):
    require(len(text) <= 80 and re.fullmatch(r"[−+-]?\d+(?:[.٫]\d+|/\d+)?", text),
            "Expected an exact integer, decimal or fraction in matching units")
    raw = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in text)
    try:
        return Fraction(raw.replace("٫", ".").replace("−", "-"))
    except ZeroDivisionError:
        raise ValueError("Undefined fraction") from None


def combine(parts, scopes=None):
    """Combine independent requirements without awarding unobserved skill."""
    require(isinstance(parts, list) and parts, "Expected at least one criterion")
    names = set()
    states = set()
    for part in parts:
        core = {"criterion", "status", "test"}
        if scopes is not None:
            core.add("scope")
        require(isinstance(part, dict) and set(part) in (core, core | {"value", "reference"})
                and all(isinstance(v, str) and v.strip() for v in part.values()),
                "Use one criterion, status and independent test per part")
        name = part["criterion"].strip().casefold()
        require(name not in names, "Duplicate criterion")
        names.add(name)
        if scopes is not None:
            require(scopes.get(part["criterion"]) == part["scope"],
                    "Check the agreed evidence scope for this criterion")
        require(part["status"] in ("yes", "no", "unknown"), "Invalid criterion status")
        if "value" in part:
            match = number(part["value"]) == number(part["reference"])
            require(part["status"] == ("yes" if match else "no"),
                    "The numeric pair disagrees with the criterion status")
        states.add(part["status"])
    if "yes" in states:
        return "yes" if len(states) == 1 else "partial"
    return "no" if "no" in states else "unknown"


def check(review):
    required = {"question", "answer", "basis", "reply"}
    require(isinstance(review, dict) and required <= review.keys()
            <= required | {"target", "parts", "verdict", "prior", "action",
                           "independent", "reconciliation", "rubric"}, "Check review fields")
    require(all(isinstance(v, str) and v.strip() for k, v in review.items()
                if k not in ("parts", "rubric")),
            "Expected review text")
    require(review.get("target", "task") in ("actual", "entailment", "task"), "Invalid target")
    require(quoted(review["basis"], review["question"], review["answer"]),
            "Use a literal basis from the current question or answer")
    rubric = review.get("rubric")
    scopes = rubric if isinstance(rubric, dict) else None
    if scopes is not None:
        require(scopes and all(isinstance(scope, str) and scope.strip() and
                               (scope == "submission" or scope in review["question"])
                               for scope in scopes.values()),
                "Use submission or quote the original scope from the question")
    verdict = combine(review["parts"], scopes) if "parts" in review else review.get("verdict")
    if "rubric" in review:
        require(isinstance(rubric, (list, dict)) and rubric and all(isinstance(k, str) for k in rubric)
                and sorted(rubric) == sorted(p["criterion"] for p in review.get("parts", [])),
                "Check the agreed rubric for missing, changed or additional criteria")
    require(verdict in VERDICTS and review.get("verdict", verdict) == verdict,
            "Check the verdict against the criteria")
    result = {"consistent": True, "verdict": verdict, "truth_verified": False}
    if "independent" in review or "reconciliation" in review:
        require(review.get("independent") in VERDICTS, "Missing independent check")
        require(not (review.get("target") == "actual" and review["independent"] == "unknown"
                     and verdict != "unknown"),
                "Unobserved fact. Withhold judgment or review new evidence separately")
        require(review["independent"] == verdict or "reconciliation" in review,
                "The first check and final verdict disagree. Reconcile from original evidence")
    if "prior" in review or "action" in review:
        require(review.get("prior") in VERDICTS, "Expected the original verdict")
        action = "keep" if review["prior"] == verdict else "correct"
        require(review.get("action", action) == action, "Review action conflicts with the two verdicts")
        result["action"] = action
    return result


def main():
    try:
        result = check(json.load(sys.stdin))
        print(json.dumps(result))
    except (ValueError, RecursionError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
