---
name: session-handoff
description: Preserve all attempts in an open session and resume or close it exactly once.
---

# Session handoff

**Trigger.** A pause, change of agent, return, agreed close or interrupted save.

**Inputs.** Selected course, consent, last verified completion, open session, assessment stage, review queue, open errors and active teaching experiments.

## Steps

For an authorized 0.4 course with Python, use the [state engine](../../tools/STATE.md) and its turn checklist. Read pending evidence before relying on a handoff. Pass only the requested boundary label from routing. Grade against the original wording. Check newly reported aids against the preview, including weaker help from a previous teacher. If unavailable, follow the same steps in Markdown.

**Stop on a count conflict.** Compare the supplied numbers before doing arithmetic to fill a blank. “Two sessions closed, second session paused” is inconsistent. Do not silently change either number or ask for the exercise answer. Keep the attempt and highest aid, mark the count uncertain and ask which session actually closed last. Only then derive the next number. Check your reply against the recorded count before sending.

1. Verify the course and completed count. Reconcile any conflicting history under [SPEC](../../SPEC.md#records) before writing. Only the Mentor writes, within consent. Never forward a private record automatically.
2. **Pause.** Carry every attempt in the open session, including finished work. For each retain the task, criterion, authorized evidence, permitted and used aids, highest hint, outcome and evaluation stage. Preserve the exact pending prompt, last move, next action, unchanged queue, unresolved errors and teaching notes in the [checkpoint](../../templates/NEXT.md). For a 0.4 pause immediately after evaluation and through subsequent practice, keep the same single `- Verdict:` line under Pending evidence as [specified for 0.4](../../SPEC.md#records). Verify the checkpoint and refresh [vault indexes](../../OBSIDIAN.md#indexes) where applicable. Keep the completed count fixed. For an [interactive explanation](../interactive-explanation/SKILL.md), note whether the offer is unanswered, declined or delivered. Carry the last visible step and any actual clue in Aids and Move. Resume an unanswered offer as a question. Never treat a file as permission to build or replay.
3. **Resume.** Restore the pending decision before new work. Follow the learner’s latest choice of format and help mode. A Pair request limited to one line ends there. A completed course keeps its paused practice on file until the learner asks to resume. If submitted and ungraded, resume evaluation. If graded, preserve the verdict and the help received before submission. A later explanation counts as feedback. Track help on new practice separately. Before recording a change to practice, locate the learner’s agreement. An unanswered or declined offer cannot establish a change. If essential evidence is unavailable, state the gap and ask only for what is missing. Never reset help.
4. **Close.** At an agreed stopping point with observed work, verify the next number. Create and reread one [session](../../templates/SESSION.md), then apply the [assessment decision and review rules](../../SPEC.md#scheduling) and refresh and verify the checkpoint, evidence-backed plan and vault indexes where applicable. A repeated close adds nothing.

**Stop.** Report the verified state and next action. For chat-only study or failed persistence, give a copyable handoff within consent. Distinguish saved, unsaved and missing evidence. Withhold clues and prior error details during assessment. Flag any omissions.

## Portable handoff

The portable text is learner-visible. If grades or levels are hidden, describe the strongest help and its source in words. Keep the actual exercise, dates, session numbers and review intervals. Check headings, tables, summaries and copied record snippets for exposed rating or help codes before sending. A private checkpoint schema is separate from the learner's summary.

Check quoted submissions and tool fragments against the source character by character, including decimals and blanks. Preserve earlier revisions separately from the latest attempt. Never silently fix a typo or add a variant. For an ungraded submission, use a neutral title and next action so the handoff does not reveal the method.

For ongoing chat-only study, distinguish a brief progress update from the **copyable state** the next teacher needs. Include both in a single short response when pausing or closing, unless the learner declines a summary.

Copy untouched review items first. Attach each help event to the prompt it affected. A new hint on the open problem cannot change the prior independent skill. Keep the assisted result separate even when both reviews share a date. A subject term such as a transfer of ownership does not imply transfer of learning.

Read the visible copy on its own. Can a new teacher recover the last observation, interval and due session for **each** skill, even one skipped today? Respect grade visibility by describing performance in words if requested. Keep a deferred review on hold through ordinary practice until its agreed release condition. When the learner defers indefinitely, wait for their choice to resume review. If a date was never known, mark the gap. A teacher-only note cannot fill a gap in the portable copy.

Preserve the learner's actual claim in the handoff. Quote the decisive phrase within the agreed scope or mark it unavailable. “All members” and “members who replied” are different claims. Never silently substitute the desired revision. Keep any feedback and proposed correction separate.

For a full handoff, start by naming the course. For a request to repeat only, emit only the exact requested text and keep context silent. Match the requested course, pending task and a concrete detail in the supplied handoff before resuming. A percentage exercise and an appointment message can both be called B2. When a switch is explicit, set aside the old course and use only the selected one. When unclear, confirm the subject. Never fill gaps using a similarly numbered task in another course. Do not restore permissions from a handoff or refer to a file the new host cannot see.

Copy the last confirmed count. For a pause, write the open number separately. Check that the open number equals the completed count plus one. If they conflict, keep the attempt, ask which lesson actually closed and wait before advancing. Announcing a verdict does not close a session. “Pause before closing” leaves the item evaluated and the session open. Preserve the prior review dates until the learner requests closure. Only an agreed close increments the count. The following session stays unopened.

Use this shape in the learner's language. Omit irrelevant rows and expand one row per skill or attempt. Keep the copyable part together. Prefer a short separate block over embedding the whole history in every piece of feedback. When summaries get repetitive, offer a brief close with the full copy on request. Only use that choice after the learner agrees. Explain that changing hosts still requires the complete state, and offer it at a pause or switch.

> **Route** · Approved v1, identify the request and a deadline. Text only, Tutor, no saves. Two hours weekly, placement skipped. Teach and write notes in Persian, sources in English.
>
> **Clock** · Active, 1 closed, 2 open and paused. Cadence 4, last considered 0, no outstanding assessment or holds.
>
> **Closed evidence** · A request, S1 independent with reason, H0, interval 2, due 3. B deadline still untested at close.
>
> **Pending** · B2, “Rewrite ‘send it soon’ for a remote team.” Require an unambiguous deadline. Learner wrote “by Friday.” No tools. Concept cue H2 already given. Time zone unclear. Wait for the revision on the same attempt.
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
- During a due or active check, the learner-visible copy takes priority over completeness. Use neutral IDs, last observation numbers, due dates, the outstanding decision and whether help occurred. Carry the highest aid for the unfinished attempt, any submitted work and the exact prompt without adding clues. Replace earlier scores, solutions, diagnostic labels and error details with “withheld during check.” Never embed hidden answers in markup. Restore the omitted history from authorized records after evaluation. Without that history mark the gap, ask only for what is needed and use a different task to establish new evidence. Never reconstruct old grades from a due date.

## Check before sending

Compare the queue by skill, even when two items share one due session. At pause keep the due numbers and exact missing words blank. Never fill them in on resume. At close a successful assisted application needs its own review in the next session. Retain the strongest help on that attempt even after returning to Tutor. Independent work with reasoning has no transfer credit without an observed changed constraint.

Read the handoff as if it were the only message available. Can the next teacher tell which course, what the learner actually said, which decision comes next and which help belongs to this attempt? Resolve any difference between the reply and the record. Carry only the skills present in this course. Never copy example IDs or scores. Check the last observation for each skill, including later assisted practice. A high hint from an earlier task never attaches to a fresh one. If the learner is waiting for feedback, evaluate before offering another exercise. If the work is finished but closing was never agreed, ask before counting it.

## Regression probes

- **Novice.** Pause after one completed exercise and a second with hint 2. Resume the second with both attempts intact and no new completion.
- **Change of host.** After a one-line Pair fragment at hint 5, resume in Tutor with a two-hour weekly budget, text only and placement skipped. Keep the approved plan, incomplete line, assistance and zero closes. Never regenerate the missing half.
- **Advanced.** A session was written before the checkpoint failed. Reconcile from the verified file, preserve newer unfinished work and avoid a duplicate close.
