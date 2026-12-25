# Quality, personalization and host capabilities

[Design 0.1.0-draft.3](../README.md) · Review draft · [All decisions](README.md) · [Benchmark design](../TESTING.md)

## D25

**Benchmark behavior and protect the budget** · [v0.3.0](../ROADMAP.md#v030)

Establish the SenPai Academy Benchmark. Run deterministic unit checks, case validation and scripted simulations in CI without paid services. Make live model evaluations optional with an explicit maintainer budget. Include behavioral reviews and whole-course scenarios.

**Trade-off.** Unit tests catch record errors but cannot establish teaching quality. Live tests can vary and cost money. Report the evidence and coverage of each layer separately.

**Acceptance check.** A contribution from a fork runs without provider secrets. A paid run without a defined ceiling stays unrun. A simulation detects a resumed attempt that lost its earlier hint even if the final score looks correct.

*Revisit when a real failure escapes the cases or a reported result hides untested behavior.*

## D26

**Personalize examples with consent** · [v0.6.0](../ROADMAP.md#v060)

Allow interests to emerge gradually or be volunteered. Ask explicitly before saving any interest in the profile. Obtain separate consent for cross-course reuse. Vary examples and test transfer away from familiar contexts.

**Trade-off.** A questionnaire can feel intrusive. Inferring a permanent profile from conversation can create false labels. Even a useful favorite setting risks teaching recognition of the example alone.

**Acceptance check.** A learner mentions football and declines storage. An example in this chat uses a league table. A later transfer problem uses library loans. No saved profile or shared memory mentions the interest.

*Revisit if personalization narrows the subject or inferred interests reappear after refusal.*

## D27

**Select the practice format by purpose** · [v0.6.0](../ROADMAP.md#v060)

Offer Project-Based, Exercise-Based and Hybrid learning. Choose a starting format from the subject and intended performance. Let the learner switch anytime. Work with an existing project only within granted access and distinguish learning from producing a deliverable.

**Trade-off.** Projects offer authentic constraints but can hide prerequisite gaps. Exercises isolate decisions but may miss integration. Alternating both can help at the cost of more planning.

**Acceptance check.** A learner practicing negotiation starts with short replies and switches to an extended simulation. A developer moves from a feature to a targeted exercise. Preserve the goal, attribution and unresolved errors.

*Revisit if one subject is locked to a format or switching creates false evidence.*

## D28

**Keep project assistance explicit** · [v0.6.0](../ROADMAP.md#v060)

Begin in Tutor. Enter Pair for a shared step or Demo for a worked approach only on an explicit learner request. Identify contributions, explain the reasoning and offer a fresh independent check. Treat file edits, execution and creative builds as separate permissions.

**Trade-off.** Taking over can produce a polished deliverable with little learning. Refusing examples entirely can block understanding. Mode changes must preserve who performed each decision.

**Acceptance check.** “I'm stuck” produces one hint. “Pair with me on this test” divides an agreed step. The Mentor's portion earns no independent credit. A request to see a demo does not grant permission to edit the project.

*Revisit if an assisted result is reported as independent, or a request for help triggers tool use beyond its scope.*

## D29

**Adapt to capabilities across hosts** · [v0.3.0](../ROADMAP.md#v030)

Check actual text, context, file, execution, network, rendering and delegation capabilities and permissions. Load minimal relevant material. Preserve the same teaching, evidence and privacy rules across hosts. Offer a compressed handoff when continuity is uncertain.

**Trade-off.** Model names cannot establish current tools, cost or authorization. Capability checks add work, so evaluate only what the next action needs.

**Acceptance check.** Two instances of the same model differ in file access. One saves and verifies a checkpoint under consent. The other supplies the same pending question and help history in chat without claiming a save.

*Revisit when a host change alters a grade, loses a pending task or makes the basic course unusable.*
