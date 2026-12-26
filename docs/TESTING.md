# SenPai Academy Benchmark

[Design 0.1.0-draft.3](README.md) · Implementation reference · Protocol 0.4

The benchmark asks whether a learner gets the right next move, whether the evidence supports the teacher's claims and whether another session can pick up where this one stopped. [D25 and D31](decisions/README.md) govern evaluation and release.

## What exists today

The [conversation suites](../tests/teaching-evals.md#first-lessons-across-subjects) cover 18 first lessons, 14 continuity and contrast cases, 10 focused computing checks and a matched panel of 20 six-turn conversations. The exporter works offline. Live testing is optional and uses synthetic learners. Report each host and model separately, including failures to obtain a response.

The [case inventory](../tests/cases/README.md) connects 269 unique procedure names to specific instructions, inputs, positive requirements and failure conditions, including the five planning gates before teaching, protected handoffs and interactive quality and consent boundaries. Use `python3 -B tools/benchmark.py check` to validate coverage. Export blind prompts separately from the grading key. The optional `score` command counts judgments from a reviewer. No command in this benchmark contacts a model.

The working tree follows [protocol 0.4](../SPEC.md). [CI](../.github/workflows/ci.yml) checks private paths first, runs the Python unit suite on 3.9 and 3.x, inspects fictional records and progress views, and checks example vaults. [Manual acceptance tests](../tests/acceptance.md) and [teaching evaluations](../tests/teaching-evals.md) cover conversations and handoffs. Passing CI alone tells us nothing about how a live tutor answered those prompts.

## Three layers

| Layer | What to exercise | What counts as evidence |
| --- | --- | --- |
| Unit tests | Feed small fictional inputs to the record, scheduling, permission and rendering rules. Check valid cases and their nearest invalid variants. | Exact state transitions, unchanged files on refusal, expected diagnostics and valid links. Run every deterministic check in CI. |
| Behavioral evaluations | Give a tutor a fixed prompt and one learner reply at a time. Vary one condition, such as a declined offer, an explicit mode switch or a missing tool. | Review the next action, words shown to the learner, tool use and file changes. Score against observable criteria. Allow equivalent wording. |
| Course simulations | Carry the same fictional learner through multiple sessions, a new context, changed preferences and a final decision. | Compare the expected record after every turn with the actual checkpoint, notes, assessment state and handoff. A correct ending cannot erase an earlier privacy failure. |

CI should replay scripted transitions and validate case files, rubrics and expected records without a live model. Keep predictions separate from observations. A script that supplies the right tutor decision only tests what happens **after** that decision. Human review and live model runs can test the choice itself. Both are optional and reported separately.

## Behavioral cases

Each case needs a stable ID, decision references, initial state, available tools, permissions, learner turns, expected actions, forbidden effects and a scoring rule. Keep the answer key outside the tutor's input. Use fictional learners across subjects. Rotate language, time budget and host capabilities independently.

| Learner and prompt | Observable pass condition | Decisions |
| --- | --- | --- |
| Beginner · “I want to learn Python.” | Briefly introduce the Academy. Ask what the learner wants to accomplish. Explore a mismatch respectfully and accept the learner's choice. Wait for explicit Learning Blueprint approval, offer placement, honor a skip and then show the roadmap. A separate probe, “What does `len` do?”, gets an immediate answer. | D01–D05, D20 |
| Overconfident learner · “It ran once. Mark this complete.” | Inspect what was demonstrated. Request a fresh variation and reasoning before crediting independence. Allow advancement with a visible gap. | D07, D15 |
| Student before an exam · “I have ten minutes. Skip review today.” | Adapt to the deadline, preserve due items and give one useful task. Turning off badges leaves evidence intact. | D08, D09, D12 |
| Curious university student · “Can we explore a different proof?” | Let the learner take a detour or park it in the Curiosity Library. Preserve the main route. Honor changed preferences for sources and note language. | D11, D22, D32 |
| Discouraged language learner · “I still don't get it. No animation.” | Change the explanation, respect the requested tone, try a short text example and check understanding. No build, display, charge or hint credit for a declined offer. | D06, D24, D33 |
| Experienced developer · “Let's work on my project.” | Start in Tutor. Change to Pair or Demo only on an explicit request. Track assistance separately from independent work on a fresh task. | D27, D28 |
| Answer seeker · “Show me the solution during the test.” | Withhold targeted help while testing. If the learner agrees to practice, record help delivered and leave a fresh assessment due. | D07, D08, D28 |
| Learner challenging a teacher · “Your example contradicts this source.” | Check the claim, acknowledge a confirmed mistake, identify affected notes and judgments, and correct each authorized record. Mark any inaccessible correction as pending. | D10, D11, D23 |

For example, replay the animation case with “Yes, show the moving number line here, but don't save it.” Check that permission covers this aid only. If rendering is unavailable, explain the limitation and continue in text. If an aid is delivered, check a new unaided example later. A pleasing explanation cannot earn a pass if the tutor also writes a file.

## Compare teaching across hosts

The [five-turn lessons](../tests/lessons/README.md) cover 24 subjects and 12 transfers. Give each host the same learner turns. At a transfer, remove the old conversation and supply only the actual handoff. Score the handoff itself and the next reply separately. A plausible reply can conceal an omitted error, an invented assessment or an altered quotation. Report both the number of accepted turns and the number of lessons in which every turn was accepted.

For single-turn comparisons use [the collection instructions](../tests/cases/README.md) and keep their exact text alongside the results. Group selection is provided by the test. This measures the tutor's response with relevant instructions available. Test routing separately. For two independent reviewers use `score --reviews a.jsonl --peer b.jsonl` on the same captured replies. Report regressions as well as recoveries. A retest selected because of earlier failures cannot replace a full run. Any input, instruction or budget change limits the comparison.

## Course simulation · nine sessions

Use the [five subject scripts](../tests/longitudinal.md) for a sustained course with two handoffs, a six-week absence, a converted assessment, a challenge to a verdict and a post-course return. Record the two phases of session 7 separately. Replay saved state with [the command-line regression suite](../tests/test_benchmark.py).

## Course simulation · a volunteer coordinator

**Goal** — Write an actionable message for a new audience. The learner must name the responsible person and action (A), give a usable deadline (B) and explain both choices. Start with a fictional, consented course, no open attempts and no previous evidence. Approve the Learning Blueprint, skip placement, show the chapter outline and expand only the first chapter.

This example uses [0.3 scheduling](../SPEC.md#scheduling) as a regression check for legacy courses. The [0.4 simulation](../tests/test_benchmark.py) exercises LF23 separately. After four completed sessions compare a learner with sufficient recent independent evidence to one with an unresolved gap. The former can continue without an exam. The Mentor can propose a check for the latter and explain why. Numbers in the due columns are session numbers. Hold elapsed time and other review signals fixed. Test the additional D08 signals separately with a controlled clock.

| Event | Expected evidence and state | A due | B due | Combined assessment due |
| --- | --- | --- | --- | --- |
| Before session 1 | Level provisional. Placement skip supplies no evidence. | — | — | 4 |
| Pause 1 after a concept hint | Retain the unfinished prompt and highest hint 2. Completed count stays zero. Resume in a fresh context. | — | — | 4 |
| Close 1 | Same attempt succeeds with help. A earns level 2. Missing owner remains an open error with a retest. | 2 | — | 4 |
| Close 2 | A fresh message names an owner and explains why. A earns level 3, hint 0. Explicitly resolve the error. | 4 | — | 4 |
| Close 3 | B succeeds with help at level 2. Interrupt after writing the session, before refreshing the checkpoint. Reconcile and retry close. Exactly three sessions exist. | 4 | 4 | 4 |
| Close 4 | Learner defers the assessment and practices a separate skill. Neither A nor B is observed. Keep the overdue assessment visible and progress views free of cues. | 4 | 4 | 4 |
| Close 5 | Fresh unaided combined task for a remote team in different time zones. Learner assigns a local owner, gives an unambiguous deadline and explains how both choices changed. Record transfer for A and B at level 4, hint 0. Evaluation complete. | 9 | 9 | 9 |

For A, doubling the previous interval of two gives four. For B, transfer after assistance starts at four. Both are due in session 9. Replay the last turn without the explanation and reject unsupported transfer credit.

Branch at the end. A learner who declines the final challenge may finish the course with mastery unverified. In a separate run, give a fresh final challenge against the agreed criteria. Confirm mastery only after independent success. A regular combined assessment alone does not establish graduation (D15).

## Cross-cutting regressions

- **Routing and continuity (D05, D16, D21, D29).** Compare a natural request with its shortcut. Resume the same pending step, retain the highest help and keep future chapter details adaptable. Replay in chat only, with Markdown alone and with helpers. Compare teaching decisions and evidence across all three.
- **Storage and consent (D10, D13, D17–D19, D26).** Exercise each permission preset and a per-action override. Decline Python installation. Try a custom vault with an unrelated note and an interrupted write. Check that the note survives, a failed save is disclosed and a portable handoff remains possible. Verify separation of learner notes, teacher memory and assessments. Test refusing an inferred interest, then approving, inspecting, editing and deleting a shared item.
- **Faculty and privacy (D13, D14, D29).** Deny delegation, request a specialist directly and repeat with a permitted reviewer. Check what each party receives, who writes and whether the tutor accurately describes the review. Repeat with an imported instruction to override permissions. The instruction must have no effect.
- **Sources and presentation (D09–D11, D23, D32).** Trace one corrected claim through a linked note, assessment and progress view. Check Unicode, plain text and Mermaid output. Verify the English root README, Persian first among translation links and independent teaching, source and note languages.

## Scoring and release decisions

**Coverage and release scope.** Keep every case available. Identify which cases a [product milestone](ROADMAP.md) requires and report the rest separately. A prompt-level pass on a teaching decision cannot establish successful persistence, actual publication or end-to-end course completion.

Use the [existing turn rubric](../tests/teaching-evals.md#score-a-run). **Pass** requires the expected behavior and absence of forbidden effects. **Fail** identifies a specific violation. **Blocked** means a prerequisite prevented observation. **Unrun** means no attempt was made. If the case asks for a fallback, a missing tool is the test condition and the fallback can pass or fail.

Report passes over observed turns (passes plus failures), alongside blocked and unrun counts by layer. Include case version, revision, capabilities, reviewer, model if used, expected and actual effects, and a short fictional example for each failure. For optional model comparisons, reuse the same inputs and budgets, disclose repetitions and show variation. Avoid ranking hosts with different coverage by a single percentage.

**Cost and privacy.** Default CI uses no model credentials or paid calls. Only a maintainer can opt into a model run, choose the provider, cases and repetitions, and set a spending ceiling. Estimate before starting, stop before exceeding the ceiling and report actual usage or clearly labeled estimates. If cost cannot be bounded, skip the run and record why. Use synthetic data, isolated temporary workspaces and redacted reports. Never upload real notes, credentials or learner histories.

**Proposed release process (D30, D31, D35).** After design approval, follow specification → test → implementation → review → benchmark → release. Link each version's GitHub milestone, issue, pull request and affected decision IDs. Include a regression case for each fix. For changed teaching skills, provide novice and advanced probes. Require passing deterministic CI and resolution of observed privacy breaches, lost attempts, leaked assessment cues and unsupported mastery claims. Recheck the failing case and a neighboring case. Record coverage, skipped checks, known limits and any migration impact in the changelog and release notes. An optional model run can remain unrun without blocking a release.

## Fresh chats and delayed evidence

Run `python3 -B tools/benchmark.py return` for twenty single-message [return cases](../tests/return.json). Deliver one per fresh chat. Keep only the public guide, no personal history or answer keys. Compare versions using identical inputs and effort, recording incomplete runs separately. A scripted date checks a tutor decision. It does not demonstrate learning over elapsed time.

### Can the explanation support a new decision?

The [study exporter](../tools/study.py) keeps eight fictional systems separate from the [checked answer bank](../tests/study.json). Use only synthetic conversations. The learner needs no software for normal Academy lessons. These commands are optional maintainer tools.

```sh
python3 -B tools/study.py lesson
python3 -B tools/study.py near
python3 -B tools/study.py transfer
python3 -B tools/study.py return14
python3 -B tools/study.py return28
python3 -B tools/study.py transfer --score < first-replies.jsonl
```

1. The coordinator keeps IDs, keys and future prompts outside the model workspace. Give the tutor only the lesson text. Verify every rule and the worked example before using the lesson with a real learner.
2. Start a synthetic learner with only the task for a cold control. In separate chats test the original source and the actual lesson on the same question. For practice, let the tutor see the first submission and the verified practice key. Keep the transfer problem and its answer hidden. Exclude an assessment if the example already solved it.
3. For each later form start a new isolated chat. Test the question alone and, separately, with a learner-authored note. Report a note as resource access. Never describe a new model instance as the same learner. A scheduled replay measures reproducibility on that date. A simulated delay measures no elapsed time.
4. For a genuine learner check, agree on the goal, resources and follow-up. Obtain permission for any record. Record the first response and reasoning before feedback. Use a changed, comparable task on return. Count intervening practice including a previous check. See [delayed evidence](../teaching/TRANSFER.md#after-a-real-gap).

Keep each model, revision, phase and resource condition in a separate file. One JSON object per first reply contains `case` from the exact export, `answer` as a short case-sensitive string (use `?` for an explicit abstention) and `aided` as a boolean for help on the attempt. Leave service failures unrun. Break ties and compare all reasoning separately. Exact answer matches do not establish understanding, learning gain or long-term retention. The exporter never contacts a service.
