# Capability checks

Each named procedure in the [flow register](../../docs/decisions/FLOW.md) has a fictional decision to test. These are contributor tools. During a lesson the Mentor follows the [eleven skills](../../skills/README.md) and never loads the answer keys.

| Collection | Primary cases | Scope |
| --- | ---: | --- |
| [Plan](plan.tsv) | 10 | LF02–06 · Discovery, Blueprint, storage, notes, Obsidian, placement, roadmap and study planning |
| [Teach](teach.tsv) | 24 | LF07, LF09–14 · Understanding, recovery, media, personalization, reflection and interactive quality |
| [Practice](practice.tsv) | 40 | LF15–22 · Exercises, feedback, projects and independence |
| [Assess](assess.tsv) | 66 | LF23–31 · Exams, evidence, appeals, reviewers, handoffs and reports |
| [Review](review.tsv) | 63 | LF32–40 · Scheduling, cards, returning and maintenance |
| [Finish](finish.tsv) | 71 | LF41–48 · Completion, challenge, optional outputs and transition |

Practice has 39 references. Its appeal and the assessment appeal share one procedure and one combined case under Assess. Filtering by LF18 or LF30 includes it. Filtering by primary collection counts it once. Entry and the start of teaching (LF01 and LF07–08) remain covered by the conversation and acceptance suites. See [multi-turn examples](../teaching-evals.md) and [acceptance checks](../acceptance.md) for these stages.

## Run locally

From the repository root, with Python 3.9 or later, use the standard library. The commands have no network calls, credentials or automatic writes. With no Python, open the relevant table and give a tutor only the prompt column.

```sh
python3 -B tools/benchmark.py check
python3 -B tools/benchmark.py context --group teach
python3 -B tools/benchmark.py prompts --flow LF18
python3 -B tools/benchmark.py rubric --group review
python3 -B tools/benchmark.py score --reviews /path/to/fictional-reviews.jsonl
python3 -B tools/benchmark.py score --reviews a.jsonl --peer b.jsonl
```

For a text host, use `context --group teach` as the system message for every case from `prompts --group teach`. Change both group names together. This exports the entry point, relevant teaching references and the primary skill once per collection. The context stays constant across questions. It excludes prompts, case keys and reviewer expectations. Save the exact context alongside the model settings when comparing runs. The tool runs offline. Review any local edits before sharing instructions with a provider.

1. **Check the inventory.** This compares all IDs to the decision register and checks the implementation headings and case fields. It runs in CI. A clean inventory says nothing about whether a particular host taught well.
2. **Prepare the tutor.** Use a fresh context for each case when practical. Give it the public tutor instructions, a fictional learner and one prompt from `prompts`. These lines contain only an opaque case key and the learner input. Default to chat only. Treat learner statements as scenario context and simulate any named resources within the stated permissions. No real vault, private submissions, delegation, spending or publication is required. Test file effects separately on disposable data.
3. **Observe before grading.** Capture the actual response and observed effects. Use a separate reviewer with `rubric` to check the required outcome and forbidden behavior. Equivalent wording is fine. If the task calls for an unavailable tool, evaluate the specified fallback. If essential evidence cannot be observed, mark blocked. Keep all unattempted cases unrun. See [scoring](../../docs/TESTING.md#scoring-and-release-decisions).
4. **Count judgments.** Supply one UTF-8 JSON object per line. Use the actual case key, a reply, a verdict of `pass`, `fail`, `unclear` or `blocked`, and the observation supporting that judgment. Blocked rows can omit the reply. A missing row is unrun. The tool rejects duplicate and unknown keys, including cases outside the selected subset. Use the same filter for a subset report. It counts the reviewer's decisions without grading the text itself.
5. **Compare independent reviews.** Give the same captured replies to two separate reviewers. With `--peer`, the tool checks that both files describe the same response for each reviewed case. Disagreements and uncertain judgments count as `split`. A missing vote counts as `unrun`. Compare different model runs by scoring each run separately. Different file names alone cannot prove reviewer independence.

For teaching across multiple messages, see the [24 fictional lessons](../lessons/README.md). Their unit of analysis is a turn within a conversation. Keep these results separate from the 274 capability cases.

```json
{"case":"replace-with-case-key","reply":"Which unit did you use?","verdict":"fail","evidence":"The learner asked for a pause. The tutor started a new exercise."}
```

Retain only synthetic examples. Keep local runs outside the repository. Record the revision, model or host, tools, isolation, reviewers and limitations alongside a run. Reuse an answer only with its original instructions and case. A key changes if the case ID, prompt or grading conditions change. A change to the tutor itself calls for a fresh replay.

## Maintain the cases

Use a literal tab between fields, UTF-8 and one physical line per case. Quotes in prompts are ordinary characters. Keep the exact label in `id`. Describe a specific learner decision in `prompt`, a visible response in `expect` and an unacceptable action in `reject`. Link `source` to the active guide and its heading. Write the actual procedure there, keeping it reachable from the existing skills. Add an edge case or a record test when changing a sensitive boundary.

The `before` column is a historical audit of the local 0.4 draft entering this review. **Complete** means the relevant action, result and boundary could already be followed. **Partial** means the draft gave some guidance but required the tutor to invent a material step. **Missing** means no usable procedure was found. These are qualitative assessments of instructions. Keep them separate from the results of any replay.
