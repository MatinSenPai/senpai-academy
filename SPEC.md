# SenPai Academy protocol · 0.4

**Status** · Revision 0.4. The teaching contract is plain Markdown. A host supplies the agent, its model and any permission to use files or collaborators. An implementation can follow this document with a text editor. The optional [inspector](tools/README.md) checks record structure and computes review dates.

## 1. Outcome and constraints

A learner names a goal in their own language. For a course, the first useful result is a task small enough to try now. A direct question, one practice problem or a plan can be a complete interaction on its own. The long-term result is evidence that they can perform, explain and adapt that skill without further hints.

A conforming implementation must work with a single agent. It must allow learning without registration, a background service, extensions, an API key supplied to this project or an install step. The host can have its own fees or requirements. A teacher adapts through explicit notes and changed decisions. There is no model training step.

**Non-goals** include a standalone school application, automated credentials, invisible cross-device sync and surveillance of learner activity. Course milestones are demonstrations, never formal qualifications. No course requires learner data to enter the public repository.

## 2. Boundaries

| Component | Input | Observable result |
| --- | --- | --- |
| [Agent instructions](AGENTS.md) | Request and host capabilities | One Mentor, one next action |
| [Teaching method](teaching/PLAYBOOK.md) | Goal, constraints and attempts | Feedback and a fresh probe |
| [Faculty](teaching/ROLES.md) | Decisions requiring expertise | Bounded recommendations with provenance |
| [Subject starter](teaching/SUBJECTS.md) | Target performance | Three provisional milestones |
| [Skills](skills/README.md) | A recurring teaching need | A reusable intervention with a stopping rule |
| [Course records](templates/PROFILE.md) | Consented observations | A private plan, checkpoint and evidence history |
| [Inspector](tools/README.md) | Saved records | A read-only structural check and review queue |

Keep the public materials identical for all learners. Specialize a course through local records. The Mentor acts as coordinator and sole writer even if the host offers several agents. Never infer that a second model ran from the presence of a role card.

## 3. Onboarding and faculty selection

1. Use [the route guide](teaching/ROUTE.md). Reuse an existing brief. Request only missing information that changes the first task. Learn the target behavior, constraints, tools and preferred language as needed, one question per turn. Respect a learner who wants a quick trial without a profile.
2. For sustained learning follow [Plan](skills/plan/SKILL.md). Explore purpose and alternatives as needed. Allow skipped Discovery. Present the versioned Blueprint and wait for explicit approval before placement and the course roadmap. Support progressive placement, comprehensive placement or skipping placement with uncertainty preserved. For a requested probe select a prerequisite. Probe it with a short, low-stakes choice and ask why. Replace the subject or adjust the difficulty if the prompt measures unfamiliar vocabulary instead of the intended skill.
3. Propose a route from a small useful artifact through a changed constraint to a final independent performance. Keep untested outcomes provisional. Show the full outline and expand the active chapter only. Seek renewed approval for material changes. For a plan-only request, mark untested assumptions explicitly. Tie every milestone to a test. Keep the route revisable.
4. Instantiate only useful roles. For a beginner learning illustration, a perspective Specialist might enter when the learner cannot predict a vanishing point. In a language course the equivalent might be a conversation partner handling an unexpected change of plans. Define an observable return from each role. Spell out when to retire a specialty.
5. Establish allowed aids and storage preferences. Ask before saving, sending content to collaborators beyond the agreed workspace, or changing the learner's own work. If the learner declines notes, teach in the conversation.

## 4. Session lifecycle

| From | Event | Result |
| --- | --- | --- |
| New | Request available | Direct help for a small request or agree on the Blueprint for sustained study |
| Ready | Start or resume | Offer any explicitly due assessment, check need when appropriate, then consider a blocking error, useful review or next milestone |
| Active | Finish by choice | Mark completed without claiming mastery unless the independent final passed |
| Completed | Opt into ongoing review | Set maintenance, reuse the same queue on return |
| Maintenance | Stop follow-up | Return to completed without losing history or counting a session |
| Active | Learner gets stuck | One hint, then a new attempt |
| Active | Pause or handoff | Save unfinished work with its help history. Completed count stays fixed |
| Paused | Return | Restore the pending attempt or evaluation first, preserving earlier evidence and help |
| Active | Agreed close with evidence | One immutable-by-default session file, then a refreshed checkpoint |
| Any | Save failure or conflicting history | Disclose the gap. Reconcile from the last intact record before resuming |

A pause can last any length of time. A turn, a role handoff and a calendar day do not complete a session. A learner may deliberately end a short lesson after a single exercise. Never simulate work to fill the rest of the session.

## Records

The [optional state engine](tools/STATE.md) implements these transitions using the same 0.4 Markdown. Its Pending evidence log can be read by hand. Scheduled reviews and Last transition are generated checkpoint sections. The numbered sessions remain authoritative. There is no required sidecar database.

A private workspace can hold multiple courses for one learner. Each course has a stable directory ID and independent schedule. Course IDs use lowercase ASCII letters, numbers and single internal hyphens, at most 64 characters. Avoid Windows device names. Display titles can use any language. Use UTF-8. Never combine two learners' records. Keep example data separate.

```text
Academy/
  Home.md
  Courses/
    japanese/
      Overview.md
      PROFILE.md
      NEXT.md
      sessions/
        0001.md
        0002.md
    rust/
      Overview.md
      PROFILE.md
      NEXT.md
```

**Course selection.** Resolve the learner's named course first. Ask when ambiguous. Never carry help, mastery, exam counters or open errors from one course into another. Only the Mentor writes the shared index. Pause or close a course before changing its writer.

**Indexes.** Home links to course overviews and checkpoints. Each overview links to its profile, checkpoint, lessons, reviews and Home. Both are derived views. Neither overrides evidence in the individual records. Use the [vault guide](OBSIDIAN.md) to choose between hand-maintained and generated indexes. A failure to refresh a view does not justify closing the same session twice.

**Compatibility.** Existing 0.1, 0.2 and 0.3 records remain readable with their original assessment schedule. A legacy `.academy/` can still be used directly. The optional importer makes a separate copy of the core records and preserves the original. Choose a single active copy. Portable Markdown is the baseline. No Obsidian settings, plugins, shell or database are required.

**Profile.** [PROFILE.md](templates/PROFILE.md) holds learning preferences, the current goal, permissible notes, a milestone list and a role plan. Keep a short history of changes. Record observations separately from self-reports. Under `## Milestones`, use one `- [ ] action — criterion` per step in plan order. After observed success use `- [x]` and cite the session. A checked step can be assisted if the criterion permits that. The fraction of completed steps describes this plan only. Show current skill evidence, blockers and next action separately. Keep the text usable without Mermaid.

**Course status (0.4).** Put one `- Course status: active` line in PROFILE under Goal. Missing means active. Use `completed` when study ends, and `maintenance` only after a separate opt-in. A completed course keeps its evidence, open practice and dates but contributes no due reviews or new prompts. Resume stored practice only on request. A one-off request never switches status. Stop maintenance by restoring completed. Pause or preserve unfinished work before ending. Clear an outstanding check if the learner cancels it by ending study without verification. An actual pending submission still needs protection. Changes require profile permission and a verified index refresh where authorized. A change of status adds no session. Use the same choices in chat when storage is declined.

**Review choices (optional, 0.4).** To set an item aside, add `## Review choices` in PROFILE. Use one line such as `- dormant: object-location` per selected stable skill ID. The choices are `active` (default), `maintenance` (lower priority), `dormant` and `archived` (both withheld from active review). A reference-only item can stay in notes. These choices never grant course maintenance or remove performance evidence.

**Checkpoint.** [NEXT.md](templates/NEXT.md) is a working summary. The first three fields are `After` (number of completed sessions, initially 0), `State` (ready or paused) and `Next` (one action). When paused, include the task, learner's last move, pending question, current help, allowed tools and assessment status. Preserve all active skills, due sessions, unresolved errors and current teaching experiments. Compress old observations to relevant evidence with a session number.

**New checkpoints.** Keep those three fields first. Under a separate `## Protocol` heading put `- Format: 0.4`. Optional fields in this section are `- Cadence: 4`, `- Considered: 0` and `- Check: none`. See [Scheduling](#scheduling). Preserve the marker on every refresh. In a paused checkpoint, put these single-line fields under `## Unfinished task` before the review notes.

| Field | Value |
| --- | --- |
| Mode | `practice`, `assessment` (includes awaiting evaluation), or `evaluated` (verdict reached, session still open) |
| Open | For new 0.4 pauses, write the one open session number as `After + 1`. Existing checkpoints may omit this redundant check. |
| Task | Attempt identifier and exact outstanding prompt |
| Criterion | How the learner can demonstrate the skill |
| Aids | Allowed tools and what the learner actually used |
| Hint | Greatest help for this attempt from 0 to 6. Both assessment and evaluated require 0 |
| Move | Last move or no submission, and what is pending |

In `## Pending evidence`, keep a compact entry for every **earlier** attempt from the same open session, including completed exercises. Preserve attempt ID, stable skill, task, criterion, response or missing evidence, allowed and used aids, highest hint, outcome, assessment stage and verdict if known. A revision keeps its original attempt ID. Do not schedule provisional work. If the learner starts practice after evaluation, Mode becomes practice, add the optional field `- AfterExam: yes` under Unfinished task, and keep the finished evaluation in Pending evidence. For 0.4, both a pause at `Mode: evaluated` and a later pause with `AfterExam: yes` require exactly one `- Verdict: A1 · independent, criterion met, reasoning observed` line in Pending evidence, replacing the example with the actual decision in the chosen language. Carry the very same verdict into later practice. A bare mode label or a practice note cannot establish that the evaluation finished. When the line is missing, verify the original verdict before restoring it. Never manufacture a verdict to bypass a warning. The permanent schedule changes only on close. Remove both temporary sections after verified close. Keep the review queue and teaching notes. Do not put clues in a learner-facing assessment prompt. Use the same handoff in chat when notes are declined.

**History.** Each [session](templates/SESSION.md) is one file numbered from 1, padded with zeros to four digits only when shorter. Start with `# Session N`. Use the exact English field labels below. Keep teaching and feedback in the selected teaching language. Write learner-facing lesson text, examples and recall prompts in the chosen notebook language, retaining target-language phrases and source quotations as given. Use the teaching language for other prose unless the learner specifies otherwise. Format each field as a single line `- Label: value`. Keep structural digits in ASCII. Additional prose belongs under `## Reflection`. Do not paste raw submissions into these fields.

| Section | Required | Conditional |
| --- | --- | --- |
| Header | Goal, Assessment, Teaching, Next | Challenge, Result and Critique for a completed assessment |
| One or more `## Skill: name` blocks | Level, Hint, Evidence | Id for a stable key distinct from the label. Transfer for level 4. Error and Retest together for a new or recurring error. Resolved for a previously open error corrected independently |
| Reflection | Include each active teacher's observation and next experiment here or in Teaching | Reference earlier notes by number when revising a hypothesis |

`Assessment` is one of `practice`, `solo` or `peer`. The latter two mean a completed, evaluated, unaided challenge. Use peer only for a separate reviewer who actually evaluated the attempt. Include provenance in Result. Use practice for a skipped or interrupted exam closed as a regular lesson. An interrupted exam can also remain paused. For a graded session the initial skill blocks describe only unaided attempts. At least one must have an observed result (level 1 or higher). Unavailable evidence alone cannot finish an evaluation.

**Mixed sessions.** If the learner does more practice *after* a finished evaluation, put a single `## After assessment` heading before those additional skill blocks, still before Reflection. The original Challenge, Result and Critique remain unchanged. Both phases need evidence. The latest meaningful result per skill sets the review. Carry open errors across phases, but calculate spacing against the preceding completed session's last observation of that skill, only once. An answer revised with help is assisted. Help before evaluation converts the challenge to practice, even after submission. Do not use the separator to excuse an aided exam.

**Reconcile the verdict.** Before closing, compare the spoken decision with the header. In 0.4 reserve the `Result` field for completed evaluations. Keep `Assessment` at `solo` or `peer` when practice follows grading. Describe ordinary practice and converted or interrupted attempts in Reflection. If a practice header and a Result disagree, inspect the original submission, actual help and verdict. Never infer a pass from the label. For a final, identify it in Challenge, specify the scope and include the actual outcome in Result. A declined final has no evaluation fields.

For new lessons add a short explanation, one example from this session and a retrieval question below `## Reflection`. Link back to `../Overview.md` in vault mode. The structured header stays first. Use relative Markdown links with the file extension. Properties belong on index notes only.

**Skill identity.** Prefer a short stable `- Id: object-location` within each skill block, with a localized display heading like `## Skill: جای اشیا`. Repeat the ID every time. For a skill without an ID, the original heading text after `## Skill: ` is the key. To rename it without losing evidence, give the next block that exact original key as its Id. Names and keys use Unicode NFC and case folding. Use distinct descriptive keys for case-sensitive concepts. Never infer that two keys refer to the same skill. Within a phase, keys and display labels must each be unique.

Use one block per skill per phase for the latest meaningful attempt, with a summary of earlier help in Reflection. A revised answer to the same question remains the same attempt. An independent rating in that session requires a genuinely fresh problem.

**Work outside the two most recent skills.** If the learner practices a different decision, record that decision under its own stable ID. A new task such as labeling a report can show whether someone communicates units clearly while leaving their earlier calculation evidence untouched. Do not invent a rating for either older skill. Without observable work, pause or end the conversation without advancing the session count.

## 5. Evidence and error handling

Optional [effectiveness observations](tools/TRANSFER.md) keep baseline, nearby practice, changed conditions and follow-up separate for one skill, rubric and resource policy. They live in Reflection and never change the review interval on their own. No observation is required to continue in Markdown.

For [dated comparisons](tools/TRANSFER.md#dated-follow-ups), an observation may include its actual calendar date and a followup may indicate intervening review. Keep raw followup counts separate from elapsed days between comparable fresh attempts. No automatic Retained status follows from dates, a new chat or a simulator result.

Apply [the scientific check](teaching/QUALITY.md) before recording a judgment. A teacher error earns no learner penalty. A checked observation can carry a Finding in its attempt log. That field describes the criterion verdict, independently of help level or mastery. The [local checker](tools/QUALITY.md) is optional. Markdown-only teaching follows the same decision rules.

The [playbook](teaching/PLAYBOOK.md) defines all seven hint values. Zero means no instructional aid, 1–5 progress from a question to a fragment and 6 records a full answer. Only provide a worked answer on explicit request. If one appears accidentally before judgment, acknowledge the mistake and still record 6. Treat a repeated answer as recognition at most. Preserve the original attempt's help level for ordinary feedback after a verdict. Record the highest delivered aid. A requested accommodation can change the medium without changing the level.

| Level | Minimum evidence | Initial interval |
| --- | --- | --- |
| 0 | Status unknown. Record what could not be checked | 1 |
| 1 | Studied or recognized, no successful application demonstrated | 1 |
| 2 | Applied successfully with help, hint 1–6 | 1 |
| 3 | Fresh independent application plus reasoning, hint 0 | 2 |
| 4 | Independent application in changed conditions plus explanation, hint 0 | 4 |

**Optional interactive explanations.** A coded, time-consuming or paid demonstration requires specific learner approval before creation or display. Approval covers just the described example and delivery method. Neither storage consent nor a stored request confers authority to build, run or share code. A decline or unanswered offer has no effect on evidence, help level or assessment status. A requested demonstration during testing requires agreement to switch to practice before aid. Record only assistance actually given. For a pause, put the proposal or last seen step in Move and the aids used in Aids. Preserve the highest Hint. After delivery, use a fresh unaided task before claiming independence. See [the procedure](skills/interactive-explanation/SKILL.md).

**Interactive artifacts.** A temporary demo stays in chat or an approved ephemeral preview. A saved or evolving demo is an optional artifact, not a session record. With separate permission, create it only under the selected course's `materials/interactive/` directory. Validate the parent directory and filename, reject symlinks, never overwrite an existing file, create atomically and read the new bytes back before reporting success. Use `<slug>-vNN.html` for evolving versions and keep a small `INDEX.md` with the approved scope, date, status and version links. Keep executable code out of `NEXT.md`, `sessions/` and assessment evidence. A failed or partial write is disclosed and leaves the prior version untouched. Withdrawal stops future execution or updates. Deletion, cleanup, publication and running generated or learner code each need separate approval. The optional artifact directory is ignored by the state engine and vault indexes unless the learner explicitly asks for a link.

For a failed task, use the level actually supported by the evidence. Distinguish lack of evidence from failure. Put unavailable follow-ups in Reflection. A first level 0 can document an unverified skill. Subsequent level 0 entries cannot overwrite an existing observation, change its review date or establish a completed evaluation. This also applies to an unanswered exercise after grading in the same lesson. A lower current observation leaves earlier successes in the history. No single score is a judgment of the learner.

One open error per skill is tracked in this version. Use narrow skill names for different issues. Describe the decision and its effect in Error, and a new test in Retest. A new Error updates the open issue. Only Resolved with fresh independent evidence closes it. A correct answer after coaching keeps it open. Missing fields never silently clear an issue.

## Scheduling

Let `s` be the session in which the current evidence was recorded. Start with the initial interval in the table. When both the previous and current observations are at least level 3, use the larger of the initial interval and twice the previous interval, up to 8. An open error overrides the interval to 1. The next due session is `s + interval`. Carry unobserved skills forward with the original due number. Use the resulting schedule as a teaching heuristic and keep missed reviews visible.

For example, level 2 in session 1 gives a review in 2. A fresh level 3 there gives a review in 4. Another independent success in 4 is due in 8. A pause before completing session 4 changes nothing.

**Hybrid review.** Reuse one queue per course. Prefer blocking errors and then older due items. Consider actual elapsed time, goals, prerequisites, evidence, learner-agreed dates and available time when choosing a useful activity. Use [the review methods](skills/review/methods.md) for alternatives, breaks and freshness checks. A graduate who opts into maintenance receives at most one suggested review when they return. No background reminders, catch-up requirement, automatic course or loss of mastery by date.

**Review holds (optional, 0.4).** Treat a skip as a choice about the next offer. If the learner wants to skip reviews today, do not immediately propose a substitute. Carry the decision in chat. Within checkpoint permission, use a separate `## Review holds` section in NEXT, outside Protocol. Each line identifies the release condition and a stable skill ID. Use `*` for all reviews.

- `- return: *` suspends offers until the learner returns and agrees to resume. Remove the hold then.
- `- 2027-01-15: order-total` defers that skill until the start of January 15 on the host’s local calendar. For “skip today” use tomorrow’s local date. Use return when the date or time zone is uncertain.

Keep all unexpired holds across pauses and closes. Any matching hold applies. To resume sooner, remove only the requested hold with permission. The helper filters suggestions and due counts, keeps evidence and original dates, and suppresses potentially stale free-text suggestions while holds apply. The Mentor can still continue the learner's chosen task. An active check and unfinished work retain priority. Suspending review offers leaves the internal assessment decision on its normal cadence. The decision alone cannot trigger a test. Refresh authorized indexes when a hold changes or expires. Plain text in Next alone cannot instruct the helper to skip a review.

**Assessment decisions in 0.4.** For an active course, after `Cadence` completed sessions since `Considered`, ask internally what new evidence a test would add. Cadence is a positive session count (default 4, up to 9999). Considered is the completed count at the last such decision (initially 0). After deciding, update Considered to the actual count within consent. A pause advances neither count. Recent independent evidence can justify continuing without a test. With four lessons closed and Considered 0, consider need now. With Considered 4, the next decision is after eight completions. A learner may request assessment earlier.

Keep `Check` at `none` unless an actual check is outstanding. Use `due` for a selected, deferred or converted challenge. Preserve it until a completed evaluation is closed or the learner cancels it. A periodic consideration alone never starts a test or hides progress. After graduation assess only by request. Leave the course status unchanged for a one-off recheck. An explicit outstanding check protects the views even then. If the learner ends without it, clear the cancelled check within scope. Until reconciled, a stale due flag keeps completed-course views neutral without prompting a new test. Paused assessments, submissions awaiting evaluation and ambiguous checkpoints remain protected regardless of cadence.

**Legacy schedule.** For checkpoints with no marker or Format 0.3 the first combined assessment is due in session 4. After a completed assessment in session `a`, the next is due in `a + 4`.

**All formats.** When due, offer a fresh challenge before providing targeted teaching. If it is deferred, carry it forward. A paused attempt resumes first. Until a due or active challenge is evaluated, keep generated progress views neutral. Show counts, logistics and generic links. Use a neutral course ID in place of a potentially revealing title. Withhold grades, error details, lesson goals, reviews and targeted examples. This is presentation only. The learner owns and can read their underlying notes. A failed unaided attempt with a completed evaluation counts. Help before evaluation converts it to practice. Do not hand over an answer key while testing. Include at least one teaching critique and its proposed remedy.

## 6. Keep records separate

Grow the learner’s linked notes in their chosen language and preserve their edits. Keep the study text separate from assessment evidence and teaching observations. Use [Correction](skills/correction/SKILL.md) to trace an error across all authorized records. Only reuse items in another course with [selective approval](skills/course-transfer/SKILL.md).

- Learner preferences and the current goal live in PROFILE. Keep them editable.
- Each active teacher contributes an observation, a tentative interpretation, an adjustment and a way to test it. Store these under the role in the session reflection.
- The Mentor carries useful findings into NEXT for the next teacher. A disagreement remains an open question until another task distinguishes the explanations.
- The skill map lives in the route and history. For each milestone, note prerequisite skills, their latest evidence and any blockers. Adapt the route when a prerequisite fails or the learner transfers early.

A fresh agent should be able to explain why it changed one exercise from the records alone. Retire a hypothesis that fails a later test. Do not infer identity, health, aptitude or motivation from a pattern of mistakes.

## 7. Durability and portability

Only one writer per course. Before closing, check the last file and the checkpoint. Do not overwrite an existing session. If the same close is requested again, return its existing result. Write a new complete record, read it back, then update and reread the checkpoint. Use exclusive creation and atomic replacement for individual files where available. Never claim a multi-file transaction.

If After trails history, inspect the last valid record and reconcile the checkpoint without discarding a newer paused attempt. If it leads, a file is malformed or there is a gap, stop writing and ask for the missing evidence. On conflicting copies, retain both privately until the learner decides. For a correction requested by the learner, verify the specific change and recompute affected due dates. Respect deletion requests through the host's normal confirmation rules.

Without files, follow the [portable handoff](skills/session-handoff/SKILL.md#portable-handoff). Carry the approved plan, constraints, placement choice, active format, consent limits, holds, completed count, exact pending work and assistance, review history, assessment state and next experiment within the learner’s scope. Flag any omissions. The learner decides whether to paste it into a new agent. No account sync is implied.

## 8. Compatibility and evolution

The baseline requires a host able to read text and wait for a learner response. File access enables private resume. Delegation enables actual independent review. An optional script checks arithmetic without reading messages or calling a model. See [host recipes](adapters/README.md) and [manual acceptance tests](tests/acceptance.md).

**Upgrade a copy only by request.** For legacy courses keep the older layout unless the learner requests an upgrade. To opt in, pause, copy the folder privately, compare the last session and open work, and convert the checkpoint on the copy using [NEXT](templates/NEXT.md). Map existing milestones to checkboxes without assuming success. Confirm unrecorded aids or missing evidence with the learner. Preserve lesson files. On conversion to 0.4 keep an outstanding assessment as Check: due, preserve paused and evaluated states, retain the original review dates and agree on the last consideration count. Default to zero if no decision is recorded. Do not infer completion or permission from an old note. Run the optional [doctor](tools/README.md) or inspect the same fields manually. If historical lessons lack links or reflections, keep the old format until the learner decides how to handle these gaps. Never invent retrospective observations. Resume only one copy.

Older inspectors may reject new Id fields or mixed sessions. Use the 0.4 reader for new checkpoints. It accepts the legacy layout, but flags ambiguous reserved headings after Reflection and wholly unobserved exams for manual reconciliation. Fence literal record examples with backticks or tildes. No automatic migration or rewriting occurs.

The format is versioned here. Additive prose sections are safe when they do not shadow reserved fields or headings. A future breaking change must document migration, preserve the original course and include a round-trip fixture. Planned work includes more translated onboarding material, import and export tests across hosts, and additional teaching methods with measurable acceptance criteria. The architecture remains agent native.
