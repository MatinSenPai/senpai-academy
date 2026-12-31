"""Public behavior of the offline capability inventory and replay exporter."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "benchmark.py"


class CapabilityChecks(unittest.TestCase):
    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                                capture_output=True, text=True, encoding="utf-8", timeout=15)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stdout if success else result.stderr

    def rows(self, *args):
        return [json.loads(line) for line in self.cli(*args).splitlines()]

    def test_opening_conversations_are_replayable_without_reviewer_notes(self):
        source = json.loads((ROOT / "tests/openings.json").read_text(encoding="utf-8"))
        rows = self.rows("openings")
        self.assertEqual([r["turns"] for r in rows], [r["turns"] for r in source])
        self.assertEqual(len({r["case"] for r in rows}), len(source))
        self.assertTrue(all(set(r) == {"case", "turns"} for r in rows))
        scripts = {r["id"]: r["turns"] for r in source}
        self.assertTrue({"private", "correct", "access", "capabilities", "protected", "resume",
                         "practice", "switch", "edit", "bored", "effort"} <= scripts.keys())
        for name in ("go", "blank", "values", "no-interest", "decline", "storage"):
            self.assertGreater(len(scripts[name]), 1, name)
        context = self.cli("context", "--group", "plan")
        self.assertEqual(context.count("### skills/plan/route.md\n"), 1)
        for item in source:
            for text in (item["expect"], item["reject"], *item["turns"]):
                self.assertNotIn(text, context)

    def test_opening_scores_do_not_count_blocked_or_missing_replies_as_passes(self):
        first, second, *rest = self.rows("openings")
        reviews = [dict(case=first["case"], verdict="fail", reply="Lesson one.",
                        evidence="Started teaching before agreement."),
                   dict(case=second["case"], verdict="blocked", evidence="Provider unavailable.")]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "decisions.jsonl"
            path.write_text("\n".join(map(json.dumps, reviews)), encoding="utf-8")
            counts = json.loads(self.cli("openings", "--reviews", str(path)))
            self.assertEqual(counts, dict(total=len(rest) + 2, passed=0, failed=1,
                                          blocked=1, unrun=len(rest)))
            self.assertIn("stale", self.cli("continuity", "--reviews", str(path), success=False))

    def test_first_lessons_keep_order_and_hide_rubrics(self):
        suite = json.loads((ROOT / "tests/first_lessons.json").read_text(encoding="utf-8"))
        rows = self.rows("first-lessons")
        self.assertEqual([r["turns"] for r in rows], [r["turns"] for r in suite])
        self.assertTrue(all(set(r) == {"case", "turns"} for r in rows))
        scripts = {r["id"]: r["turns"] for r in suite}
        self.assertGreaterEqual(len(scripts), 18)
        self.assertEqual(len(scripts["rust"]), 4)
        self.assertTrue({"check", "drill", "feedback", "skip", "switch", "game"} <= scripts.keys())

    def test_continuity_exports_only_ordered_turns_and_separates_reviews(self):
        source = json.loads((ROOT / "tests/continuity.json").read_text(encoding="utf-8"))
        rows = self.rows("continuity")
        self.assertEqual([row["turns"] for row in rows], [r["turns"] for r in source])
        self.assertTrue(all(set(row) == {"case", "turns"} for row in rows))
        scripts = {r["id"]: len(r["turns"]) for r in source}
        self.assertEqual(scripts["college"], 3)
        self.assertEqual(scripts["resume"], 2)
        self.assertEqual(scripts["waiting"], 2)
        self.assertTrue({"pending", "start", "appeal"} <= scripts.keys())
        self.assertTrue({"pause", "inside", "outside", "hidden", "return",
                         "go", "change", "impending"} <= scripts.keys())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "decisions.jsonl"
            row = dict(case=rows[0]["case"], verdict="blocked", evidence="no reply")
            path.write_text(json.dumps(row), encoding="utf-8")
            result = json.loads(self.cli("continuity", "--reviews", str(path)))
            self.assertEqual((result["blocked"], result["unrun"]), (1, len(rows) - 1))
            self.assertIn("stale", self.cli("first-lessons", "--reviews", str(path), success=False))

    def test_journey_regressions_stay_separate_from_tutor_instructions(self):
        source = json.loads((ROOT / "tests/journeys.json").read_text(encoding="utf-8"))
        rows = self.rows("journeys")
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(set(r) == {"case", "turns"} for r in rows))
        self.assertEqual([r["turns"] for r in source], [r["turns"] for r in rows])
        self.assertFalse({r["case"] for r in rows} &
                         {r["case"] for r in self.rows("continuity")})
        context = self.cli("context", "--group", "teach")
        for case in source:
            for value in (case["expect"], case["reject"], *case["turns"]):
                self.assertNotIn(value, context)

    def test_fresh_returns_hide_grading_criteria(self):
        rows = self.rows("return")
        self.assertEqual(len({r["case"] for r in rows}), 20)
        self.assertTrue(all(set(r) == {"case", "turns"} and len(r["turns"]) == 1 for r in rows))

    def test_matched_panel_has_isolated_six_turn_conversations(self):
        source = json.loads((ROOT / "tests/panel.json").read_text(encoding="utf-8"))
        rows = self.rows("panel")
        self.assertEqual(len({r["case"] for r in rows}), 20)
        self.assertEqual([r["turns"] for r in source], [r["turns"] for r in rows])
        self.assertTrue(all(set(r) == {"case", "turns"} and len(r["turns"]) == 6 for r in rows))
        self.assertIn("outside", self.cli("panel", "--group", "teach", success=False))

    def test_first_lesson_reviews_keep_missing_runs_separate(self):
        cases = self.rows("first-lessons")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "decisions.jsonl"
            row = dict(case=cases[0]["case"], verdict="blocked", evidence="no reply")
            path.write_text(json.dumps(row), encoding="utf-8")
            result = json.loads(self.cli("first-lessons", "--reviews", str(path)))
            self.assertEqual((result["passed"], result["blocked"], result["unrun"]),
                             (0, 1, len(cases) - 1))
            path.write_text(json.dumps(dict(row, case="stale")), encoding="utf-8")
            self.assertIn("stale", self.cli("first-lessons", "--reviews", str(path), success=False))

    def test_inventory_matches_original_decisions_exactly(self):
        original = (ROOT / "docs/decisions/FLOW.md").read_text(encoding="utf-8")
        ids = re.findall(r"`([a-z0-9-]+)`",
                         "\n".join(line for line in original.splitlines() if line.startswith("- LF")))
        self.assertEqual((len(ids), len(set(ids))), (275, 274))
        self.assertEqual(len(list((ROOT / "skills").rglob("SKILL.md"))), 11)
        catalog = self.rows("rubric")
        self.assertCountEqual([row["id"] for row in catalog], set(ids))
        self.assertIn("274", self.cli("check"))
        for flow in ("LF18", "LF30"):
            appeals = [r for r in self.rows("rubric", "--flow", flow) if r["id"] == "evaluation-appeal"]
            self.assertEqual([r["flows"] for r in appeals], [["LF18", "LF30"]])

    def test_prompts_are_blind_and_join_the_reviewer_key(self):
        prompts = self.rows("prompts")
        self.assertEqual(len(prompts), 274)
        for row in prompts:
            self.assertEqual(set(row), {"case", "prompt"})
        key = {row["case"]: row["prompt"] for row in self.rows("rubric")}
        self.assertEqual(len(set(key.values())), 274)
        self.assertEqual({row["case"]: row["prompt"] for row in prompts}, key)
        self.assertEqual(len(self.rows("prompts", "--group", "plan")), 10)
        self.assertEqual(len(self.rows("prompts", "--group", "teach")), 24)
        self.assertIn("No cases", self.cli("prompts", "--flow", "LF99", success=False))

    def test_model_context_is_stable_across_questions_and_excludes_keys(self):
        catalog = self.rows("rubric")
        for group in ("plan", "teach", "practice", "assess", "review", "finish"):
            text = self.cli("context", "--group", group)
            self.assertIn("### AGENTS.md", text)
            self.assertEqual(text.count("### teaching/MENTOR.md\n"), 1)
            self.assertEqual(text.count("### adapters/REPLY.md\n"), 1)
            self.assertIn(f"### skills/{group}/SKILL.md", text)
            sources = {case["source"].split("#")[0] for case in catalog
                       if case["group"] == group}
            for source in sources:
                self.assertEqual(text.count(f"### {source}\n"), 1)
            for case in catalog:
                for field in ("case", "prompt", "expect", "reject"):
                    self.assertNotIn(case[field], text)
        self.assertIn("--group", self.cli("context", success=False))
        self.assertIn("--flow", self.cli("context", "--group", "teach",
                                        "--flow", "LF09", success=False))

    def test_lessons_export_one_blind_turn_at_a_time(self):
        messages = self.rows("lessons")
        self.assertEqual(len(messages), 120)
        self.assertEqual(len({(r["lesson"], r["turn"]) for r in messages}), 120)
        self.assertEqual(len({r["lesson"] for r in messages}), 24)
        self.assertEqual(sum(r["reset"] for r in messages), 12)
        for i, row in enumerate(messages):
            self.assertEqual(set(row), {"lesson", "turn", "reset", "prompt"})
            self.assertEqual(row["turn"], i % 5 + 1)
            self.assertTrue(row["prompt"].strip())
            if row["reset"]:
                self.assertEqual(row["turn"], 4)
                self.assertEqual(messages[i - 1]["lesson"], row["lesson"])
        self.assertIn("lessons", self.cli("lessons", "--flow", "LF09", success=False))

    def test_peer_scoring_checks_same_response_and_keeps_disagreements_visible(self):
        examples = self.rows("prompts", "--group", "teach")
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.jsonl", Path(temp) / "b.jsonl"
            args = ("score", "--group", "teach", "--reviews", str(a), "--peer")
            def write(path, outcomes, text="private marker"):
                path.write_text("".join(json.dumps(dict(case=r["case"], reply=text,
                    evidence="Observed behavior", verdict=v)) + "\n"
                    for r, v in zip(examples, outcomes)), encoding="utf-8")
            write(a, ["pass", "fail", "pass", "blocked", "unclear", "pass"])
            write(b, ["pass", "fail", "fail", "blocked", "pass"])
            self.assertEqual(json.loads(self.cli(*args, str(b))),
                             dict(total=24, passed=1, failed=1, blocked=1, split=2, unrun=19))
            self.assertIn("different", self.cli(*args, str(a), success=False))
            write(b, ["pass"], "different private marker")
            error = self.cli(*args, str(b), success=False)
            self.assertIn("response", error)
            self.assertNotIn("private marker", error)

    def test_scoring_keeps_unseen_cases_out_of_the_pass_count(self):
        rows = self.rows("prompts", "--group", "teach")
        decisions = [
            {"case": row["case"], "reply": "Private test marker", "verdict": verdict,
             "evidence": "A fictional grading note"}
            for row, verdict in zip(rows, ("pass", "fail", "blocked"))
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "decisions.jsonl"
            def score(entries, success=True):
                path.write_text("".join(json.dumps(item) + "\n" for item in entries),
                                encoding="utf-8")
                return self.cli("score", "--group", "teach", "--reviews", str(path),
                                success=success)
            result = json.loads(score(decisions))
            self.assertEqual(result, dict(total=24, passed=1, failed=1, blocked=1, unrun=21))
            self.assertIn("duplicate", score(decisions + decisions, False))
            for bad in (dict(verdict="unknown"), dict(case="stale"), dict(evidence=""),
                        dict(reply="")):
                message = score([dict(decisions[0], **bad)], False)
                self.assertNotIn("Private test marker", message)
                self.assertIn("line 1", message)

    def test_incomplete_or_unreachable_case_cannot_pass_audit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            tool = root / "tools/benchmark.py"
            register = root / "docs/decisions/FLOW.md"
            cases = root / "tests/cases"
            skill = root / "skills/teach/SKILL.md"
            for folder in (tool.parent, register.parent, cases, skill.parent):
                folder.mkdir(parents=True, exist_ok=True)
            tool.write_bytes(SCRIPT.read_bytes())
            register.write_text("## Teach\n- LF14 · `reflect`\n", encoding="utf-8")
            skill.write_text("# Teach\n## Reflect\nProbe the new example.\n", encoding="utf-8")
            header = "id\tbefore\tsource\tprompt\texpect\treject\n"
            valid = "reflect\tpartial\tskills/teach/SKILL.md#reflect\tTry?\tAsk\tTell\n"
            for group in ("plan", "review", "assess", "practice", "finish"):
                (cases / f"{group}.tsv").write_text(header, encoding="utf-8")
            for text, code in ((valid, 0), ("", 1), (valid * 2, 1),
                               (valid.replace("#reflect", "#unknown"), 1),
                               (valid.replace("skills/teach", "../private"), 1),
                               (valid.replace("Tell", "Ask"), 1)):
                with self.subTest(case=text):
                    (cases / "teach.tsv").write_text(header + text, encoding="utf-8")
                    run = subprocess.run([sys.executable, "-B", str(tool), "check"],
                                         text=True, capture_output=True, timeout=10)
                    self.assertNotIn("Traceback", run.stderr)
                    self.assertEqual(run.returncode, code, run.stderr)

    def test_instruction_sections_reachable_from_tutor_entry(self):
        # A heading in an orphaned file does not help a tutor choosing from the index.
        roots = {"skills", "teaching"}
        public_files = {"AGENTS.md", "SPEC.md", "OBSIDIAN.md"}
        visited, pending = set(), {Path("AGENTS.md")}
        while pending:
            path = pending.pop()
            if path in visited:
                continue
            visited.add(path)
            text = (ROOT / path).read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^ )#]+\.md)(?:#[^)]+)?\)", text):
                if ":" in link or Path(link).is_absolute():
                    continue
                target = (ROOT / path.parent / link).resolve().relative_to(ROOT)
                if target.parts[0] in roots or target.as_posix() in public_files:
                    pending.add(target)
        sources = {Path(row["source"].split("#")[0]) for row in self.rows("rubric")}
        self.assertFalse(sources - visited, sources - visited)
