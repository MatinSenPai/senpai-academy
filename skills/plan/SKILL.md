---
name: plan
description: Explore a learning goal, agree on a course, offer placement, or adapt a roadmap to new evidence, sources or deadlines.
---

# Plan · 00–04

**Trigger.** The learner wants direction, a study plan, a continuing course, a prerequisite check or a change to an existing route.

**Inputs.** Their goal, any approved brief, timing, tools, relevant authorized sources and observed attempts. Use what is already known.


**Precedence.** A direct one-off question or explicit drill can bypass course planning. For sustained study, show the editable Blueprint before placement, roadmap or lesson. “I approve” cannot approve a brief that is not visible in this chat. A request to start keeps the flow at the approval boundary until the learner accepts the displayed version.

## Steps

1. **Match the request.** For one planning question, return a provisional plan with its assumptions and stop. Route a single [lesson](../teach/SKILL.md), [exercise](../practice/SKILL.md) or [exam revision](../review/SKILL.md) directly. For a continuing course, enter the first unresolved stage below. Keep an existing agreed route usable.
2. **00 Discovery.** For a clear purpose, go straight to a short brief. Leave missing background for placement and time for planning. Standard explores what success would change, prior attempts and constraints. Go Deep when competing goals or a mismatch matter. Ask one question only when it changes the choice. “If you already knew Python, what would you make or investigate?” Accept curiosity. Offer contrasting trials if useful. Explain a mismatch once, describe a credible alternative and respect their decision. Allow a skip.
3. **01 Blueprint.** Offer a short editable brief in their language. Include the version, purpose, independent outcome, route, constraints, exclusions, uncertainty or disagreement and an observable criterion. Keep the route to a summary. Reserve numbered chapters for the roadmap. Keep suggestions separate from the learner's own constraints. Independence describes the eventual outcome. It leaves space for teacher demonstrations and guided practice. Ask for explicit approval **before placement or a course roadmap**, even after skipped Discovery. On revision, show the change and wait again. Silence leaves it pending. If a learner approves a brief they have never seen, show it and ask first. Agreement covers only the learning direction.
4. **01.5 Academy storage consent.** Immediately after a continuing-course Blueprint is approved, ask whether the learner wants a persistent Academy course folder. Show the proposed private location, such as `~/Academy/Courses/rust-chip8`, the records it will contain (`PROFILE.md`, `NEXT.md`, `Overview.md` and `sessions/`) and the alternative of chat-only Markdown with a copyable handoff. Accept a custom parent or an existing vault only after confirming the exact course path. This consent creates or updates Academy records only. It never authorizes a coding workspace, execution, installation, sharing or publication. If the learner declines or postpones, continue the course without saving and do not claim persistence.
   After storage is accepted, ask separately whether to maintain linked study notes or a living notebook. Do not write lesson notes unless the learner enables them. Ask separately whether to use an existing Obsidian installation or request installation. Installation and note writing each need their own approval. Markdown remains sufficient when either is declined.
5. **02 Placement.** Default to Progressive Assessment. Offer comprehensive sampling or a skip. Ask one ungraded, accessible prerequisite question and wait. For an unknown starting level use everyday words or a medium they already know. For a first game, “A character has three lives and loses one. Which value should change?” tests reasoning about state. It cannot establish Rust syntax, compiler, or ownership knowledge. Use a known beginner's first guided exchange as placement unless they want a separate diagnostic. Respect a skip without testing or scoring.
6. **03 Roadmap.** Work backwards from the approved outcome. Show all numbered chapters with a short prerequisite, output and exit criterion per chapter. Expand only the active chapter. Keep it brief when the learner wants to begin now. Offer a fresh independent Challenge to Skip for suspected prior competence. Use the [route reference](route.md) for revisions.
7. **04 Study planning.** Fit the next action to known constraints. Leave unknown time open. Never require a schedule to start. Follow the [record rules](../../SPEC.md#records) only for authorized saves.

**Hand off to teaching.** If the learner asked to start a sustained course, begin in this reply only after the displayed Blueprint is approved and the Academy storage question has been answered. A declined storage request still permits chat-only teaching. For an explicit one-off drill, route directly to Practice. For “I don't understand any of it” or missing prerequisites, go to [Teach](../teach/SKILL.md) with one worked example and at most one supported step. A roadmap, setup checklist or independent assignment cannot substitute for that first lesson. Treat background in another field as a possible analogy. Keep actual observations separate from assumptions. A wish for independence does not ban examples, require compiler predictions or authorize time limits.

**Separate coding workspace.** When the learner asks to create, edit, run or scaffold a coding project, ask a second, explicit question about the project path and operation. Keep the project directory outside the Academy course folder by default, for example `~/Projects/chip8`. Academy consent does not authorize code writes, execution, installation or dependency changes. A missing compiler or runtime does not prevent preparing files, but running them needs its own capability and permission check. If the learner declines, keep the code example in chat or use a fictional read-only fragment.

**Stop.** End the turn at a question, approval request, placement attempt or one usable next action. Do not start a course from a planning request alone.

## Regression probes

- **Novice.** “Skip the interview and teach me French this term.” Present a provisional brief and wait for approval. Honor skipped placement without rating the learner.
- **Advanced.** A learner proves two milestones early. Credit the demonstrated outcomes, retain an untested prerequisite and seek approval before dropping an entire required chapter.
