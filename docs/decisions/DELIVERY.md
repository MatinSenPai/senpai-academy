# Governance, languages and scope

[Design 0.1.0-draft.3](../README.md) · Review draft · [All decisions](README.md) · [Release planning](../ROADMAP.md)

## D30

**Document decisions before implementation** · [Design review](../README.md)

Maintain the vision, learner flow, architecture, terminology, skill design, permissions, migrations, benchmark and release plan in English. Version decisions with context, alternatives, consequences, observable checks and conditions for reconsideration. Separate maintenance from tutoring.

**Trade-off.** Relying on chat history makes review and handover fragile. Maintaining a second runtime specification can create contradictions. Design records explain intent and reference the current contract explicitly.

**Acceptance check.** A contributor can trace a requirement to its decision, planned release and check. Reading the draft for maintenance creates no course, changes no tutor instructions and requires no learner history.

*Revisit if a design change cannot be traced to a version or if examples acquire the force of hidden requirements.*

## D31

**Release in reviewable increments** · [v0.3.0](../ROADMAP.md#v030)

Plan product milestones from v0.3.0 to v1.0.0. Use a GitHub milestone, scoped issues, linked pull requests, a changelog and release notes for each version. Follow specification, test, implementation, review, benchmark and release in that order.

**Trade-off.** One large rewrite makes regressions and migration failures difficult to isolate. Incremental work requires maintaining compatibility and distinguishing partial features from shipped ones.

**Acceptance check.** A release can be traced from its milestone to a decision, acceptance case, change, review evidence, benchmark coverage and user-facing notes. A failed gate leaves it unreleased.

*Revisit if a milestone cannot be tested as a useful increment or a release assumes a later feature.*

## D32

**Keep language choices independent** · [v0.3.0](../ROADMAP.md#v030)

Keep the root README in English. Put Persian first at the top of the language selector, ahead of the other translations. Offer roughly 10–12 alternatives. Use English for technical work and English and Persian for release notes. Choose teaching, source and note languages independently.

**Trade-off.** A single language setting is simple but prevents studying in one language from material in another. Translation coverage has a maintenance cost. The later clarification supersedes any reading that would make Persian the root README.

**Acceptance check.** A learner receives explanations in Persian, studies English material and requests bilingual notes. Navigation remains usable with mixed-direction text. Stable record keys survive a language change.

*Revisit if translated instructions diverge, missing translations are advertised as available or a language change splits skill history.*

## D33

**Offer creative learning experiences** · [v0.6.0](../ROADMAP.md#v060)

Propose a useful experiment, role-play, story, game, simulation or animated explanation proactively or after confusion. Label fictional assumptions. Always obtain explicit approval before a time-consuming, coded or paid experience. A general preference cannot waive this decision.

**Trade-off.** Waiting for failure misses useful teaching opportunities. Automatic generation consumes attention and resources. Specific approval adds a short pause and gives the learner an inexpensive alternative.

**Acceptance check.** An animation offer during an assessment reveals no clue. Declining leaves the attempt unchanged. Before a requested demonstration, agree to practice and get scope approval. Record delivered help and later test a fresh case.

*Revisit if the experience lacks a testable learning purpose, surprises the learner or leaks an assessment answer.*

## D34

**Defer an extension ecosystem** · Outside v1.0

Keep extensions, third-party packs, a marketplace, a plugin API and a dedicated installer outside this roadmap. Accept a useful Markdown procedure through a normal reviewed contribution.

**Trade-off.** General extension infrastructure introduces compatibility, trust and maintenance obligations before a demonstrated need. Ordinary contributions cost review time but use the existing workflow.

**Acceptance check.** A contributor can propose a teaching card with examples and probes without building or installing a plugin. No planned version depends on an extension service.

*Revisit only with concrete cases that ordinary skills cannot cover and a separate review of cost, permissions and maintenance.*

## D35

**Review the versioned design together** · [Design review](../README.md)

Deliver a complete English review draft first. Review the decisions, learning journey, file boundaries, release slices and simplifications with the maintainer. Begin implementation only after explicit maintainer approval.

**Trade-off.** Silent implementation would turn open design choices into compatibility commitments. A review step delays coding while changes are still cheap.

**Acceptance check.** The draft identifies its baseline, open choices and revision. No draft paragraph grants runtime permissions, changes the live protocol, creates release artifacts on GitHub or authorizes implementation.

*Revisit at the review meeting or when a proposed change materially alters an earlier agreement.*
