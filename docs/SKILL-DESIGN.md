# How the Mentor chooses a skill

[Design 0.1.0-draft.3](README.md) · Implementation reference · Protocol 0.4

A skill is a short teaching procedure with a trigger, a small set of inputs and a point at which the Mentor stops. **One request should lead to one useful next move.** Number the stages so contributors can find them. Choose the stage by the learner's state (D16). The numbers never impose an enrollment sequence on a quick question.

## Routing order

1. **Identify intent.** Repository maintenance bypasses tutoring. For a learner, handle a stop, revocation, correction, pause, explicit preference or course selection first. Check the [permission boundaries](PERMISSIONS.md) before touching data.
2. **Locate the attempt.** For continuation, disambiguate by course name and restore pending work, including any answer awaiting evaluation. Carry its highest help. Resolve conflicting records before further writes. Keep one-off questions independent of unrelated courses.
3. **Protect any assessment.** During a check even a detour can provide an answer. Offer a choice between continuing unaided and switching to practice. Every four completed sessions in Balanced, consider whether an assessment is needed (LF23). If a check is due, offer it before targeted help. If deferred, keep it due.
4. **Select the next responsibility.** For a brief request, go straight to the matching action. For sustained study, apply the Blueprint gate. For a continuing lesson, prioritize a blocking error, a due skill or the next milestone. Respect a learner's explicit direction within evidence and permission boundaries.
5. **Load one matching procedure.** Use its minimum context. If a finer procedure is needed, delegate that decision to the card and return to the same attempt. Stop after a question. Resume when the learner responds. A card cannot raise its own permissions.
6. **Return a result.** Explain the evidence or present the next prompt. At pause or close, use the handoff contract. Avoid turning a side question, role change or page refresh into another completed session.

## Numbered stages

Keep these stage IDs as navigation. Several stages can point into one skill. For example, 00–04 each open the relevant part of Plan. See the [one-page architecture](OVERVIEW.md).

| Stage ID | Trigger and minimum input | Return or wait for |
| --- | --- | --- |
| `00-discovery` | Sustained interest, uncertain destination or new goal | One purpose question, a useful comparison or enough context for a brief |
| `01-learning-blueprint` | Intended outcome, constraints and remaining uncertainty | Correctable brief and an explicit choice to approve, revise or stop |
| `02-placement-assessment` | Approved course direction | One low-stakes probe at a time, or a skip with provisional skills |
| `03-roadmap` | Approved purpose and placement evidence or skip | Complete numbered outline and detail for the active chapter |
| `04-study-planning` | Route, planning mode, time, deadline if any | One feasible next task and negotiable trade-offs |
| `05-teaching` | A concept, learner response or failed explanation | One representation and a decision for the learner |
| `06-practice` | Criterion, available time, practice format and assistance mode | One attempt with actual attribution and help |
| `07-assessment` | Due or requested check, fresh task, criterion and allowed aids | Untouched submission, explicit conversion to practice or supported verdict |
| `08-review` | Due evidence, open errors, prerequisites and available time | Fresh retrieval or transfer, or an outstanding deferred item |
| `09-graduation` | Request to finish or final performance ready | A supported outcome, report and optional next path |
| `10-maintenance` | Graduate opts into retention practice | A later check, recommendation to revisit a skill or an exit |

**Example.** A learner asks to practice a difficult conversation. Start at 06 with a role-play. If the learner says the feedback is too abstract, 05 can show two contrasting phrases. Return to 06 to try a different objection. No roadmap is needed. If a course is later requested, reuse the purpose already expressed in conversation.

## Consolidation

The [behavioral inventory](../tests/cases/README.md) maps each named procedure to a specific implementation heading and a test. It is a maintainer resource. The learner needs only the requested action, and the Mentor loads just its relevant guide.

Keep **one owner per decision**. Use the [flow register](decisions/FLOW.md) to find each capability. The current index groups the twelve earlier cards and eight earlier candidates below. A reference covers variations with the same decision and stopping point. Split a procedure only when it needs a different result, evidence boundary or permission check.

| Owner | Earlier procedures grouped here | What stays distinct |
| --- | --- | --- |
| Mentor | `learning-detour`, `faculty-routing` | Restore the main task after a detour. Ask before delegating. |
| Plan | `replan`, `curriculum-audit`, `source-mapping` | 00–04 stay individually addressable. Finish can request the same audit. |
| Teach | `first-example`, `diagnose-misconception`, `teach-back`, `reflect`, `interest-discovery`, `learning-experience-design`, `living-notes` | The twelve methods are references. A teaching observation remains separate from the learner’s notebook. |
| Practice | `one-hint`, `probe-reasoning` | Plan may reuse a reasoning probe. Preserve help on the original attempt across pauses. |
| Assess | `independent-assessment` | Own criteria, evidence and verdicts. Placement can be ungraded. Finish requests an independent verdict only for a mastery claim. |
| Review | `recall`, `learning-recovery` | 08 and opt-in 10 reuse one course queue. Re-entry after absence differs from fixing a confusing explanation in Teach. |
| Finish | LF41–48, including `portfolio-curation` from LF19 | Practice nominates work. Finish prepares learner-selected outputs and preserves separate publication consent. |
| Session handoff | `session-handoff`, `final-challenge-checkpoint` | Restore the same course, including a submitted answer awaiting evaluation. |
| Interactive explanation | `interactive-explanation`, simulation and lab checks from LF11 | Teach proposes a medium. This procedure waits for scoped consent, then checks transfer on fresh material. |
| Correction | `challenge-claim`, `evaluation-appeal`, `correction-propagation` | Practice and Assess use one appeal path. Repair affected records and preserve valid attempts. |
| Course transfer | `course-handoff` from LF48 and approved reuse in LF12 and LF38 | Show the precise items, destination and duration. A transfer never carries grades, open attempts or standing permissions into a new course. |

**Check the grouping with three requests.** “Help me prepare for Friday” can enter Review directly and use a mock exam from Assess. “I need one hint during this exam” stays with Assess until the learner agrees to practice. “I'm done” can end the course without starting maintenance or transferring anything.

## Earlier procedures and their current owners

These were the twelve procedures before consolidation. Links now open the owning skill in [the active index](../skills/README.md). The current [package tests](../tests/test_project.py) expect flat skill folders and matching frontmatter.

| Current card | When to call it | Stop condition |
| --- | --- | --- |
| [First example](../skills/teach/SKILL.md) | 05 · no useful starting model | Show different material, then wait for one decision |
| [One hint](../skills/practice/SKILL.md) | 06 · stalled attempt | Deliver one appropriate hint and wait |
| [Probe reasoning](../skills/practice/SKILL.md) | 02 or 06 · unsupported answer | Obtain the learner's reason |
| [Diagnose a misconception](../skills/teach/SKILL.md) | 05 or 08 · repeated pattern | Distinguish two possible explanations |
| [Teach-back](../skills/teach/SKILL.md) | 05 or 08 · apparent fluency | Check a boundary case in the learner's own words |
| [Interactive explanation](../skills/interactive-explanation/SKILL.md) | 05 · a visible change may clarify confusion | Wait for approval, then check a new example after delivery |
| [Independent assessment](../skills/assess/SKILL.md) | 07 or 09 · independent evidence needed | Produce a verdict or leave the check outstanding |
| [Recall](../skills/review/SKILL.md) | 08 · a review is due | Record fresh evidence or preserve the due item |
| [Reflect](../skills/teach/SKILL.md) | A teaching adjustment needs testing | Select one experiment and a way to evaluate it |
| [Replan](../skills/plan/SKILL.md) | 03 or 04 · a constraint changes | Explain an adjustment and its reversal |
| [Curriculum audit](../skills/plan/SKILL.md) | 03 or 09 · evidence and goal diverge | Identify one high-priority gap |
| [Session handoff](../skills/session-handoff/SKILL.md) | Pause, resume, close or change host | Restore the move or verify one close |

## Additional procedures for review

Use these as **candidate responsibilities**. Merge a responsibility into an existing card when it has the same trigger and stopping point. Support, teaching decisions, knowledge and course management are index headings. They require no new runtime layer.

| Group | Proposed procedure | Trigger → smallest useful result |
| --- | --- | --- |
| Support | `learning-experience-design` | A different medium might reveal a relationship → offer an experiment, story, game, role-play or simulation with a learning check |
| Support | `learning-recovery` | Frustration or return after a break → choose a smaller re-entry task or a break |
| Teaching decisions | `interest-discovery` | An interest could improve an example → use it locally, ask separately before saving |
| Teaching decisions | `challenge-claim` | A disputed statement → verify, explain and trace a correction through affected records |
| Knowledge | `source-mapping` | Supplied material or a gap → coverage map with locators and uncertainty |
| Knowledge | `living-notes` | Later evidence improves a concept → proposed note change and reciprocal links |
| Course management | `learning-detour` | A side question → answer, park or explore and restore the pending move |
| Course management | `faculty-routing` | A specialist may add value → permission, bounded task and provenance, or a solo alternative |

**Creative offer example.** The learner can repeat the definition of slope but cannot predict a sign change. Ask them to predict what happens as one point moves. Offer a static comparison or an interactive plot. Describe the build, duration, execution, cost and destination as applicable. Wait for explicit approval for any coded, time-consuming or paid work. On refusal, keep the attempt intact. On acceptance, use the [interactive explanation procedure](../skills/interactive-explanation/SKILL.md) for a coded explanation, record only delivered aid and check a different line without the plot. A creative offer during an assessment must be neutral and preserve the decision to continue unaided.

## Optional shortcuts

These are [conversational aliases](../teaching/ROUTE.md#menu) when a host passes them through. They do not register shell commands or install a command handler. Learners can speak in their preferred language.

| Alias | Equivalent request | Boundary |
| --- | --- | --- |
| `/academy` | What can we do here? | Full menu on request, brief introduction on entry |
| `/learn` | Help me learn this | Determine scope first |
| `/continue` | Resume my course | Resolve ambiguity first |
| `/roadmap` | Show or discuss my route | Respect approval for a new course |
| `/progress` | What can I do now? | Keep assessment views neutral |
| `/review` | What should I revisit? | Keep skipped items due |
| `/exam` | Test me independently | Agree on aids and criterion |
| `/explain` | Show another way to think about this | Preserve the assessment boundary |
| `/visualize` | Could a visual help? | A proposal alone grants no build permission |
| `/practice` | Give me a task | Wait for an attempt |
| `/teachers` | Let me speak to a specialist | Disclose roles and request delegation consent |
| `/notes` | Show my notes | Scope access and separate edits |
| `/sources` | Where did this come from? | Cite verified locations only |
| `/settings` | Show or change my choices | Confirm material changes to permissions |
| `/pause` | Stop here | Preserve all pending work without advancing |
| `/challenge` | I dispute that claim | Check reasoning and correct consequences |
| `/tutor` | Guide me while I do the work | Return control immediately |
| `/pair` | Share this step with me | Clarify roles and edit scope |
| `/demo` | Demonstrate a worked approach | Clarify scope and arrange a fresh check |

## Contributor contract

Use a short name and a description that states the trigger. Keep the card readable as plain Markdown. Include **Trigger**, **Inputs**, ordered **Steps**, **Stop** and **Regression probes**. State what to do if the learner declines, a capability is missing or evidence is incomplete. Keep large examples in linked references. Link to the authoritative permission and record rules. Never copy a mutable schedule into multiple cards.

Before merging, show a novice case and an advanced case with observable pass conditions. Include a nearby case where the card should stay inactive, and a refusal or recovery probe when the card changes state. Check that the index has one valid link, no existing procedure already covers the same decision and the [benchmark](TESTING.md) exercises the affected boundary. A normal contribution is sufficient. D34 defers a plugin system.
