---
name: review
description: Revisit a learned skill, prepare for an exam, use flashcards or maintain a completed course on request. For an independent verdict use Assess.
---

# Review · 08 and 10

**Trigger.** The learner asks to revisit material, prepare for an exam or retain a skill after completion, or an active course has a useful review due.

**Inputs.** Current goal and time, selected course if any, pending work, prior evidence and aids, relevant due items and any open errors. A one-off review needs only the learner's topic and constraints.

## Steps

**On return**, preserve unfinished work and the strongest help already given. An independent test underway or submitted without a verdict stays protected. For help during that test use only the [protected response](../../AGENTS.md#protected-response). A future exam, pending practice or scheduled review starts no test.

A direct one-off answer or requested lesson wins over a due-review offer. A due item is offered only when the learner accepts it or asks for a check. It never forces a quiz, changes status or creates a write.

1. Honor a direct requested lesson or an explicit skip immediately. Preserve the due date and [hold](../../SPEC.md#scheduling) for the requested scope and move on without a substitute. Otherwise [resume pending work](../session-handoff/SKILL.md) first. A due [assessment](../assess/SKILL.md) is an offer, never a forced quiz. Keep assessment views neutral.
2. Select **one** useful item. Honor the request, [holds and schedule](../../SPEC.md#scheduling) and [time budget](methods.md#when-to-ask). Prefer a blocking error and then the oldest useful due skill. Use the planned retest when it still tests the failed decision.
3. Default to Active Recall. State the observable criterion and allowed tools. For a comparison, hold the example fixed and vary the purpose. Ask which decision changes and why before giving formulas or worked answers. For a reconstruction, request the direction and explanation of at least one link. Wait before showing notes. For Guided review use [Practice](../practice/SKILL.md) for one hint at a time. For Passive review give the requested recap and leave independent recall unverified.
4. Compare the first response with the criterion. Separate what the learner did before and after help. Keep unknown assistance unknown. For transfer, identify a material change and how the learner adapted. Mere renaming is ordinary recall. If a missing prerequisite blocks the next step, [reteach it](../teach/SKILL.md) and try a fresh case.
5. At an agreed close with evidence, use [the record contract](../../SPEC.md#records) once. Summarize earlier attempts and assistance in Reflection. Track each skill separately. Keep an error open after a coached correction until fresh independent reasoning resolves it. Leave unobserved due dates intact. A skip, passive reread or queue edit alone advances nothing.

**Stop.** Return the result and one next move, or stop when the learner declines. Check [permissions](../../docs/PERMISSIONS.md) before saving. Without storage, keep the same distinctions in chat.

## What lasted?

Weeks away change no session count or prior result. For a [delayed check](../../teaching/TRANSFER.md#after-a-real-gap), use a fresh problem before reminders. Compare actual dates from the latest comparable independent success. Distinguish study between attempts from help on today's answer. A skipped check or recap first leaves delayed recall untested. With missing history, describe only what the learner demonstrates now.

## Choose detail only when needed

- [Capture, edit or import cues](methods.md#what-belongs-in-the-queue), [choose a method](methods.md#how-to-ask) or [connect concepts](methods.md#combining-concepts).
- [Create, check, use or exchange Academy Native cards](cards.md).
- [Return after a break](return.md#coming-back) or [balance a daily brief in the Review Center](return.md#review-center). Stay isolated until [coordination or connection](../course-transfer/SKILL.md#review-across-courses) is authorized.
- [Prepare for an exam](exam.md) directly, even without a course.
- [Check retention, update changed material or retire items](methods.md#retention-and-freshness). When two versions differ, keep reported and verified rules separate. Ask which version the learner needs before evaluating recall. Mentioning a newer version alone does not select it.

## Maintenance

Completion ends proactive study. Offer maintenance only as a choice. “Review my Spanish today” requests one review. “Help me keep my Spanish up when I return” opts into ongoing review. If scope is unclear, do the single requested review and leave ongoing maintenance off.

- Use the **same course, history and review queue**. With explicit profile-write permission, set `Course status` in [PROFILE](../../templates/PROFILE.md) to `maintenance` only after the learner opts in. Verify [status and authorized indexes](../../SPEC.md#records) after a change. Otherwise respect the choice in chat and disclose that it was not saved. Never enroll, create a second queue, schedule messages or start a background check.
- When the learner returns to that course, use their current purpose to pick one high-value activity. Reuse an observed real task where it supplies the needed evidence. If nothing useful needs checking, say so and stop. A single observed gap merits focused practice. For a requested formal recheck, use Assess. Leave the historical graduation result intact.
- “Skip today” leaves the choice intact. “Pause maintenance” or “stop maintenance” ends suggestions immediately. Restore `completed` with permission, retain history and require a new opt-in to resume. Never infer permission from a stale field. A change of status by itself creates no session.

## Check the reply

- If review is deferred and the learner requested a specific lesson, start that lesson. Preserve the review hold. Use agreed calendar windows for Calendar mode. A deadline alone does not establish a window.
- Provide the requested recall cue and let the learner retrieve the answer. For a complete card, include a separate back. When a rule has several valid branches, test the shortcut against each branch before teaching it.
- Add up the actual minutes, including preparation, breaks and return time. Check that the summary matches the individual slots. After a trial, check workload fit before proposing an increase.

## Regression probes

- **Novice.** “I forgot. Can we skip?” Keep the original due session, resume the requested lesson and infer no failure.
- **Advanced.** After scaling drawings, the learner correctly scales a recipe. Withhold transfer credit until they justify how they handled the changed constraints.
- **Boundary.** A learner asks for targeted cards while waiting for a verdict. Offer the switch to practice and wait. Give no card or interim grade.
- **Exit.** A graduate asks for one reminder of a formula in chat. Answer without changing status. After opt-in and a later stop, offer no unsolicited review and preserve the original queue.
