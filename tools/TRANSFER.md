# Independent application and transfer

Use the [teaching procedure](../teaching/TRANSFER.md) directly in Markdown. No enrollment, Python or model call is required. This optional report works on a single authorized 0.4 course with the [local state engine](STATE.md).

## One-course report

Run `python3 -B tools/state.py "$course" --effectiveness` on a confirmed course. The report reads only completed records and withholds details during a protected assessment. It never writes, runs learner code or sends information. Empty groups mean there are no tagged measurements. Do not infer a failed course from missing data or silently backfill old notes.

For a measurement give the start event a stable item ID. Put the following fields on the observe event in addition to its normal skill, evidence and outcome. This example assumes a new task and an answer with reasoning before any help.

```json
{
  "op": "observe",
  "skill": "rate-change",
  "rubric": "base-and-direction-v1",
  "access": "closed",
  "probe": "transfer",
  "finding": "yes",
  "reasoning": "verified",
  "outcome": "transfer",
  "evidence": "Reconstructed 100 from 80 after a 20 percent drop and verified by multiplying back.",
  "transfer": "The original was missing. Divided by the remaining fraction instead of subtracting again."
}
```

- **rubric** is a stable comparison ID covering the agreed scope and difficulty. Keep different criteria and difficulty bands separate. The nested scientific review's rubric, if supplied, is its original list of criteria.
- **access** is closed for no resources, tools for an allowed tool condition or notes for reference materials. Actual help from any source still needs aid events. A closed condition alone does not establish independence.
- **probe** is baseline, near, transfer or followup. For a transfer pass, name the changed constraint and the adaptation. A followup is a separate observation. Never infer retention without actual elapsed time and comparable conditions.
- **finding** is yes, no, partial or unknown. A nested [scientific review](QUALITY.md) can supply it instead. **reasoning** is verified, contradicted or unverified. Correct output with flawed reasoning cannot earn an independent pass. Record the supported partial evidence or leave missing evidence unknown.
- The report shows passed and attempted counts per skill, rubric and access condition. A verified fresh success counts once. Partial and failed observations count in attempts. Repeated items, aided work and unknowns are counted separately, in that priority order. Finish the observation before distinct practice and preserve all attempts. A lone unobserved trial cannot close an empty session.
- Reusing an item ID or the same prompt counts as a repeat. The comparison ignores case, extra whitespace and equivalent Unicode spellings. Keep the same ID for a paraphrase of a seen exercise. Where case or spacing matters, use a clearly distinct task. Check actual novelty and correctness by hand.
- Free-form Markdown remains valid. The report reads explicit start, aid and observe blocks under Reflection. A judge block separates assessment from later practice. Record each skill once per attempt and retain the strongest help for that attempt. If the latest meaningful result or help disagrees with the corresponding skill block, reconcile the original evidence before using the report. An unavailable attempt cannot replace the last observed result.

## Dated follow-ups

Only when the learner wants this comparison, add an optional `"on": "2026-05-03"` to the earlier probe observation. Use the actual local calendar day of the attempt, even after a pause. A later observation could look like this.

```json
{
  "op": "observe",
  "skill": "rate-change",
  "rubric": "base-and-direction-v1",
  "access": "closed",
  "probe": "followup",
  "on": "2026-05-24",
  "gap": "unknown",
  "finding": "yes",
  "reasoning": "verified",
  "outcome": "applied",
  "evidence": "Recovered an original distance and verified the forward change unaided."
}
```

- Use `gap` only with a dated followup. Use `clear` when the learner reports no relevant rehearsal, `reviewed` for intervening study, or `unknown` when unsure or omitted. Never infer clear from an empty log. Any help on the attempt itself belongs in aid events.
- Raw followup counts include same-day and undated observations. Each entry in `delays` records a later session, positive calendar-day difference, gap label and finding. The example gives 21 calendar days with unknown practice. A missing pair leaves retention unmeasured. Use one consistent local calendar. Impossible dates and dates after the computer's current day are rejected. A date earlier than a preceding dated attempt for the same skill cannot start or finish that skill comparison. Check `out_of_order` for such independent closed attempts.
- Only a fresh, verified independent success on a dated closed near, transfer or followup can start an interval. A later fresh closed followup under the same rubric can show success, partial performance or failure. Tools, notes, repeats and missing evidence never qualify. A successful comparison with `gap: clear` supports recall over the measured interval under the reported conditions. Describe `reviewed` as performance with review. For `unknown`, leave uninterrupted recall open.
- Any intervening observation of the same skill breaks the chain, including assisted work, a different rubric or a handwritten skill block. Use the stable [skill ID](../SPEC.md#records) when the display name changes. Practice after a verdict preserves the earlier comparison and interrupts the next interval. Unrelated skills keep their own history. Read other practice notes manually. Dates and learner reports cannot be verified automatically.
- A successful check is itself practice. Checks at days 0, 14 and 28 can demonstrate two 14-day intervals. Reserve a different skill until day 28 to observe a four-week gap without a midpoint check. Never withhold wanted support to preserve an experiment. The [teaching guidance](../teaching/TRANSFER.md#after-a-real-gap) applies equally in plain Markdown.

## Offline experiment

The [fictional bank](../tests/transfer.json) contains 16 short courses. Each has two baseline items, three practice items, four new checks and two harder extensions. Two courses use invented conventions to test acquisition of new information. Keep these separate from prior knowledge in general subjects. Share the convention with the tutor only. Hide reserved questions and keys from both parties until testing. Use only synthetic examples and keep any model use opt-in and budgeted.

1. Export test questions with `python3 -B tools/benchmark.py transfer`. Keep this export private from the instructor. No task key is included.
2. Collect baseline answers. Run the same practice questions with and without teaching. Use separate tutor and learner messages. The teacher gets only the course rule, previous practice and the current submission. A source text or lesson loaded into an agent is a resource, never proof of human memory.
3. Branch each new test separately from the same frozen class history. No answers, feedback, tools or hints during testing. Require two short outputs and a short justification. For a harder check use the extension band separately. Avoid revealing previous test answers even when retrying an experiment.
4. Save submitted responses outside the checkout, one JSON object per line. Each needs case, pair (two values), why (a short explanation) and hint (integer 0–6). Run `python3 -B tools/benchmark.py transfer --reviews results.jsonl`. IDs may occur only once per file. Use a separate file per condition.
5. The matcher compares both outputs, normalizing digits, signed decimal notation, letter case and whole-hour clock formats for three geography cases. It reports assisted and missing cases separately. It checks that an explanation exists but does not judge it. Inspect the reasoning before granting credit. A simulator can use earlier context. This experiment measures performance in that context, not persistent learning, real-world skill or causal gains for human students.

### No-history control

Freeze the exact questions, model settings and generic response format before the first run. For each item send a new request with just that generic instruction and the current question. Do not send course rules, task IDs, tutor prompts, transcripts, handoffs, learner state, tools or answers. Permit two question marks when an essential local rule is unavailable. Save timestamps, model identity and outputs outside the checkout. Repeat a same-day run to expose variability. For delayed runs wait for real elapsed time and report missed windows honestly. Keep changed wording in a separate experiment.

Use `python3 -B tools/benchmark.py transfer --reviews results.jsonl --cold` to separate general items from invented conventions and explicit double-question-mark abstentions from wrong answers. The flag groups supplied responses. It cannot verify isolation. Review explanations and ambiguous prompts separately. Compare the same items across runs. A stable answer in isolated calls may reflect prior knowledge. A missing private rule tests context dependence. Neither establishes memory in the absence of a continuing learner.

For disputed language forms consult the [Japanese counter table](https://www.nihongo-ews.mext.go.jp/contents_files/download/?cfid=414&content_id=871#page=30), [French Academy note on rendre compte](https://www.academie-francaise.fr/elle-sest-rendue-compte-quelle-setait-rendu-coupable) and [OQLF on essentially pronominal verbs](https://vitrinelinguistique.oqlf.gouv.qc.ca/22940/la-grammaire/le-verbe/accord-du-participe-passe/avec-lauxiliaire-etre/accord-du-participe-passe-des-verbes-essentiellement-pronominaux). Accept valid alternatives in a human review.

## Reading the intervals

Each group reports `unrehearsed_days`, the individual successful comparisons in `delays` with a reported clear gap. Two entries of 14 days remain two observations. Do not sum them, infer future retention or treat an empty list as failure. The tool relies on supplied evidence. It cannot verify unreported practice or tell whether paraphrased questions exercise a new decision.
