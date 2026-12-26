"""Public CLI and hand-edited Markdown compatibility on fictional courses."""
import json
from datetime import date, timedelta
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / "tools"
START = dict(op="start", id="a", task="Explain rounding", criterion="justify", aids="paper")
CLOSE = dict(op="close", goal="Estimate", teaching="Counted digits. Try a new unit.",
             next="Compare", reflection="Example and recall")
OBS = dict(op="observe", skill="rounding", outcome="applied", evidence="Justified place value")


class State(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "Courses" / "math"
        (self.root / "sessions").mkdir(parents=True)
        self.file = self.root / "NEXT.md"
        self.file.write_text("# Course checkpoint\n- After: 0\n- State: ready\n- Next: Begin\n"
                             "## Protocol\n- Format: 0.4\n## Review queue\nMy note\n"
                             "## Teaching notes\nKeep this\n## Custom\nسلام\n", encoding="utf-8")
        (self.root / "PROFILE.md").write_text("# Test\n- Course status: active\n")

    def cli(self, *args, data=None, fail=False):
        result = subprocess.run([sys.executable, "-B", str(TOOLS / "state.py"), str(self.root), *args],
                                input=json.dumps(data), capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, int(fail), result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if fail else json.loads(result.stdout)

    def send(self, *events, fail=False):
        return self.cli("--apply", data=dict(revision=self.cli()["revision"], events=events), fail=fail)

    def test_preview_pause_and_help_survive_a_fresh_process(self):
        old = self.file.read_bytes()
        body = dict(revision=self.cli()["revision"], events=[START, dict(op="aid", hint=5, source="tool")])
        self.assertEqual(self.cli("--preview", data=body)["hint"], 5)
        self.assertEqual(self.file.read_bytes(), old)
        self.cli("--apply", data=body)
        self.send(dict(op="aid", hint=2, source="teacher"), dict(op="move", text="revised"))
        resumed = self.cli()
        self.assertEqual((resumed["after"], resumed["open"], resumed["hint"]), (0, 1, 5))
        for text in ("- Hint: 5", "tool", "teacher", "Keep this", "My note", "سلام"):
            self.assertIn(text, self.file.read_text(encoding="utf-8"))

    def test_close_replays_history_and_recovers_after_interrupted_checkpoint(self):
        self.send(START, dict(op="aid", hint=5, source="tool"))
        old = self.file.read_bytes()
        body = dict(revision=self.cli()["revision"], events=[OBS, CLOSE])
        result = self.cli("--apply", data=body)
        self.assertEqual((result["after"], result["open"], result["mode"]), (1, None, "ready"))
        session = self.root / "sessions/0001.md"
        text = session.read_text()
        self.assertIn("- Level: 2\n- Hint: 5", text)
        self.assertIn("../Overview.md", text)
        saved = self.file.read_bytes()
        self.assertEqual(self.cli("--apply", data=body)["result"], "unchanged")
        self.file.write_bytes(old)
        self.cli("--apply", data=body)
        self.assertEqual(self.file.read_bytes(), saved)
        self.assertEqual(session.read_text(), text)
        self.assertIn("due 2", self.file.read_text())
        self.assertNotIn("Unfinished task", self.file.read_text())
        self.assertIn("سلام", self.file.read_text())
        self.assertIn("Stale", self.cli("--apply", data=dict(body, events=[START]), fail=True))
        self.assertIn("No open", self.send(CLOSE, fail=True))

    def test_conversion_and_post_verdict_help_are_different(self):
        exam = dict(START, mode="assessment")
        cue = dict(op="aid", hint=2, source="concept")
        self.assertEqual(self.send(exam)["assessment"], "in progress")
        self.send(cue, fail=True)
        self.send(dict(op="convert"), cue, OBS, CLOSE)
        self.assertEqual(self.cli()["check"], "due")
        self.assertEqual(self.cli()["assessment"], "due now")
        judge = dict(op="judge", result="Solo pass", critique="Try smaller values")
        self.send(exam, OBS, judge)
        self.assertEqual(self.cli()["assessment"], "evaluated, pending close")
        self.send(cue, fail=True)
        self.assertEqual(self.cli()["hint"], 0)
        self.send(dict(START, id="b", task="Round a price"), cue)
        self.assertIn("- Verdict: Solo pass", self.file.read_text())
        self.assertIn("- AfterExam: yes", self.file.read_text())
        self.assertEqual(self.cli()["check"], "due")
        status = self.cli()
        self.assertEqual((status["assessment"], status["mode"], status["after"], status["open"]),
                         ("evaluated, pending close", "practice", 1, 2))
        self.send(OBS, CLOSE)
        self.assertEqual(self.cli()["check"], "none")
        self.assertFalse(self.cli()["evaluated"])
        text = (self.root / "sessions/0002.md").read_text()
        self.assertIn("- Assessment: solo", text)
        self.assertIn("## After assessment", text)
        self.assertIn("due 3", self.file.read_text())

    def test_return_guidance_uses_attempt_state_not_the_calendar(self):
        exam = dict(START, mode="assessment")
        status = self.send(exam)
        self.assertEqual(status["action"], "protect_test")
        self.assertEqual(self.send(OBS)["action"], "await_verdict")
        self.assertEqual(self.send(dict(op="judge", result="Pass", critique="Verified"))["action"],
                         "preserve_verdict")
        self.assertEqual(self.send(dict(START, id="b", task="New task"))["action"],
                         "resume_practice")
        self.assertEqual(self.send(dict(op="aid", hint=3, source="clue"))["action"],
                         "resume_assisted")
        self.assertEqual(self.send(OBS)["action"], "preserve_observation")
        self.assertEqual(self.send(CLOSE)["action"], "continue")
        self.send(exam, dict(op="convert"), OBS, CLOSE)
        self.assertEqual(self.cli()["action"], "offer_check")
        self.assertEqual(self.send(START)["action"], "resume_practice")

    def test_unknown_assessment_cannot_be_judged_or_misreported_as_ready(self):
        exam = dict(START, mode="assessment")
        self.assertEqual(self.send(exam)["action"], "protect_test")
        status = self.send(dict(OBS, outcome="unknown", evidence="No observable answer"))
        self.assertEqual(status["action"], "repair_assessment")
        self.send(dict(op="judge", result="Pass", critique="No evidence"), fail=True)

    def test_repeated_prompt_cannot_be_credited_as_transfer(self):
        self.send(START, OBS, CLOSE)
        repeated = dict(START, id="b")
        attempt = dict(OBS, outcome="transfer", transfer="changed units",
                       evidence="Solved the same prompt again")
        self.send(repeated, attempt, fail=True)
        self.assertEqual(self.cli()["after"], 1)

    def test_scheduling_and_holds_are_independent(self):
        self.send(dict(op="consider", check="due"), fail=True)
        for i in range(4):
            self.send(START, OBS, CLOSE)
        self.assertTrue(self.cli()["consider"])
        self.assertEqual(self.cli()["check"], "none")
        result = self.send(dict(op="consider", check="none"), dict(op="hold", skill="*", until="return"))
        self.assertEqual(result["considered"], 4)
        self.assertFalse(result["consider"])
        self.send(START, OBS, CLOSE)
        self.assertIn("- return: *", self.file.read_text())
        self.send(dict(op="release", skill="*"))
        self.assertNotIn("- return: *", self.file.read_text())
        self.assertIn("due 13", self.file.read_text())

    def test_bad_evidence_never_becomes_a_checkpoint(self):
        old = self.file.read_bytes()
        for events in (
            [START, dict(OBS, error="Not rounded")],
            [START, dict(OBS, resolved="No earlier error")],
            [START, dict(op="aid", hint=2, source="cue"),
             dict(OBS, outcome="transfer", transfer="fresh")],
            [START, OBS, dict(START, id="b")],
            [dict(START, mode="assessment"), OBS,
             dict(op="judge", result="pending", critique="Try again"), CLOSE],
            [START, OBS, dict(CLOSE, next="New\n## Protocol")],
        ):
            self.send(*events, fail=True)
            self.assertEqual(self.file.read_bytes(), old)

    def test_error_survives_another_attempt_and_a_pause(self):
        self.send(START, dict(OBS, outcome="recognized", error="Wrong unit", retest="New units"))
        self.send(dict(START, id="b", task="Round a price"), dict(op="aid", hint=2, source="cue"))
        self.send(OBS, CLOSE)
        self.assertIn("Wrong unit", self.file.read_text())
        self.send(START, dict(OBS, resolved="Fresh scale"), CLOSE)
        self.assertNotIn("Wrong unit", self.file.read_text())

    def test_manual_pause_is_readable_without_overwriting_it(self):
        self.send(START, dict(op="aid", hint=3, source="book"))
        self.file.write_text(self.file.read_text().split("## Pending evidence")[0] +
                             "## Pending evidence\nReadable manual notes\n")
        old = self.file.read_bytes()
        status = self.cli()
        self.assertEqual((status["hint"], status["mode"], status["result"]), (3, "practice", "manual"))
        self.assertEqual(status["action"], "reconcile")
        self.send(OBS, CLOSE, fail=True)
        self.assertEqual(self.file.read_bytes(), old)

    def test_manual_changes_and_closed_courses(self):
        profile = self.root / "PROFILE.md"
        profile.write_text("Personal course\n- Course status: completed\n")
        self.assertEqual(self.cli()["status"], "completed")
        self.send(START, fail=True)
        profile.write_text("Personal course\n- Course status: maintenance\n")
        self.send(START, OBS, CLOSE)
        self.file.write_text(self.file.read_text() + "Handwritten addition\n")
        old = self.file.read_bytes()
        self.send(START, OBS, CLOSE, fail=True)
        self.assertEqual(self.file.read_bytes(), old)

    def test_explicit_intent_protects_session_boundary(self):
        def request(intent, *events, fail=False):
            body = dict(revision=self.cli()["revision"], intent=intent, events=events)
            return self.cli("--apply", data=body, fail=fail)
        request("close", START, OBS, fail=True)
        request("pause", START, OBS, CLOSE, fail=True)
        request("pause", START, OBS)
        request("update", CLOSE, fail=True)
        self.assertEqual(request("close", CLOSE)["after"], 1)

    def test_one_off_check_leaves_a_completed_profile_alone(self):
        profile = self.root / "PROFILE.md"
        profile.write_text("# Test\n- Course status: completed\n")
        self.send(dict(START, mode="assessment"))
        self.send(OBS, dict(op="judge", result="pass", critique="Needs variety"), CLOSE)
        self.assertEqual(self.cli()["status"], "completed")
        self.assertFalse(self.cli()["consider"])

    def test_deferred_assessment_is_not_a_cadence_decision(self):
        self.assertEqual(self.send(dict(op="defer"))["check"], "due")
        self.send(START, OBS, CLOSE)
        self.assertEqual(self.cli()["check"], "due")
        self.assertEqual(self.send(dict(op="cancel"))["check"], "none")
        self.assertEqual(self.cli()["considered"], 0)

    def test_receipt_is_not_proof_after_manual_edits(self):
        req = dict(revision=self.cli()["revision"], events=[START, OBS, CLOSE])
        self.cli("--apply", data=req)
        self.file.write_text(self.file.read_text().replace("Compare", "New decision"))
        self.assertIn("Stale", self.cli("--apply", data=req, fail=True))
        self.assertIn("New decision", self.file.read_text())

    def test_interrupted_close_never_overwrites_a_conflicting_record(self):
        req = dict(revision=self.cli()["revision"], events=[START, OBS, CLOSE])
        old = self.file.read_bytes()
        self.cli("--apply", data=req)
        self.file.write_bytes(old)
        path = self.root / "sessions/0001.md"
        changed = path.read_text().replace("Estimate", "A different goal")
        path.write_text(changed)
        self.cli("--apply", data=req, fail=True)
        self.assertEqual(self.file.read_bytes(), old)
        self.assertEqual(path.read_text(), changed)

    def test_nine_sessions_with_handoffs_and_an_optional_final(self):
        exam = dict(START, mode="assessment")
        cue = dict(op="aid", hint=2, source="teacher")
        decide = dict(op="consider", check="none")
        verdict = dict(op="judge", result="pass", critique="Check a new unit")
        sequence = [
            [START, OBS, CLOSE], [START, dict(cue, hint=5, source="tool")],
            [cue], [OBS, CLOSE], [START, OBS, CLOSE], [START, OBS, CLOSE, decide],
            [dict(op="hold", skill="*", until="return"), START, OBS, CLOSE],
            [exam], [dict(op="convert"), cue], [OBS, CLOSE], [exam, OBS, verdict],
            [dict(START, id="b", task="Round a price"), cue, OBS], [CLOSE],
            [START, OBS, CLOSE, decide], [exam, OBS, verdict, CLOSE],
        ]
        for turn, events in enumerate(sequence, 1):
            after = [1, 1, 1, 2, 3, 4, 5, 5, 5, 6, 6, 6, 7, 8, 9][turn - 1]
            mode = {2: "practice", 3: "practice", 8: "assessment", 9: "practice",
                    11: "evaluated", 12: "practice"}.get(turn, "ready")
            body = dict(revision=self.cli()["revision"], events=events,
                        intent="close" if mode == "ready" else "pause")
            self.cli("--apply", data=body)
            status = self.cli()
            expected = dict(after=after, mode=mode, open=None if mode == "ready" else after + 1,
                            hint={2: 5, 3: 5, 9: 2, 12: 2}.get(turn, 0),
                            considered=after // 4 * 4, held=turn >= 7, evaluated=turn in (11, 12),
                            check="due" if 9 <= turn <= 12 else "none")
            self.assertEqual({key: status[key] for key in expected}, expected, turn)
        self.assertEqual(len(list((self.root / "sessions").glob("*.md"))), 9)
        for flag in ("--doctor", "--history"):
            subprocess.run([sys.executable, "-B", str(TOOLS / "academy.py"), flag, str(self.root)],
                           capture_output=True, check=True, timeout=10)
        self.assertEqual({p.name for p in self.root.iterdir()}, {"PROFILE.md", "NEXT.md", "sessions"})

    def test_past_help_requires_its_own_event_even_below_the_maximum(self):
        self.send(START, dict(op="aid", hint=5, source="tool"))
        move = dict(op="move", text="Paused without a new clue")
        req = dict(revision=self.cli()["revision"], intent="pause", reported_hints=[2], events=[move])
        old = self.file.read_bytes()
        self.assertIn("reported", self.cli("--apply", data=req, fail=True))
        self.assertEqual(self.file.read_bytes(), old)
        req["events"].insert(0, dict(op="aid", hint=2, source="earlier teacher"))
        self.assertEqual(self.cli("--apply", data=req)["hint"], 5)
        self.send(OBS, CLOSE)
        saved = (self.root / "sessions/0001.md").read_text()
        self.assertIn("earlier teacher", saved)
        self.assertIn("tool", saved)

    def test_exact_item_repeat_is_not_fresh_independence(self):
        item = dict(START, item="round-18")
        self.send(item, dict(op="aid", hint=2, source="teacher"), OBS, CLOSE)
        self.send(dict(item, id="final", mode="assessment"))
        self.assertIn("recognition", self.send(OBS, fail=True))
        self.send(dict(OBS, outcome="recognized"), dict(op="judge", result="Recognition only",
                  critique="Use a new item for independent credit"), CLOSE)
        self.assertIn("- Level: 1", (self.root / "sessions/0002.md").read_text())
        self.send(dict(START, item="round-29"), OBS, CLOSE)
        self.assertIn("- Level: 3", (self.root / "sessions/0003.md").read_text())

    def test_scientific_check_rejects_unsound_credit_without_saving_review_scratch(self):
        review = dict(question=START["task"], answer="30", basis="30",
                      prior="no", reply="Private check only", action="correct",
                      parts=[dict(criterion="estimate", status="yes", test="closer to 30")])
        old = self.file.read_bytes()
        for bad in (dict(review, basis="43"), dict(review, action="keep"),
                    dict(review, prior="yes", parts=[dict(criterion="estimate",
                         status="unknown", test="missing original")])):
            self.send(START, dict(OBS, review=bad), CLOSE, fail=True)
            self.assertEqual(self.file.read_bytes(), old)
        self.send(START, dict(OBS, review=review))
        self.assertNotIn("Private check", self.file.read_text())
        self.send(CLOSE)
        text = (self.root / "sessions/0001.md").read_text()
        self.assertIn("- Finding: yes", text)
        self.assertNotIn("Private check", text)

    def test_effectiveness_counts_fresh_work_separately_from_practice(self):
        def probe(item, kind, verdict, outcome, *aids, **extra):
            start = dict(START, item=item, task="Round " + item)
            obs = dict(OBS, probe=kind, rubric="round-tens", access="closed",
                       finding=verdict, outcome=outcome, reasoning="verified", **extra)
            self.send(start, *aids, obs, CLOSE)
        probe("33", "baseline", "no", "recognized")
        probe("41", "near", "yes", "applied")
        probe("55", "near", "yes", "applied", dict(op="aid", hint=2, source="cue"))
        probe("price", "transfer", "yes", "transfer", transfer="Round a price in cents after conversion")
        original = self.file.read_bytes()
        result = self.cli("--effectiveness")
        self.assertEqual(self.file.read_bytes(), original)
        self.assertEqual(result["after"], 4)
        self.assertEqual(len(result["groups"]), 1)
        group = result["groups"][0]
        self.assertEqual(group["baseline"], {"passed": 0, "attempted": 1})
        self.assertEqual(group["near"], {"passed": 1, "attempted": 1})
        self.assertEqual(group["transfer"], {"passed": 1, "attempted": 1})
        self.assertEqual(group["assisted"], 1)
        self.assertEqual(group["followup"]["attempted"], 0)

    def test_probe_needs_a_fresh_task_and_keeps_conditions_separate(self):
        item = dict(START, item="base")
        evidence = dict(OBS, probe="baseline", rubric="r1", access="closed", finding="yes", reasoning="verified")
        self.send(item, evidence, CLOSE)
        self.send(dict(item, item="renamed"), dict(evidence, probe="near"), CLOSE, fail=True)
        self.send(dict(item, item="a2", task="New units"),
                  dict(evidence, probe="transfer"), CLOSE, fail=True)
        self.send(dict(item, item="a2", task="New units"),
                  dict(evidence, probe="near", access="tools"), CLOSE)
        self.send(dict(item, item="a3", task="New dimensions"),
                  dict(evidence, probe="near", finding="partial", outcome="recognized"), CLOSE)
        groups = self.cli("--effectiveness")["groups"]
        self.assertEqual(len(groups), 2)
        self.assertEqual(groups[0]["near"], {"passed": 0, "attempted": 1})
        self.assertEqual(groups[1]["near"], {"passed": 1, "attempted": 1})
        self.send(dict(op="defer"))
        self.assertEqual(self.cli("--effectiveness"), dict(after=3, withheld=True, groups=[]))

    def dated(self, item, age, stage="followup", **changes):
        start = dict(START, item=item, task="Round " + item)
        obs = dict(OBS, probe=stage, rubric="r1", access="closed",
                   finding="yes", reasoning="verified")
        if age is not None:
            obs["on"] = (date.today() - timedelta(days=age)).isoformat()
        obs.update(changes)
        return start, obs

    def test_delays_are_measured_from_the_previous_independent_success(self):
        self.send(*self.dated("37", 42, "near"), CLOSE)
        self.send(*self.dated("56", 28, gap="clear"), CLOSE)
        self.send(*self.dated("88", 0, gap="reviewed", finding="partial",
                              outcome="recognized"), CLOSE)
        group = self.cli("--effectiveness")["groups"][0]
        self.assertEqual(group["followup"], {"passed": 1, "attempted": 2})
        self.assertEqual(group["delays"], [
            dict(session=2, days=14, gap="clear", finding="yes"),
            dict(session=3, days=28, gap="reviewed", finding="partial")])

    def test_delay_requires_fresh_comparable_evidence_and_no_intervening_work(self):
        self.send(*self.dated("22", 60, "baseline"), CLOSE)
        self.send(*self.dated("23", 50), CLOSE)
        self.send(*self.dated("24", 50), CLOSE)
        self.send(*self.dated("25", 46, access="notes"), CLOSE)
        self.send(*self.dated("26", 42), CLOSE)
        start, obs = self.dated("27", 40)
        self.send(start, dict(op="aid", hint=2, source="cue"), obs, CLOSE)
        self.send(*self.dated("28", 38), CLOSE)
        self.send(*self.dated("29", 35, rubric="other"), CLOSE)
        self.send(*self.dated("30", 34), CLOSE)
        self.send(*self.dated("31", None), CLOSE)
        self.send(*self.dated("32", 19), CLOSE)
        self.send(dict(START, task="Other practice"), OBS, CLOSE)
        self.send(*self.dated("33", 14), CLOSE)
        self.send(*self.dated("34", 0, finding="no", outcome="recognized"), CLOSE)
        result = self.cli("--effectiveness")["groups"]
        self.assertEqual([x for g in result for x in g["delays"]],
                         [dict(session=14, days=14, gap="unknown", finding="no")])

    def test_delay_cannot_be_fabricated_by_a_backdated_anchor(self):
        self.send(*self.dated("21", 14, "near"), CLOSE)
        self.send(*self.dated("22", 41), CLOSE)
        self.send(*self.dated("23", 0), CLOSE)
        group = self.cli("--effectiveness")["groups"][0]
        self.assertEqual(group["delays"], [])
        self.assertEqual(group["out_of_order"], 1)

    def test_delay_breaks_on_intervening_markdown_only_skill_record(self):
        self.send(*self.dated("33", 28, "near"), CLOSE)
        self.send(START, OBS, CLOSE)
        note = self.root / "sessions/0002.md"
        note.write_text(note.read_text().partition("### start")[0] + "Worked on rounding.\n[Course](../Overview.md)\n")
        self.send(*self.dated("44", 0, gap="clear"), CLOSE)
        self.assertEqual(self.cli("--effectiveness")["groups"][0]["delays"], [])

    def test_delay_fields_are_optional_but_validated(self):
        for start, obs in (self.dated("11", -1), self.dated("12", None, on="2025-02-29"),
                           self.dated("13", 0, "near", gap="clear"),
                           self.dated("14", None, gap="clear"), self.dated("15", 0, gap="maybe")):
            self.send(start, obs, CLOSE, fail=True)
        self.assertEqual(self.cli()["after"], 0)

    def test_correct_pair_with_a_disputed_reason_is_not_transfer(self):
        item = dict(START, item="transfer-a")
        probe = dict(OBS, outcome="transfer", probe="transfer", rubric="r1",
                     access="closed", finding="yes", transfer="Changed input order")
        self.send(item, probe, CLOSE, fail=True)
        self.send(item, dict(probe, reasoning="unverified"), CLOSE, fail=True)
        self.send(item, dict(probe, reasoning="contradicted"), CLOSE, fail=True)
        self.send(item, dict(probe, reasoning="verified"), CLOSE)
        self.assertEqual(self.cli("--effectiveness")["groups"][0]["transfer"]["passed"], 1)
