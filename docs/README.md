# SenPai Academy design review

**Design 0.1.0-draft.3** · 24 December 2026 · Protocol 0.4 · [Product release v0.4.0](../CHANGELOG.md)

**Start with the [one-page architecture](OVERVIEW.md).** It maps all eleven stages to six main skills and four shared procedures. Open the [48 learning decisions](decisions/FLOW.md) to check what each group retains. Stage 10 uses the same review queue after explicit opt-in.

For a worked example, read the [learner journey](LEARNING-FLOW.md). It follows a learner from “I want to learn Python” to an independently defended result, with exits for quick help, a declined diagnostic, a pause and completion without verified mastery. Use the [decision register](decisions/README.md) to review any choice by its original discussion number.

The [entry instructions](../AGENTS.md), [skill index](../skills/README.md) and [protocol](../SPEC.md) govern live sessions. This tree also includes longer-term release proposals. The [product changelog](../CHANGELOG.md) distinguishes working capabilities from planned milestones.

## Review in three passes

| Pass | Read | Review question |
| --- | --- | --- |
| 1 · Learner experience | [Vision and defaults](VISION.md) → [Learning flow](LEARNING-FLOW.md) | Does a quick question stay quick, and does a serious course start with the right goal? |
| 2 · Responsibility and control | [Architecture](ARCHITECTURE.md) → [Skill design](SKILL-DESIGN.md) → [Permissions](PERMISSIONS.md) → [Migrations](MIGRATIONS.md) | Can a learner change direction, refuse a tool, recover work and know who may see it? |
| 3 · Delivery | [Benchmark](TESTING.md) → [Product roadmap](ROADMAP.md) | Can each increment demonstrate its claims without requiring a paid model run? |

For reference, use the [glossary](GLOSSARY.md), [35 decision records](decisions/README.md) and [design changelog](CHANGELOG.md). The two diagrams have text equivalents. Each document can be reviewed independently.

## Decisions most likely to affect the experience

| Situation | Agreed direction | Where to check |
| --- | --- | --- |
| A tool is mistaken for a goal | Explore why, offer a reasoned alternative and let the learner choose | [D01–D03](decisions/DIRECTION.md#d01) |
| The learner wants a serious course | Approve the Blueprint, offer skippable placement, show the full outline and expand one chapter at a time | [D03–D05](decisions/DIRECTION.md#d03) |
| The learner gets stuck | Change the method, give one hint at a time and offer a concrete alternative. Get approval for costly, time-consuming or coded experiences | [D06](decisions/STUDY.md#d06) and [D33](decisions/DELIVERY.md#d33) |
| The learner finishes or takes a break | Preserve pending work. Report demonstrated skills separately from checklist completion. Require an independent final for mastery | [D08–D09](decisions/STUDY.md#d08) and [D15](decisions/SYSTEM.md#d15) |
| The Mentor learns a preference | Ask before saving interests and separately before cross-course reuse. Keep notes, teacher memory and evidence distinct | [D10](decisions/STUDY.md#d10), [D13](decisions/SYSTEM.md#d13) and [D26](decisions/QUALITY.md#d26) |
| A collaborator or tool might help | Check actual capabilities and scoped permission. Keep Solo, Markdown and chat available | [D14](decisions/SYSTEM.md#d14), [D17–D19](decisions/SYSTEM.md#d17) and [D29](decisions/QUALITY.md#d29) |
| The teacher is wrong | Recheck the claim and repair dependent notes and judgments | [D23](decisions/MENTOR.md#d23) |
| The project grows | Keep the English README, put Persian first in the selector, ship incrementally and defer a plugin ecosystem | [D30–D35](decisions/DELIVERY.md#d30) |

## What is settled and what is proposed

The [register](decisions/README.md) records the chosen direction. **D34** records a deferral. The maintainer approved the local implementation after the **D35** review. The [active index](../skills/README.md) and [protocol](../SPEC.md) define current behavior. The questions below concern future changes and release planning. All learner examples are fictional.

| Proposed detail | Why review it | When it matters |
| --- | --- | --- |
| Additional skills and aliases | Extend one of the ten existing skills where possible. Preserve working links | Before restructuring the index |
| Persisted permission settings and grant duration | A learner should be able to predict the next write or disclosure | Before saving settings across sessions |
| Private folder names, platform paths, backup retention and correction format | Avoid duplicate sources of truth and protect old work | Before a schema or storage change |
| Calendar weights and thresholds for chapter recommendations | Keep prioritization explainable and testable across subjects | Before the expanded review scheduler |
| Expansion of the ten localized quick starts into full guides | Match contributor capacity and keep translated guidance current | Before publishing longer translations |
| Issue boundaries, benchmark cases and stop conditions | Keep each release independently useful and reviewable | During planning of each milestone |

## Version boundaries

| Identifier | Meaning |
| --- | --- |
| `0.1.0-draft.3` | This design snapshot. [Revision policy](CHANGELOG.md#revision-policy) |
| `v0.2.0` and `c0699ce` | Most recent local ancestor tag and checkout commit observed when drafting. Public working-tree changes already existed |
| `0.4` in [SPEC.md](../SPEC.md) | The record protocol in the working tree. Older layouts retain their documented compatibility |
| `v0.3.0` through `v1.0.0` | Planned product releases. No tag or milestone is created by this draft |

## Review gate

Use a decision ID and an example when leaving feedback. For example, “D08 · Revise · A student has eight minutes before class. Show what stays due after skipping.” A comment on a proposed path can cite the document and heading instead.

- [ ] Review the quick, serious and returning learner paths.
- [ ] Check the high-impact boundaries around help, consent, corrections, evidence and graduation.
- [ ] Check the [complexity review](ARCHITECTURE.md#complexity-review), proposed file layout and deferred scope.
- [ ] Agree on the first release boundary and observable checks.
- [x] Record the approved implementation scope.

**Current status** · On 24 December 2026 the maintainer approved implementing the draft.2 architecture locally and delegated the Maintenance choice. The [decision](decisions/FLOW.md#maintenance-scope) limits follow-up to optional use of the existing review queue. Publication, learner migrations and the future release schedule remain separate decisions.
