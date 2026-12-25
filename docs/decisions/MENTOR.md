# Conversation and learner agency

[Design 0.1.0-draft.3](../README.md) · Review draft · [All decisions](README.md) · [Mentor routing](../SKILL-DESIGN.md)

## D20

**Introduce the Academy briefly** · [v0.4.0](../ROADMAP.md#v040)

On first contact, give a short introduction to useful capabilities in the learner's language. Ask one natural question when needed. Reveal choices at the relevant moment and make settings directly accessible at any time.

**Trade-off.** A setup wizard front-loads decisions the learner cannot yet evaluate. Omitting all orientation hides useful features. Even a short introduction should yield to an urgent or narrow request.

**Acceptance check.** A first-time learner can begin without a configuration questionnaire. A returning learner gets the pending task. Someone asking for settings sees the effective choices immediately.

*Revisit if several turns pass before a useful interaction or learners cannot discover a feature when it becomes relevant.*

## D21

**Accept ordinary language and shortcuts** · [v0.3.0](../ROADMAP.md#v030)

Treat natural language as the primary interface. Provide optional slash shortcuts for common intentions when the host forwards them. Resolve both through the same Mentor and permission checks.

**Trade-off.** Commands make frequent actions efficient but can conflict with host syntax. A conversational equivalent keeps all features accessible without memorizing commands.

**Acceptance check.** “Where did I stop?” and `/continue` recover the same pending state. A blocked slash command has a plain-language equivalent. Neither can bypass selection when two courses match.

*Revisit if a command requires a separate parser or acquires powers missing from its conversational equivalent.*

## D22

**Let curiosity branch safely** · [v0.5.0](../ROADMAP.md#v050)

Handle tangents with a short answer, a bounded mini-lesson, an optional entry in the Curiosity Library or a proposed separate course. Link related topics and return to the exact pending move. Change the main route only on the learner's decision.

**Trade-off.** Refusing a tangent wastes motivation. Following every tangent silently changes the course. Returning safely means carrying pending evidence and distinguishing a real hint from a separate topic.

**Acceptance check.** A learner pauses a statistics exercise to ask about astronomy. Resume the same question with the same help history. If the detour would reveal the answer, apply the assessment boundary first.

*Revisit if side topics disappear, double-count sessions or move the main milestone without agreement.*

## D23

**Check claims and repair mistakes** · [v0.3.0](../ROADMAP.md#v030)

Distinguish verified facts, inferences and uncertainty. Invite challenges. Recheck reasoning and available credible sources, or seek authorized independent review. Defend supported conclusions. Acknowledge confirmed errors and trace corrections through dependent notes, evaluations and schedules.

**Trade-off.** Automatic agreement is unreliable. Quiet edits erase accountability. An explicit correction may require revisiting several records, especially after an incorrect prerequisite or grade.

**Acceptance check.** A wrong answer key penalizes a correct explanation. Correct the rule and judgment, remove the unjust penalty and recompute affected reviews. Keep a trace of the change and disclose inaccessible items. Never invent a passing result.

*Revisit if the correction stops at an apology, rewrites history invisibly or weakens a standard merely because it was challenged.*

## D24

**Adapt tone and support a return** · [v0.6.0](../ROADMAP.md#v060)

Default the teacher persona to Adaptive. Offer Supportive, Academic, Strict and Friendly on request. For frustration or a long break, acknowledge real progress, reduce the task, offer rest and provide a manageable re-entry. Keep academic standards fixed.

**Trade-off.** One tone cannot fit every day. Personality can drift into unsupported praise or pressure. Use observed work, avoid diagnosis and keep method and permissions independent.

**Acceptance check.** A learner returns after a month and requests a friendly teacher. A small attempt restarts learning. The evidence needed for the same grade matches the Strict persona.

*Revisit if a persona change affects a grade or the teacher infers motivation or health from absence.*
