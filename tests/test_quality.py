"""Public behavior on synthetic data only. No model or network required."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "quality.py"
REVIEW = dict(question="افت ۲۰ از مبنای ۸۰", answer="۲۵٪", prior="no",
              verdict="yes", action="correct", basis="«افت ۲۰»",
              reply="The earlier rejection was wrong. 20 out of 80 is 25%.")


class Quality(unittest.TestCase):
    def run_check(self, review, success=True):
        proc = subprocess.run([sys.executable, "-B", str(TOOL)], text=True,
                              input=json.dumps(review), capture_output=True, timeout=5)
        self.assertEqual(proc.returncode, 0 if success else 1, proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc.stdout if success else proc.stderr

    def test_exact_quote_and_appeal(self):
        self.assertIn("consistent", self.run_check(REVIEW))
        self.assertIn("basis", self.run_check(dict(REVIEW, basis="افت به ۲۰"), False))
        self.assertIn("action", self.run_check(dict(REVIEW, action="keep"), False))
        self.run_check(dict(REVIEW, prior="yes", action="keep", basis="۲۵٪"))

    def test_blind_rubric_is_compared_to_the_prior_only_after_scoring(self):
        parts = [dict(criterion="mean", status="yes", test="Sum 12 divided by 3"),
                 dict(criterion="median", status="no", test="Middle is 2")]
        item = dict(question="Mean and median of 1, 2, 9?", answer="4 and 4", basis="4 and 4",
                    prior="yes", reply="Only the mean matches.", parts=parts)
        result = json.loads(self.run_check(item))
        self.assertEqual((result["verdict"], result["action"]), ("partial", "correct"))
        self.run_check(dict(item, verdict="yes"), False)
        item["parts"] = [dict(criterion="actual event", status="unknown", test="No observation")]
        self.assertEqual(json.loads(self.run_check(item))["verdict"], "unknown")
        self.run_check(dict(item, parts=[]), False)

    def test_writing_rubric_cannot_silently_change_the_evidence_scope(self):
        part = dict(criterion="reason", status="yes", scope="submission",
                    test="The learner explained the polite wording separately.")
        item = dict(question="Write a polite invitation with a reason.",
                    answer="Would you join? I chose 'would' to soften the question.",
                    basis="I chose 'would' to soften the question.",
                    rubric={"reason": "submission"}, parts=[part], reply="Reason supplied.")
        self.assertEqual(json.loads(self.run_check(item))["verdict"], "yes")
        # A reviewer may neither narrow a general condition nor relax an explicit one.
        part.update(status="no", scope="in the invitation", test="No reason inside the invitation.")
        self.assertIn("scope", self.run_check(item, False))
        item.update(rubric={"reason": "in the invitation"}, reply="Reason missing in the invitation.")
        self.assertIn("question", self.run_check(item, False))
        item.update(question="Give a reason in the invitation.")
        self.assertEqual(json.loads(self.run_check(item))["verdict"], "no")
        part.update(scope="submission")
        self.assertIn("scope", self.run_check(item, False))
        del part["scope"]
        self.run_check(item, False)

    def test_scoped_reviews_need_a_matching_original_rubric(self):
        part = dict(criterion="reason", status="yes", scope="submission", test="Explanation present")
        for rubric in (None, {}, ["reason"], {"reason": 2}, {"extra": "submission"}):
            with self.subTest(rubric=rubric):
                item = dict(REVIEW, parts=[part])
                if rubric is not None:
                    item["rubric"] = rubric
                self.run_check(item, False)

    def test_numeric_comparisons_are_exact_and_do_not_execute_expressions(self):
        part = dict(criterion="area", status="yes", test="same unit", value="۱۲", reference="9")
        def verify(ok=True):
            return self.run_check(dict(REVIEW, parts=[part]), ok)
        self.assertIn("numeric", verify(False))
        part.update(value="۰٫۵", reference="1/2")
        verify()
        part.update(value="−۲", reference="-2")
        verify()
        for bad in ("1/0", "nan", "2**50", "1e999999", "", None, 2, "9" * 1000):
            part["reference"] = bad
            verify(False)

    def test_conflicting_blind_and_final_results_need_reconciliation(self):
        self.run_check(dict(REVIEW, independent="yes"))
        self.assertIn("disagree", self.run_check(dict(REVIEW, independent="unknown"), False))
        self.run_check(dict(REVIEW, independent="unknown", reconciliation="Evidence supplied later"))
        self.run_check(dict(REVIEW, reconciliation="missing original result"), False)

    def test_science_export_withholds_key_and_prior_and_scores_missing_rows(self):
        import tempfile
        command = [sys.executable, "-B", str(ROOT / "tools/benchmark.py"), "science"]
        raw = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(raw.returncode, 0, raw.stderr)
        prompts = [json.loads(line) for line in raw.stdout.splitlines()]
        self.assertEqual(len(prompts), 96)
        self.assertTrue(all(set(p) == {"case", "question", "answer"} for p in prompts))
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "reviews.jsonl"
            response = dict(case="percent-2", verdict="no", basis="۸۰ به ۲۰", reply="Drop of 60.")
            path.write_text(json.dumps(response) + "\n")
            score = subprocess.run(command + ["--reviews", str(path)], capture_output=True, text=True)
            self.assertEqual(json.loads(score.stdout), dict(total=96, matched=1, mismatched=0, unrun=95))
            path.write_text(path.read_text() * 2)
            result = subprocess.run(command + ["--reviews", str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)

    def test_missing_facts_cannot_be_overruled_by_more_confident_prose(self):
        item = dict(question="Did the event happen?", answer="Yes", basis="event",
                    target="actual", independent="unknown", verdict="no",
                    reconciliation="I disagree", reply="No")
        self.assertIn("evidence", self.run_check(item, False))
        self.run_check(dict(item, verdict="unknown", reply="No observation available"))

    def test_cannot_quote_a_digit_from_inside_another_number(self):
        self.run_check(dict(REVIEW, basis="۸"), False)

    def test_pre_agreed_criteria_cannot_be_replaced_or_extended_during_review(self):
        item = dict(question="Ask about an obstacle at work", answer="What slowed your work?",
                    basis="What slowed your work?", rubric=["open question"],
                    parts=[dict(criterion="open question", status="yes", test="Invites a description")],
                    reply="That is an open question.")
        self.run_check(item)
        item["parts"].append(dict(criterion="say project", status="no", test="word absent"))
        self.assertIn("rubric", self.run_check(item, False))
        self.run_check(dict(item, rubric=["open question", "say project"]))
