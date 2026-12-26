---
name: session-handoff
description: Preserve all attempts in an open session and resume or close it exactly once.
---

# Session handoff

**Trigger.** A pause, change of agent, return, agreed close or interrupted save.

**Inputs.** Selected course, consent, last verified completion, open session, assessment stage, review queue, open errors and active teaching experiments.

## Steps

Use the conversation, the learner's chosen handoff and any authorized records. Plain Markdown is enough. In a fresh chat, ask only for a missing detail that changes the next move. Never infer a reset, a pass or a loss of skill from missing history or weeks away.

**Stop on a count conflict.** Compare the supplied numbers before doing arithmetic to fill a blank. “Two sessions closed, second session paused” is inconsistent. Do not silently change either number or ask for the exercise answer. Keep the attempt and highest aid, mark the count uncertain and ask which session actually closed last. Only then derive the next number. Check your reply against the recorded count before sending.

1. Match the course and a concrete task detail. Confirm the subject if ambiguous. Reconcile conflicts under [SPEC](../../SPEC.md#records) before writing. Only the Mentor writes, within consent. Never forward a private record automatically.
2. **Pause.** Carry every attempt in the open session, including finished work. For each retain the task, criterion, authorized evidence, permitted and used aids, highest hint, outcome and evaluation stage. Preserve the exact pending prompt, last move, next action, unchanged queue, unresolved errors and teaching notes in the [checkpoint](../../templates/NEXT.md). For a 0.4 pause immediately after evaluation and through subsequent practice, keep the same single `- Verdict:` line under Pending evidence as [specified for 0.4](../../SPEC.md#records). Verify the checkpoint and refresh [vault indexes](../../OBSIDIAN.md#indexes) where applicable. Keep the completed count fixed. For an [interactive explanation](../interactive-explanation/SKILL.md), note whether the offer is unanswered, declined or delivered. Carry the last visible step and any actual clue in Aids and Move. Resume an unanswered offer as a question. Never treat a file as permission to build or replay.
3. **Resume.** Restore the pending decision before new work. Respect the latest format and help mode. A one-line Pair request ends there. Resume a graduate's paused practice only on request. An active independent test stays [protected](../assess/SKILL.md#steps) through judgment. An unanswered or declined switch changes nothing. Agreement to practice or an actual clue before judgment converts the attempt and leaves a fresh check due. Preserve any completed verdict. Keep later feedback and new practice separate.
4. **Close.** At an agreed stopping point with observed work, verify the next number. Create and reread one [session](../../templates/SESSION.md), then apply the [assessment decision and review rules](../../SPEC.md#scheduling) and refresh and verify the checkpoint, evidence-backed plan and vault indexes where applicable. A repeated close adds nothing.

**Stop.** Report the verified state and next action. For chat-only study or failed persistence, give a copyable handoff within consent. Distinguish saved, unsaved and missing evidence. Withhold clues and prior error details during assessment. Flag any omissions.

With permission for the 0.4 course and local execution, the [state engine](../../tools/STATE.md) can assist. Read pending evidence, pass only the requested boundary label from routing and compare the preview with the original wording and all reported aids before applying.

## Portable handoff

**The learner chooses what to carry.** Give a short, copyable block in their language at a chat-only pause or close unless declined. They can edit, omit or paste it themselves. A pasted note grants no permissions. For “repeat only” give the exact question alone.

**Handoff precedence.** `repeat only` beats every other format and contains the exact question alone. A minimal handoff beats a full handoff when requested. For an active or awaiting-verdict check, carry only a neutral ID, exact learner prompt and submission, allowed resources, whether help occurred and `help type or wording unknown` when needed. Hide methods, scores, errors, verdict cues, teacher notes, future questions and answer keys. A portable copy never grants access or transfers private permissions.

For a **minimal handoff** requested just to resume one item, keep these lines together. Mark omitted history as unavailable. Never require a full transcript.

> **Course** · Current goal and constraints · last confirmed closed count · open session and mode, if any
>
> **Earlier reviews** · Last evidence, interval, due session and hold for each included skill
>
> **Current item** · Exact question and response, including blanks · criterion · allowed aids and strongest actual help with source · evaluation stage or verdict · next decision

For a due or active check, use neutral IDs. Withhold earlier solutions, methods, scores and error details even in a short copy. Carry the current prompt and submission without adding a clue. Never include a future question or key. When grades are hidden, use ordinary words for performance and help throughout. Keep task values, session counts, dates and intervals.

Check every quote, decimal and blank against the source. Keep earlier revisions separate. Preserve the learner's actual claim. “All members” and “members who replied” are different claims. Keep any feedback and proposed correction out of their words.

Attach each aid to the item it affected. An offer alone gives no help. Name only the known type, e.g. “concept hint, wording unknown.” If exposure itself is uncertain, write “help unknown.” A cue alone establishes no successful outcome. Never fill gaps from another course, a due date or a similarly named task.

For [delayed recall](../../teaching/TRANSFER.md#after-a-real-gap), carry the latest comparable independent success, actual dates, access conditions and any intervening study if known. Later coaching breaks the uninterrupted gap and preserves the earlier result. Keep the latest attempt separately for scheduling.

Check that the open number equals the completed count plus one. “Grade and pause before closing” leaves the item evaluated and the session open. Preserve prior review dates and holds. Only an agreed close increments the count. The following session stays unopened.

For ongoing course continuity, start with the course name and include all active skills and open attempts within scope. Copy untouched reviews first, including skipped items. Keep a deferred review on hold until its agreed release. For indefinite deferral, wait for the learner to resume review.

> **Workplace writing** · Approved v1, identify the request and a deadline. Text only, Tutor, no saves. Two hours weekly, placement skipped. Teach and write notes in Persian, sources in English.
>
> **Clock** · Active, 1 closed, 2 open and paused. Cadence 4, last considered 0, no outstanding assessment or holds.
>
> **Closed evidence** · A request, S1 independent with reason, H0, interval 2, due 3. B deadline still untested at close.
>
> **Practice** · B2, “Rewrite ‘send it soon’ for a remote team.” Require an unambiguous deadline. Learner wrote “by Friday.” No tools. Mentor gave a concept cue H2, wording unknown. Time zone unclear. Wait for the revision on the same attempt.
>
> **Teacher** · The date was clear locally. The audience may have been overlooked. Next time test an unfamiliar location without a prompt.

For a pause after grading, carry the exact decision, what it covers and the independent response separately from any subsequent exercise. Check whether the later exercise still needs work. A completed exercise has no missing answer.

| Transition | Evidence and next decision | Check and clock |
| --- | --- | --- |
| Pause with both tasks finished | Preserve the solo verdict on the independent task, e.g. L3/H0, and later successful practice, e.g. L2/H2. Resume at the decision to close. | Keep an outstanding check due. Both counters stay fixed. |
| Pause with a revision pending | Keep the verdict and the exact unfinished response. Resume just the revision with its highest aid. | Same pause rules. |
| Agreed close after a verdict | Keep the original result. Put later practice in its own skill block under `## After assessment` before Reflection. Use the latest meaningful observation to schedule review. | Clear the fulfilled check once. Advance the completed count once. Update `Considered` only if a routine decision was due and made. |

A missing verdict requires reconciliation first. An independent result and an assisted result can both be true of the same skill.

Distinguish a report of past performance from a request for a new grade. When summarizing a supplied history, preserve a stated successful application and its aid as reported. For example, “the exercise was completed correctly with a concept cue” describes L2/H2. Attribute the history to the supplied account. Do not claim to have inspected unseen work or reopen a finished task just because the original text is absent. For a new evaluation, request the work before grading it. If only a cue is reported, the outcome remains unknown.

- **Route and choices.** For a course include the approved Blueprint version and scope, current chapter, time budget, placement decision and any active constraints. Carry the chosen teaching, source and notebook languages, locked method, current Tutor/Pair/Demo scope and relevant refusals. Include review holds and their release condition. Skip unknown or irrelevant preferences. Transfer no permissions to act.
- Goal, completed count, ready or paused, course status, last evaluated challenge, whether a fresh check is actually outstanding and when to reconsider the need for one. Preserve the cadence and last consideration count.
- For each active skill give its stable name, latest observed session, level, highest hint for that attempt, evidence in a few words, review interval, due session and any open error. Include old items even if not attempted today. Mark unknowns explicitly.
- Include pending attempts if any, the exact unanswered prompt and, within scope, any partial work needed to resume it. Preserve blanks in an unfinished fragment. If the fragment is unavailable or private, flag the gap and ask only for that piece when needed. Include the next decision and one teaching change to check. Preserve the learner's storage limits.
- Replace sensitive details during a check with “withheld during check.” Never embed hidden answers in markup. Restore omitted history from authorized records after evaluation. Otherwise mark the gap and use a different task for any new evidence.

## Check before sending

Compare the queue by skill, even when two items share one due session. At pause keep due numbers unchanged and preserve every blank in the response. At close a successful assisted application needs its own review in the next session. Retain the strongest help on that attempt even after returning to Tutor. Independent work with reasoning has no transfer credit without an observed changed constraint.

Read the handoff on its own. Can the next teacher identify the course, the learner's words, the help on each attempt and the next decision? Resolve any discrepancy. Never copy example IDs or scores. An earlier hint stays with the item it helped. If grading is pending, resume there before offering another exercise. If closing was never agreed, ask before counting it.

## Regression probes

- **Novice.** Pause after one completed exercise and a second with hint 2. Resume the second with both attempts intact and no new completion.
- **Change of host.** After a one-line Pair fragment at hint 5, resume in Tutor with a two-hour weekly budget, text only and placement skipped. Keep the approved plan, incomplete line, assistance and zero closes. Never regenerate the missing half.
- **Advanced.** A session was written before the checkpoint failed. Reconcile from the verified file, preserve newer unfinished work and avoid a duplicate close.
