# Memory, faculty and platform boundaries

[Design 0.1.0-draft.3](../README.md) · Review draft · [All decisions](README.md) · [System boundaries](../ARCHITECTURE.md)

## D13

**Make teaching memory inspectable** · [v0.7.0](../ROADMAP.md#v070)

Keep a separate course context and observations per teacher. Record the observation, tentative cause, adjustment, next experiment and later result. Share only explicitly approved, useful preferences or hypotheses across courses. Learners can inspect, correct, restrict and delete them.

**Trade-off.** Starting over wastes evidence. A single invisible learner profile can spread false assumptions and private errors. Small, testable observations require regular pruning. Adaptation means changing teaching decisions without training a model.

**Acceptance check.** A visual comparison helps in algebra. The learner approves reuse of that preference in physics, edits it and later removes it. No algebra grade, error or pending exercise appears in physics.

*Revisit if a hypothesis persists after disconfirmation or a learner cannot account for a recommendation.*

## D14

**Coordinate real faculty with consent** · [v0.9.0](../ROADMAP.md#v090)

Support Solo, Smart Multi-Agent and Full Faculty. Prefer Smart Multi-Agent when useful, authorized and available. Otherwise teach Solo. Offer direct specialist conversation. One Mentor owns the record and decision trail. Distinguish an assumed role from a real separate reviewer.

**Trade-off.** One teacher is portable. Multiple perspectives may expose blind spots but add cost, data exposure and disagreement. Full Faculty is a deliberate choice. Limit each participant to a stated purpose.

**Acceptance check.** A learner requests an examiner in a single-agent host. Disclose the role-play and label the result solo. With consent and a real second reviewer, disclose the recipient and record the actual review.

*Revisit if a role cannot justify its contribution, causes conflicting writes or increases disclosure without improving feedback.*

## D15

**Separate completion from verified mastery** · [v0.9.0](../ROADMAP.md#v090)

Offer a final independent performance matched to the approved goal. Require a passing evaluation to claim mastery. Permit finishing without taking or passing it. Offer an evidence report, skill map, portfolio, personal non-official certificate, suggested next path and optional Maintenance Mode.

**Trade-off.** Mandatory graduation can trap someone who has achieved a personal goal. A completion badge can overstate competence. Distinct outcomes require honest wording on every artifact.

**Acceptance check.** A learner skips a final oral defense. The report says “Study complete, mastery unverified”. A later independent defense that meets the agreed criteria supports a bounded mastery claim. No formal credential is implied.

*Revisit if a routine exam, attendance or assisted project can silently substitute for the final demonstration.*

## D16

**Number the core skills and route by state** · [v0.3.0](../ROADMAP.md#v030)

Give the main journey stable numbers 00 through 10. Let the Mentor select the relevant stage from intent, current work, due checks and consent. Keep supporting procedures unnumbered and load only the procedure needed.

**Trade-off.** A flat list hides the journey. A rigid sequence forces returning learners to repeat setup. Stable numbering aids maintainers but can look like compulsory steps.

**Acceptance check.** A returning learner resumes a paused assessment directly. A request for one hint calls a supporting procedure. Neither path restarts Discovery. A contributor can locate the owning stage in the index.

*Revisit if stages duplicate decisions, all cards must load at once or numbering begins to control learner progression.*

## D17

**Keep setup optional** · [v0.3.0](../ROADMAP.md#v030)

Teach using plain Markdown in a compatible host. Optional standard-library Python helpers may validate records, calculate schedules, inspect health, refresh views and support backups. Offer to install Python if missing and useful. Wait for authorization and continue manually on refusal or failure.

**Trade-off.** A mandatory runtime would exclude restricted hosts. Purely manual bookkeeping is error-prone. Optional helpers need matching worked examples so the two paths remain comparable.

**Acceptance check.** On a machine without Python, decline installation and complete a lesson and handoff. Repeat after an installation failure. Given identical evidence, a manual and helper-assisted review calculation agree.

*Revisit if any required lesson path needs a package manager, network, paid service or mandatory runtime.*

## D18

**Keep private study outside the engine** · [v0.7.0](../ROADMAP.md#v070)

Default new saved work to a private location outside the repository. Accept a custom path or a dedicated child of an existing Obsidian vault. Keep legacy locations working. Offer explicit backup, copy, verification, import, export and recovery. Use an in-repository fallback only by choice.

**Trade-off.** Keeping notes beside engine files simplifies setup but complicates upgrades and publication. External workspaces can be unavailable to a restricted host. A chat handoff preserves continuity in that case.

**Acceptance check.** An engine update leaves an existing vault untouched. A requested migration preserves the original and verifies open work. A denied external path triggers a choice or chat fallback without a silent local write.

*Revisit when a supported host cannot safely identify one active course or a migration cannot preserve its pending evidence.*

## D19

**Make autonomy granular and revocable** · [v0.3.0](../ROADMAP.md#v030)

Offer Strict, Balanced and Autonomous presets, with Balanced as the default. Let learners change permissions per action. A scoped save grant can cover routine updates. Preserve explicit decisions for sensitive actions under every preset.

**Trade-off.** Confirming every routine change can break lesson flow. A blanket grant can surprise learners. Explaining effective scope is the cost of supporting overrides.

**Acceptance check.** A learner allows routine checkpoints but denies note edits. A pause saves the checkpoint alone. Revocation stops future writes. Autonomous never bypasses a specific consent requirement such as D26 or D33.

*Revisit if learners cannot predict what will be read, written, executed, shared or charged.*
