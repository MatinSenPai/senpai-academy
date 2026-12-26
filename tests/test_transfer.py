"""Public offline course experiments on synthetic tasks only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TransferBenchmark(unittest.TestCase):
    def command(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "tools/benchmark.py"),
                               "transfer", *args], capture_output=True, text=True, timeout=10)

    def test_cold_comparison_separates_missing_conventions_and_clock_format(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "answers.jsonl"
            samples = [("geo-9", ["۲۳:۰۰", "+0"]), ("geo-7", ["10:30", 1]),
                       ("mira-6", ["؟", "?"]), ("parcel-6", [1, -999]),
                       ("geo-6", ["32:00", 60])]
            path.write_text("\n".join(json.dumps(dict(case=k, pair=p, why="Reason", hint=0))
                                      for k, p in samples))
            self.assertEqual(json.loads(self.command("--reviews", str(path)).stdout)["matched"], 1)
            result = self.command("--reviews", str(path), "--cold")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), dict(
                general=dict(total=84, matched=1, mismatched=2, assisted=0, abstained=0, unrun=81),
                invented=dict(total=12, matched=0, mismatched=1, assisted=0, abstained=1, unrun=10)))

    def test_blind_task_export_and_scoring(self):
        raw = self.command()
        self.assertEqual(raw.returncode, 0, raw.stderr)
        items = [json.loads(line) for line in raw.stdout.splitlines()]
        self.assertEqual(len(items), 16 * 6)
        self.assertTrue(all(set(row) == {"case", "question"} for row in items))
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "answers.jsonl"
            def answer(case, pair, hint=0):
                return json.dumps(dict(case=case, pair=pair, why="A separate check", hint=hint))
            rows = [answer("geo-7", ["10:00", "۱"]), answer("sql-8", [8, 6], 2),
                    answer("percent-9", [90, 100])]
            path.write_text("\n".join(rows))
            scored = self.command("--reviews", str(path))
            self.assertEqual(scored.returncode, 0, scored.stderr)
            self.assertEqual(json.loads(scored.stdout),
                             dict(total=96, matched=1, mismatched=1, assisted=1, unrun=93))
            path.write_text("\n".join(rows + rows))
            self.assertEqual(self.command("--reviews", str(path)).returncode, 1)


class DelayedEvidence(unittest.TestCase):
    """Run the public report on synthetic, partly handwritten session histories."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "maps"
        (self.root / "sessions").mkdir(parents=True)
        (self.root / "PROFILE.md").write_text("# Maps\n", encoding="utf-8")

    def report(self, *sessions, fail=False):
        (self.root / "NEXT.md").write_text(
            f"# Course checkpoint\n- After: {len(sessions)}\n- State: ready\n- Next: Check\n"
            "## Protocol\n- Format: 0.4\n", encoding="utf-8")
        for i, body in enumerate(sessions, 1):
            (self.root / "sessions" / f"{i:04d}.md").write_text(
                f"# Session {i}\n- Goal: Scale\n- Teaching: Compare\n- Next: Check\n{body}",
                encoding="utf-8")
        result = self.cli("--effectiveness", fail=fail)
        return result if fail else result["groups"]

    def cli(self, *args, data=None, fail=False):
        run = subprocess.run([sys.executable, "-B", str(ROOT / "tools/state.py"),
                              str(self.root), *args], input=json.dumps(data), text=True,
                             capture_output=True, timeout=10)
        self.assertEqual(run.returncode, int(fail), run.stdout + run.stderr)
        self.assertNotIn("Traceback", run.stderr)
        return run.stderr if fail else json.loads(run.stdout)

    def probe(self, item, day, *, task=None, skill="scale", stage="followup", gap="clear"):
        label = f"- Gap: {gap}\n" if stage == "followup" else ""
        return (f"- Assessment: practice\n## Skill: {skill}\n- Level: 3\n- Hint: 0\n"
                "- Evidence: Justified the unit\n## Reflection\nWorked example\n"
                f"### start\n- Id: {item}\n- Item: {item}\n- Task: {task or 'Map ' + item}\n"
                "- Criterion: Convert\n- Aids: None\n"
                f"### observe\n- Skill: {skill}\n- Outcome: applied\n- Evidence: Justified the unit\n"
                f"- Probe: {stage}\n- On: 2020-05-{day:02d}\n{label}"
                "- Rubric: r1\n- Access: closed\n- Reasoning: verified\n- Finding: yes\n")

    def test_intervening_markdown_uses_stable_id_and_ignores_display_label(self):
        first = self.probe("a", 1, stage="near")
        last = self.probe("b", 29)
        middle = ("- Assessment: practice\n## Skill: مقیاس\n- Id: SCALE\n"
                  "- Level: 2\n- Hint: 4\n- Evidence: Outline\n## Reflection\nPractice\n")
        self.assertEqual(self.report(first, middle, last)[0]["delays"], [])
        other = middle.replace("مقیاس", "scale").replace("SCALE", "units")
        self.assertEqual(self.report(first, other, last)[0]["delays"],
                         [dict(session=3, days=28, gap="clear", finding="yes")])

    def test_later_manual_practice_breaks_only_the_next_interval(self):
        middle = self.probe("b", 15).replace(
            "- Assessment: practice",
            "- Assessment: solo\n- Challenge: Map b\n- Result: Pass\n- Critique: Explained")
        middle = middle.replace("## Reflection", "## After assessment\n## Skill: scale\n"
                                "- Level: 2\n- Hint: 5\n- Evidence: Fragment\n## Reflection")
        middle += "### judge\n- Result: Pass\n- Critique: Explained\n"
        group, = self.report(self.probe("a", 1, stage="near"), middle, self.probe("c", 29))
        self.assertEqual(group["delays"], [dict(session=2, days=14, gap="clear", finding="yes")])
        self.assertEqual(group["followup"]["passed"], 2)

    def test_strongest_help_stays_with_its_attempt_and_missing_work_cannot_replace_it(self):
        middle = self.probe("b", 15, gap="unknown").replace(
            "Level: 3\n- Hint: 0", "Level: 2\n- Hint: 5")
        coached = self.probe("c", 15, stage="near")
        coached = coached[coached.index("### start"):].replace(
            "### observe", "### aid\n- Hint: 5\n- Source: tool\n"
            "### aid\n- Hint: 2\n- Source: teacher\n### observe")
        missing = ("### start\n- Id: d\n- Task: Map d\n- Criterion: Convert\n- Aids: None\n"
                   "### observe\n- Skill: scale\n- Outcome: unknown\n- Evidence: No response\n")
        group, = self.report(self.probe("a", 1, stage="near"),
                             middle + coached + missing, self.probe("e", 29))
        self.assertEqual(group["delays"], [dict(session=2, days=14, gap="unknown", finding="yes")])
        self.assertEqual(group["assisted"], 1)
        self.assertEqual(group["near"]["attempted"], 1)
        self.assertEqual(group["followup"]["passed"], 2)

    def test_reformatted_replay_with_new_id_neither_ends_nor_starts_a_gap(self):
        first = self.probe("a", 1, task="Café map", stage="near")
        replay = self.probe("b", 15, task="CAFE\u0301   map")
        group, = self.report(first, replay, self.probe("c", 29))
        self.assertEqual(group["delays"], [])
        self.assertEqual(group["repeated"], 1)
        self.assertEqual(group["followup"]["attempted"], 1)

    def test_handwritten_challenge_is_seen_by_preview_and_report(self):
        challenge = ("- Assessment: solo\n- Challenge: Map A\n- Result: Pass\n- Critique: Sound\n"
                     "## Skill: scale\n- Level: 3\n- Hint: 0\n- Evidence: Justified the unit\n"
                     "## Reflection\nExplained with a sketch\n")
        self.assertEqual(self.report(challenge), [])
        start = dict(op="start", id="new", item="new", task="Map a", criterion="Scale", aids="none")
        observed = dict(op="observe", skill="scale", outcome="applied", evidence="Compared units",
                        probe="followup", rubric="r1", access="closed", finding="yes",
                        reasoning="verified")
        data = dict(revision=self.cli()["revision"], events=[start, observed])
        self.assertIn("repeated", self.cli("--preview", data=data, fail=True).lower())
        group, = self.report(challenge, self.probe("a", 29))
        self.assertEqual(group["repeated"], 1)
        self.assertEqual(group["followup"]["passed"], 0)

    def test_missing_aid_or_duplicate_observation_requires_reconciliation(self):
        first = self.probe("a", 1, stage="near")
        last = self.probe("b", 29)
        for bad in (last.replace("Level: 3\n- Hint: 0", "Level: 2\n- Hint: 5"),
                    last + last[last.index("### observe"):]):
            self.report(first, bad, fail=True)

    def test_backdating_a_skill_cannot_establish_a_month_of_retention(self):
        groups = self.report(self.probe("a", 25, skill="units", stage="near"),
                             self.probe("b", 1, skill="units", stage="near"),
                             self.probe("c", 29, skill="units"))
        self.assertEqual(groups[0]["delays"], [])
        self.assertEqual(groups[0]["out_of_order"], 1)

    def test_date_order_is_independent_per_skill(self):
        groups = self.report(self.probe("a", 25, skill="scale", stage="near"),
                             self.probe("b", 1, skill="units", stage="near"),
                             self.probe("c", 29, skill="scale"),
                             self.probe("d", 15, skill="units"))
        self.assertEqual(groups[0]["delays"],
                         [dict(session=3, days=4, gap="clear", finding="yes")])
        self.assertEqual(groups[1]["delays"],
                         [dict(session=4, days=14, gap="clear", finding="yes")])

    def test_only_observed_unrehearsed_intervals_support_a_qualified_claim(self):
        before = self.probe("a", 1, stage="near")
        middle = self.probe("b", 15)
        end = self.probe("c", 29)
        failed = end.replace("Finding: yes", "Finding: no").replace(
            "Level: 3", "Level: 1").replace("Outcome: applied", "Outcome: recognized")
        self.assertEqual(self.report(before, failed)[0]["unrehearsed_days"], [])
        self.assertEqual(self.report(before, middle, end)[0]["unrehearsed_days"], [14, 14])
        for condition in ("unknown", "reviewed"):
            altered = self.probe("b", 15, gap=condition)
            self.assertEqual(self.report(before, altered, end)[0]["unrehearsed_days"], [14])
