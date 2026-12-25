# Design changelog

[Design review](README.md) · English design history only

## 0.1.0-draft.3

**24 December 2026** · Local implementation authorized after review of draft.2

- D16 and LF01–48 now map to the [active index](../skills/README.md). [Stage 10](decisions/FLOW.md#maintenance-scope) shares Review and stays opt-in. The maintainer delegated this simplification.
- [Protocol 0.4](../SPEC.md) adopts LF23 for new records. Retain the earlier assessment schedule on older courses. Read [product changes](../CHANGELOG.md) for the change in vault defaults.
- This approval covers the local implementation. Product publication and private migrations remain outside it. Draft.1 and draft.2 survive as review snapshots.

## 0.1.0-draft.2

**24 December 2026** · Architecture review · No implementation approval

- Retain D01–D35 and add a separate [LF01–LF48 register](decisions/FLOW.md). The [overview](OVERVIEW.md) and [consolidation map](SKILL-DESIGN.md#consolidation) propose six main skills and four shared procedures. D16 keeps the eleven stage IDs. Their relationship to files remains open.
- Clarify D20–21 with LF01. The first introduction stays short and `/academy` opens the full menu. LF03–05 specify versioning, progressive placement and material change approvals.
- LF23 replaces an automatic test at the four-session checkpoint in the target design with a decision about need. Keep the 0.3 regression example separately. LF35 retains Academy Native cards with text exchange. LF41–48 refine D15 and D13 with separate graduation, evidence, sharing and transfer decisions.
- Review remains open on the grouping and stage 10 details. Keep draft.1 as an archived snapshot. No live skill, protocol, record or release changes.

## 0.1.0-draft.1

**24 December 2026** · First review snapshot · Awaiting maintainer approval

- Recorded [D01–D35](decisions/README.md) in the order of the design discussion. Each record includes the chosen direction, a trade-off, an observable acceptance check and a reason to revisit it.
- Defined the [learning journey](LEARNING-FLOW.md), [terms](GLOSSARY.md), [product vision](VISION.md), [stage and skill design](SKILL-DESIGN.md), [architecture](ARCHITECTURE.md), [permissions](PERMISSIONS.md) and [migration safeguards](MIGRATIONS.md).
- Proposed a [benchmark](TESTING.md) and [eight product milestones](ROADMAP.md) through v1.0.0.
- Incorporated the later clarification that English remains the root README and Persian leads the language selector. Preserved explicit approval for each coded, costly or time-consuming experience under every preset. Deferred extension infrastructure.
- Recorded the baseline as commit `c0699ce03695968012ca3c907cc2023d707ebb37` plus pre-existing local changes, including the 0.3 protocol draft. The commit alone does not reproduce those local changes. This design revision changes no executable behavior, record format or release status.

## Revision policy

1. Keep decision IDs stable. For a changed decision, record the previous meaning, the replacement, the reason and affected checks. Link a superseding decision when the intent changes. Never reuse a retired ID.
2. Increment the draft number for each review snapshot. Summarize changed IDs and outstanding questions here. Preserve prior reviewed snapshots and keep one editable source tree under `docs/`.
3. Record an explicit maintainer approval, date, scope and remaining exclusions before promoting the reviewed text to design `0.1.0`. Partial approval leaves all other work pending. Do not treat feedback on an example as approval to implement.
4. Version later approved design changes independently of product tags and record markers. Use patch revisions for wording, minor revisions for compatible additions and a major revision for a replaced design contract. Keep release history and data migrations in the corresponding product documents.
