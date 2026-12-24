# SenPai Academy protocol · 0.2

**Status** · First public specification. The teaching contract is plain Markdown. A host supplies the agent, its model and any permission to use files or collaborators. An implementation can follow this document with a text editor. The optional [inspector](tools/README.md) checks record structure and computes review dates.

## 1. Outcome and constraints

A learner names a goal in their own language. The first useful result is a task small enough to try now. The long-term result is evidence that they can perform, explain and adapt that skill without further hints.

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

1. Reuse an existing brief. Request only missing information that changes the first task. Establish a target behavior, practical constraints, available tools and preferred language. Respect a learner who wants a quick trial without a profile.
2. Select a prerequisite. Probe it with a short, low-stakes choice and ask why. Replace the subject or adjust the difficulty if the prompt measures unfamiliar vocabulary instead of the intended skill.
3. Propose a route from a small useful artifact through a changed constraint to a final independent performance. Tie every milestone to a test. Keep the route revisable.
4. Instantiate only useful roles. For a beginner learning illustration, a perspective Specialist might enter when the learner cannot predict a vanishing point. In a language course the equivalent might be a conversation partner handling an unexpected change of plans. Define an observable return from each role. Spell out when to retire a specialty.
5. Establish allowed aids and storage preferences. Ask before saving, sending content to collaborators beyond the agreed workspace, or changing the learner's own work. If the learner declines notes, teach in the conversation.

## 4. Session lifecycle

| From | Event | Result |
| --- | --- | --- |
| New | Goal available | Diagnostic or first exercise |
| Ready | Start or resume | Check due items, priority challenge and next milestone |
| Active | Learner gets stuck | One hint, then a new attempt |
| Active | Pause or handoff | Save unfinished work with its help history. Completed count stays fixed |
| Paused | Return | Restore the prompt and pending decision, preserving the highest hint |
| Active | Agreed close with evidence | One immutable-by-default session file, then a refreshed checkpoint |
| Any | Save failure or conflicting history | Disclose the gap. Reconcile from the last intact record before resuming |

A pause can last any length of time. A turn, a role handoff and a calendar day do not complete a session. A learner may deliberately end a short lesson after a single exercise. Never simulate work to fill the rest of the session.

## Records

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

**Course selection.** Resolve the learner's named course first. Ask when ambiguous. Never carry help, mastery, exam counters or open errors from one course into another. Only the Mentor writes the shared index. Close one course before changing its writer.

**Indexes.** Home links to course overviews and checkpoints. Each overview links to its profile, checkpoint, lessons, reviews and Home. Both are derived views. Neither overrides evidence in the individual records. Use the [vault guide](OBSIDIAN.md) to choose between hand-maintained and generated indexes. A failure to refresh a view does not justify closing the same session twice.

**Compatibility.** A version 0.1 `.academy/` directory remains a valid standalone record with the same PROFILE, NEXT and session format. The optional importer makes a separate copy of the core records and preserves the original. Choose a single active copy. Portable Markdown is the baseline. No Obsidian settings, plugins, shell or database are required.

**Profile.** [PROFILE.md](templates/PROFILE.md) holds learning preferences, the current goal, permissible notes, a milestone list and a role plan. Keep a short history of changes. Record observations separately from self-reports.

**Checkpoint.** [NEXT.md](templates/NEXT.md) is a working summary. The first three fields are `After` (number of completed sessions, initially 0), `State` (ready or paused) and `Next` (one action). When paused, include the task, learner's last move, pending question, current help, allowed tools and assessment status. Preserve all active skills, due sessions, unresolved errors and current teaching experiments. Compress old observations to relevant evidence with a session number.

**History.** Each [session](templates/SESSION.md) is one file numbered from 1, padded to at least four digits. Start with `# Session N`. Use the exact English field labels below and write the values in the learner's language. Format each field as a single line `- Label: value`. Keep structural digits in ASCII. Additional prose belongs under `## Reflection`. Do not paste raw submissions into these fields.

| Section | Required | Conditional |
| --- | --- | --- |
| Header | Goal, Assessment, Teaching, Next | Challenge, Result and Critique for a completed assessment |
| One or more `## Skill: name` blocks | Level, Hint, Evidence | Transfer for level 4. Error and Retest together for a new or recurring error. Resolved for a previously open error corrected independently |
| Reflection | Include each active teacher's observation and next experiment here or in Teaching | Reference earlier notes by number when revising a hypothesis |

`Assessment` is one of `practice`, `solo` or `peer`. The latter two mean a completed, evaluated, unaided challenge. Use peer only for a separate reviewer who actually evaluated the attempt. Include provenance in Result. Use practice for a skipped or interrupted exam closed as a regular lesson. An interrupted exam can also remain paused. Restrict skill blocks in an assessment to its unaided attempts.

For new lessons add a short explanation, one example from this session and a retrieval question below `## Reflection`. Link back to `../Overview.md` in vault mode. The structured header stays first. Use relative Markdown links with the file extension. Properties belong on index notes only.

Keep skill names stable across languages. Use one block per skill per session for the latest meaningful attempt, with a summary of earlier help in Reflection. A revised answer to the same question remains the same attempt. An independent rating in that session requires a genuinely fresh problem.

## 5. Evidence and error handling

The [playbook](teaching/PLAYBOOK.md) defines all seven hint values. Zero means no instructional aid, 1–5 progress from a question to a fragment and 6 requires an explicit request for a full answer. Record the highest delivered aid. A requested accommodation can change the medium without changing the level.

| Level | Minimum evidence | Initial interval |
| --- | --- | --- |
| 0 | Status unknown. Record what could not be checked | 1 |
| 1 | Studied or recognized, no successful application demonstrated | 1 |
| 2 | Applied successfully with help, hint 1–6 | 1 |
| 3 | Fresh independent application plus reasoning, hint 0 | 2 |
| 4 | Independent application in changed conditions plus explanation, hint 0 | 4 |

For a failed task, use the level actually supported by the evidence. Distinguish lack of evidence from failure. Omit an untested skill rather than downgrading it for absence. A lower current observation leaves earlier successes in the history. No single score is a judgment of the learner.

One open error per skill is tracked in this version. Use narrow skill names for different issues. Describe the decision and its effect in Error, and a new test in Retest. A new Error updates the open issue. Only Resolved with fresh independent evidence closes it. A correct answer after coaching keeps it open. Missing fields never silently clear an issue.

## Scheduling

Let `s` be the session in which the current evidence was recorded. Start with the initial interval in the table. When both the previous and current observations are at least level 3, use the larger of the initial interval and twice the previous interval, up to 8. An open error overrides the interval to 1. The next due session is `s + interval`. Carry unobserved skills forward with the original due number. Use the resulting schedule as a teaching heuristic and keep missed reviews visible.

For example, level 2 in session 1 gives a review in 2. A fresh level 3 there gives a review in 4. Another independent success in 4 is due in 8. A pause before completing session 4 changes nothing.

The first combined assessment is due in session 4. After a completed assessment in session `a`, the next is due in `a + 4`. When due, give a fresh challenge before providing targeted teaching. If it is deferred, carry it forward. A failed unaided attempt with a completed evaluation counts. Help converts it to practice. Do not hand over an answer key while testing. Include at least one teaching critique and its proposed remedy.

## 6. Four kinds of memory

- Learner preferences and the current goal live in PROFILE. Keep them editable.
- Each active teacher contributes an observation, a tentative interpretation, an adjustment and a way to test it. Store these under the role in the session reflection.
- The Mentor carries useful findings into NEXT for the next teacher. A disagreement remains an open question until another task distinguishes the explanations.
- The skill map lives in the route and history. For each milestone, note prerequisite skills, their latest evidence and any blockers. Adapt the route when a prerequisite fails or the learner transfers early.

A fresh agent should be able to explain why it changed one exercise from the records alone. Retire a hypothesis that fails a later test. Do not infer identity, health, aptitude or motivation from a pattern of mistakes.

## 7. Durability and portability

Only one writer per course. Before closing, check the last file and the checkpoint. Do not overwrite an existing session. If the same close is requested again, return its existing result. Write a new complete record, read it back, then update and reread the checkpoint. Use exclusive creation and atomic replacement for individual files where available. Never claim a multi-file transaction.

If After trails history, inspect the last valid record and reconcile the checkpoint without discarding a newer paused attempt. If it leads, a file is malformed or there is a gap, stop writing and ask for the missing evidence. On conflicting copies, retain both privately until the learner decides. For a correction requested by the learner, verify the specific change and recompute affected due dates. Respect deletion requests through the host's normal confirmation rules.

Without files, provide the learner a copyable summary with the goal, completed count, pending task, help so far, due items, last assessment, evidence and next experiment. Flag any omissions. The learner decides whether to paste it into a new agent. No account sync is implied.

## 8. Compatibility and evolution

The baseline requires a host able to read text and wait for a learner response. File access enables private resume. Delegation enables actual independent review. An optional script checks arithmetic without reading messages or calling a model. See [host recipes](adapters/README.md) and [manual acceptance tests](tests/acceptance.md).

The format is versioned here. Additive prose sections are safe when they do not shadow reserved fields or headings. A future breaking change must document migration, preserve the original course and include a round-trip fixture. Planned work includes more translated onboarding material, import and export tests across hosts, and additional teaching methods with measurable acceptance criteria. The architecture remains agent native.
