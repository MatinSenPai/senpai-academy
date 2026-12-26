# Product roadmap

[Design 0.1.0-draft.3](README.md) · Implementation reference · Protocol 0.4

**[v0.7.1](../CHANGELOG.md)** · Ask separately before creating Academy records, maintaining linked study notes, using or installing Obsidian, and creating a coding workspace. Plain Markdown and chat-only teaching remain available. The public starter and release notes now point to v0.7.1.

**[v0.6.0](../CHANGELOG.md)** · Check the next teaching decision against explicit evidence. Measure transfer on a changed problem and record comparable uninterrupted intervals separately. The public starter and release notes now point to v0.6.0.

**[v0.5.0](../CHANGELOG.md)** · The existing plan and continuity flow now includes a first lesson from zero, a [first lesson benchmark](../tests/teaching-evals.md#first-lessons-across-subjects) and [opt-in updates](../UPDATES.md). Course records remain at 0.4.

**Release update** · [v0.4.0](../CHANGELOG.md) combines the proposed 0.3 reliability work and 0.4 course planning. The original targets below remain for design traceability. See the [release checklist](https://github.com/MatinSenPai/senpai-academy/issues/1) for the actual scope. Future milestones are proposals subject to the [design review](README.md#review-gate) in D30 and D35. D34 keeps an extension platform outside this plan.

| Proposed GitHub milestone | Learner-visible result |
| --- | --- |
| [v0.3.0](#v030) | A reliable next move and resumable evidence |
| [v0.4.0](#v040) | An agreed purpose and optional placement |
| [v0.5.0](#v050) | A complete route with an achievable next study window |
| [v0.6.0](#v060) | Teaching that changes when the learner needs another approach |
| [v0.7.0](#v070) | Linked private study materials that survive an upgrade |
| [v0.8.0](#v080) | Explainable assessment, review and progress |
| [v0.9.0](#v090) | Traceable sources, optional specialists and an honest finish |
| [v1.0.0](#v100) | A stable, documented, portable learning journey |

Each milestone builds on the previous one. The work items below are proposed issue scopes. Existing working-tree behavior needs review before counting it toward a release. Apply all previously established privacy, evidence and fallback requirements in every later milestone. Check a feature only where it exists. Never advertise later stages as functional placeholders.

## v0.3.0

**Core reliability and skills** · D16, D17, D19, D21, D23, D25, D29, D31, D32

Start from the reviewed public baseline and audit the existing protocol 0.3 working changes separately.

- Reconcile interrupted closes, paused attempts, mixed sessions, stable skill identity, open errors, help history and neutral assessment views. Cover each repair with a fictional regression.
- Review the existing cards and expose the stage map, on-demand routing, permission defaults, correction procedure and conversational aliases for supported behavior. Keep the optional Python offer and chat fallback explicit.
- Establish deterministic checks, issue and PR traceability, English technical guidance, Persian-first language navigation and a bilingual release-note process.

**Release check.** Pause after two attempts, resume in a fresh context and retry a close after an interrupted index write. Preserve both attempts and their highest aid, count one close and reveal no premature assessment cue. Repeat without Python and without storage. A maintenance request reads no learner records. An unsupported alias explains the available alternative.

**Hold if** a repeated operation creates a duplicate session, a denial produces a write, an unsupported mastery claim appears or an older supported course becomes unreadable.

## v0.4.0

**Discovery and placement** · D01–D04, D12, D20, D32

- Introduce the Academy briefly. Split quick help, one-off planning, returning work and ongoing study. Gather purpose, timing mode and language preferences only as needed.
- Implement 00–02 with direction trials, a reasoned challenge to a mismatch, a correctable Learning Blueprint and explicit approval. Offer placement with an immediate skip and provisional skill map.
- Reconcile any earlier instructions that start a diagnostic immediately for a concrete new course goal. Retain the direct path for small requests.

**Release check.** Two “learn Python” conversations reach different target performances. A learner rejects a recommendation, revises the brief and skips placement. No course roadmap precedes approval, no level is fabricated and the learner's choice wins. A question about one expression gets an answer on the first turn.

**Hold if** the teacher silently selects a career, enforces placement, asks for a full profile or creates a course for a single question.

## v0.5.0

**Roadmap, planning and session continuity** · D05, D12, D22

- Implement 03–04. Show chapter outcomes, prerequisites, outputs and criteria from the start. Expand the active chapter only. Provide plain Markdown and optional Mermaid.
- Plan flexibly, estimate toward a goal or work back from a deadline. Update estimates from real work. Explain the effect of a missed week and offer feasible alternatives.
- Support brief detours, a Curiosity Library, a separate course proposal and restoration of the original attempt across pauses.

**Release check.** Switch a university course from flexible study to a fixed exam date. Fit one meaningful task into ten minutes. Explore a tangent, pause and return to the exact prompt with its prior help and unchanged destination. Review the same route without diagram support.

**Hold if** a detour overwrites the course, future lessons are fixed regardless of progress or a missed day counts as completed work.

## v0.6.0

**Adaptive teaching and creative support** · D06, D24, D26–D28, D33

- Implement 05–06. Vary teaching method, persona and practice format independently. Support short recovery sessions and interest-based examples with save consent.
- Keep Tutor as the starting mode. Define explicit Pair and Demo transitions, contribution tracking and independent retests in programming and non-programming tasks.
- Extend the existing interactive explanation card with proactive experience design. Cover prediction, offer, specific approval, delivery, removal of the aid and transfer. Include a text-only route.

**Release check.** A learner rejects an animation and receives a different useful explanation. A second learner authorizes a particular coded view with no file save. A third requests Pair. Each keeps control of the work, receives credit only for observed performance and can later attempt an unfamiliar task unaided.

**Hold if** a general preference starts a build, a spontaneous interest is saved automatically, a tone change affects grading or instructor work is credited to the learner.

## v0.7.0

**Private workspace, consent-gated notes and upgrades** · D10, D13, D17–D19, D23, D26, D32 · shipped in v0.7.0

- Ask before creating an external private location, then accept a custom folder or safe child of an existing vault. Keep the chat-only fallback visible. Preserve legacy layouts and agree on a single active copy. Follow the [migration plan](MIGRATIONS.md) for later migrations.
- Separate Academy records, linked study notes and teacher observations. Ask before maintaining a living notebook and before using or installing Obsidian. Keep plain Markdown available.
- Keep coding work in a separate workspace with its own path and operation consent. Existing health checks, backup, export, import and navigation tools remain optional and retain their own permission boundaries.

**Release check.** Verify the post-Blueprint storage question, both note and Obsidian consent questions, the chat-only fallback and the separate coding-project decision with deterministic contract tests. Live host behavior remains an external replay requirement.

**Hold if** a migration overwrites an original, a declined consent produces a write, Academy consent creates a coding project, or a note or software install starts without approval.

## v0.8.0

**Evidence, reviews and progress** · D07–D09, D15, D23, D25

- Implement 07–08 around the existing independent assessment rules. Add the four chapter recommendations, explicit gaps and fresh tests for advancement.
- Specify calendar and evidence signals with controlled-clock examples. In Balanced, consider the need for an assessment every four completed sessions. Keep that decision separate from review scheduling (LF23). Cover deferrals, prerequisites, errors and mixed review.
- Provide scoped Home, progress, Review Center and optional recognition. Distinguish checklist completion, assisted success, independent application and transfer.

**Release check.** Reproduce the [five-session simulation](TESTING.md) and a long absence. Defer a review, proceed with a known gap, correct a mistaken judgment and turn off badges. Verify neutral views before evaluation, recalculated due items after correction and identical learning evidence with rewards off.

**Hold if** missing evidence becomes a failure, a chart reveals an exam clue, a deferred item disappears or rewards alter an evidence judgment.

## v0.9.0

**Faculty, sources and graduation** · D11, D13–D15, D23, D29

- Support Solo, authorized Smart Multi-Agent and optional Full Faculty. Implement direct specialist requests, bounded questions, provenance, failed handoffs and a single writer.
- Support Mentor-led, learner-supplied and Hybrid material with coverage mapping, traceable locators, uncertainty and corrections.
- Implement 09–10. Offer a subject-appropriate final challenge, a report, skill map, portfolio, personal non-official certificate, next path and optional Maintenance.

**Release check.** In a language course, handle an unexpected change of plans. In a project course, explain and adapt a design. In an exam course, solve a new timed task. Compare an actual authorized review with Solo, flag an unavailable source and demonstrate both completion without verification and a passing independent final.

**Hold if** a reviewer is invented, a source location is fabricated, a handoff exposes extra data or a skipped challenge produces a mastery certificate.

## v1.0.0

**Stability and public readiness** · D01–D33, subject to D34 and D35

- Review every decision against shipped behavior, short and long examples, failure paths and migration fixtures. Freeze the supported public contract and document how to update or roll back.
- Exercise the complete benchmark across subject families, restricted hosts, approved tools and collaborator failures. Publish coverage, known gaps, regression fixes and optional evaluation costs separately.
- Complete reviewed README translations for the agreed language set, check RTL and mixed-language navigation and keep the English guide canonical. Review bilingual release notes against actual behavior.

**Release check.** A new learner can start, pause, switch hosts, recover, learn with or without files and finish honestly. An existing learner can upgrade a copy and return to the same decision. A maintainer can trace each promise to a decision, test, issue, reviewed change and release note. Paid tests can remain explicitly unrun.

**Hold if** a mandatory deterministic check fails, a critical privacy or evidence issue remains open, a documented path cannot be reproduced or a breaking change lacks an approved migration.

## Release workflow

Use this cycle for **each** version after authorization. The design draft creates no remote objects.

1. **Specification.** Open a GitHub milestone for the product version. For each issue, name the learner outcome, decision IDs, baseline problem, proposed change, scope exclusions, acceptance case, negative case, compatibility and privacy impact.
2. **Test.** Add a reproducible failing case or an observable teaching probe first. Use fictional data. Define what evidence would contradict the claim.
3. **Implementation.** Keep one coherent change per pull request. Link the issue, milestone, decisions, tests, migration impact and draft changelog entry. Update affected instructions and translations together.
4. **Review.** Inspect the behavior, user-facing wording, rollback and data scope. Check for simpler reuse of an existing skill. Resolve conflicting instructions before merge.
5. **Benchmark.** Run deterministic CI, record the affected probes, simulations and regressions, and label optional model checks pass, fail, blocked or unrun. Apply the [budget and release rules](TESTING.md).
6. **Release.** Check the milestone, close or explicitly reschedule outstanding issues, finalize the product changelog and publish authorized release notes in English and Persian. Include changes, limitations, supported record versions, upgrade and rollback steps, and test coverage. Tag only the reviewed product revision.

Use patch releases for compatible fixes. Call out any incompatible pre-1.0 change before release. From v1.0.0, reserve major versions for incompatible public contract changes, minor versions for compatible features and patches for compatible fixes. A product version never silently upgrades private records. If rollback is needed, preserve new work first and select a compatible reader using the [recovery procedure](MIGRATIONS.md#recovery-and-rollback).
