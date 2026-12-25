# Shared vocabulary

[Design 0.1.0-draft.3](README.md) · Implementation reference · Protocol 0.4

Use these meanings in design discussions, fictional test cases and future work items. The [current protocol](../SPEC.md) remains authoritative for existing data.

## Learning and planning

| Term | Meaning |
| --- | --- |
| Mentor | The conversational coordinator and sole writer of Academy records |
| Faculty | Teaching roles that can be handled by one agent or explicitly authorized participants |
| Discovery | A conversation that clarifies the desired change, alternatives, constraints and purpose of serious study |
| Learning Blueprint | The brief the learner can correct and approve before an ongoing course is planned |
| Roadmap | The learner's chapter outline with outcomes and criteria. The separate [product roadmap](ROADMAP.md) plans software releases |
| Stage | A numbered responsibility in the Mentor's routing index, such as 07 Assessment |
| Chapter | A part of a particular learner's roadmap, such as 02 Comparing groups |
| Milestone | An observable step in a course. In release planning, a GitHub milestone groups issues for a product version |
| Skill | Either a capability a learner demonstrates, identified in their evidence, or a teaching procedure in the public skill index. Keep the two identifiers distinct |
| Method | How to teach a concept, such as a Socratic question or a direct explanation |
| Persona | The teacher's tone. A Strict persona is independent of the Strict permission preset |
| Practice format | Project-Based, Exercise-Based or Hybrid |
| Assistance mode | Tutor, Pair or Demo. Changing mode does not authorize file edits |
| Detour | A side topic with a return point. The Curiosity Library holds questions the learner wants to revisit |

## Evidence and continuity

| Term | Meaning |
| --- | --- |
| Attempt | One learner response and its revisions on the same task, carrying the greatest instructional help actually delivered |
| Accommodation | A change of medium or access that supplies no information about the answer |
| Independent application | Successful use on a fresh task with reasoning and no instructional aid, within agreed conditions |
| Transfer | Independent application under a changed constraint with an explanation of the adaptation |
| Assessment | An unaided performance evaluated against stated criteria. A separate reviewer is optional and must be identified honestly |
| Combined assessment | A fresh task testing several skills together. Protocol 0.3 schedules it for session 4 and four sessions after each completed assessment. Protocol 0.4 implements LF23 by reviewing the need for a test every four completed sessions in Balanced |
| Final challenge | The independent performance aligned with the course goal. Passing it is necessary to confirm course mastery |
| Study complete | The learner chose to finish. Report whether mastery was verified separately |
| Maintenance Mode | Optional retention practice following completion. Repository maintenance is a separate engineering activity |
| Session | A unit of work closed once with evidence. Turns, pauses, elapsed days and role changes never increment the count by themselves |
| Checkpoint | Current resume state, pending work, review queue, open errors and next move |
| Handoff | A portable account of context and pending work for another session or host. A chat handoff does not imply a file was saved |

### Current evidence scale

The 0.4 [record rules](../SPEC.md#records) and [schedule](../SPEC.md#scheduling) distinguish **evidence** from **help**. The two numbers serve different purposes.

| Evidence level | Supported conclusion |
| --- | --- |
| 0 | Unknown or unobserved. No failure inferred |
| 1 | Studied or recognized. Successful application remains unproven |
| 2 | Applied successfully with instructional help |
| 3 | Applied independently on a fresh task with reasoning |
| 4 | Transferred independently to changed conditions with reasoning |

The [hint ladder](../teaching/PLAYBOOK.md#3-give-the-least-help-that-moves-the-learner-forward) runs from 0 for no help through 1 guiding question, 2 concept, 3 reference, 4 outline, 5 fragment and 6 full answer. Offer a worked answer only on explicit request. Record accidentally exposed solutions at their actual level. An offer alone supplies no aid. A hint-free incorrect attempt earns no automatic success. New independent evidence requires a genuinely fresh task after help.

## Records and permissions

| Term | Meaning |
| --- | --- |
| Academy engine | The public instructions, procedures, templates and optional helpers |
| Private workspace | A learner-selected folder for authorized study records. A vault is an optional way to navigate it |
| Living notes | Linked explanatory material the learner can read and improve over time |
| Teacher Memory | Scoped observations, tentative hypotheses and teaching experiments. A learner can inspect them |
| Learning Records | Evidence of attempts, help, evaluations, errors and corrections |
| Shared memory | Specifically approved items that may inform another course. This permission never transfers grades |
| Source Library | A map of required material, checked references, coverage and gaps |
| Derived view | A display reconstructed from authorized inputs, such as Home or Progress |
| Review Center | A view of upcoming, due and missed practice from permitted courses |
| Grant | Permission for a defined action, subject, destination and duration. A preset describes defaults within granted scope |
| Zero-Setup | A compatible conversational host and text are sufficient for learning. Local helpers, storage and integrations remain optional |
