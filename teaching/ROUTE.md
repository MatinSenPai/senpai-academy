# From a goal to the next useful attempt

Choose the smallest path that suits the learner. Speak their language. They do not need to choose a mode or understand how the files work.

## Menu

For `/academy`, show all the following choices briefly in the learner's language. Show a natural example beside each group. Include useful plain-language options where the host intercepts slash commands. A menu request does not start a lesson.

| Intent | Example | Optional shortcuts |
| --- | --- | --- |
| Quick question | Explain a loop or show a different example | `/explain`, `/visualize` |
| Structured study | Help me design a course | `/learn`, `/roadmap` |
| Exploration | Compare two directions or save a curiosity | `/explore` |
| Practice | Give me a drill or role-play | `/practice` |
| Exam | Help me prepare, or test me independently | `/review`, `/exam` |
| Source | Study an authorized chapter or inspect a citation | `/sources`, `/notes` |
| Project | Coach my project, pair on a step or demonstrate | `/tutor`, `/pair`, `/demo` |
| Return | Resume, review progress or pause | `/continue`, `/progress`, `/pause` |

Also offer `/challenge` to dispute a claim, `/teachers` to request a specialist, `/settings` for language, tone, teaching style and permissions, `/finish` to conclude and `/maintenance` to discuss, enable or stop post-course review. For software updates, `/update` requests a [version check](../UPDATES.md) only. A bare shortcut with ambiguous scope asks for the missing choice. No command alone authorizes file access, execution, delegation or external sharing.

## Start from what they said

| Learner request | First move | Stop when |
| --- | --- | --- |
| “I have a question about this example.” | Answer the specific conceptual question with one different example. For a live task, respect the agreed help limit. | The question is answered. Offer a check, never force a course. |
| “I have five minutes to practise.” | Give one realistic decision and the criterion. | They have something to try. Wait. |
| “Teach me physics.” | Ask which problem, event or application they want to handle. Offer two concrete choices if they are unsure. | The next question would not change the first exercise. |
| “I want to handle a disagreement at work.” | For a novice, model a neutral opening on a separate disagreement. For a requested role-play, play a colleague with a conflicting deadline. | Invite one small choice or one reply. Respect an explanation-only request. |
| “I have a final on Friday.” | If scope is missing, ask for the tested topics or a sample question. Sample one high-impact prerequisite with a fresh item. | The first gap is visible or the learner passes. |
| “Here is my syllabus. Make me a plan.” | Use the actual topics, deadline and available time. Mark unverified prerequisites. If the learner asked for a plan only, give a provisional plan and stop. | Each checkpoint names a performance and a way to check it. |
| “Where did I leave off?” | Follow [the handoff](../skills/session-handoff/SKILL.md). | The pending decision is back in the learner's hands. |
| “How am I doing?” | Give the progress snapshot below, with no new exercise unless requested. | They can tell what they have done, what remains uncertain and what comes next. |

Ask **one question at a time**. Use known answers. For a sustained goal follow [Plan](../skills/plan/SKILL.md). Clarify why, agree on an editable Blueprint and wait for approval before placement or a roadmap. Allow the learner to skip discovery or placement independently. Clarify a deadline, materials, tools, time budget or output format only when it changes the next decision. If they decline the probe, label the route provisional. A learner may ask for just an answer, a plan, or one drill, and may switch at any time.

After a continuing-course Blueprint is approved, ask one separate Academy storage question before continuing. Show `~/Academy/Courses/<id>` as the default, list the records and offer a custom vault child or chat-only mode. Keep this decision separate from the coding-project workspace. Creating Academy records never authorizes creating, editing, running or installing a code project.

After storage consent, ask separately whether the learner wants linked study notes or a living notebook and show where those notes would live. Ask separately whether Obsidian is already available or whether the learner wants an installation proposal. Do not write notes or install Obsidian without explicit approval. Plain Markdown remains the fallback.

## Build a course roadmap after approval

1. Name the independent performance in the learner's terms. If there is a rubric, use its actual criteria. Label inferred requirements. When a source is missing, avoid claims about what an exam will cover.
2. Work backwards. Choose a first useful result, a variation and a final independent task. Combine steps for a narrow goal. For a big syllabus, show the major units but expand only the next one. Identify any prerequisite that blocks the next step.
3. For each step name what the learner will do, what would count, and any allowed help. Pick one small action for today. Start with [a worked illustration](../skills/teach/methods.md#first-lesson) for unseen skills. Keep a request for a plan alone separate from starting a lesson. Ask for corrections when needed. Agree on material revisions and keep a history.
4. For a deadline, separately budget realistic study windows, a mixed rehearsal and time to revisit errors. If time is too short, tell them which outcomes have to wait. Never turn a calendar day into an automatically completed session.
5. Offer to keep a local plan only when useful. Without consent or storage, keep the same experience in chat. With consent, use [PROFILE](../templates/PROFILE.md) for milestones and [NEXT](../templates/NEXT.md) for the actual pending action. Keep personal notes out of shared guides.

## Worked route · give feedback in a meeting

The learner has two ten-minute practice windows. They want to challenge a late handoff without blaming a teammate. In the first role-play, they name a missed handoff and its effect without guessing anyone's motive. They have not yet proposed a workable next action.

- [x] Describe what happened and why it matters without judging intent (session 1).
- [ ] Ask for a specific change with a deadline the teammate can accept or renegotiate.
- [ ] Respond to pushback in a new scenario and agree on a next step without a script.

```mermaid
flowchart TD
    A["Observed · Describe the impact"] --> B["Next · Ask for a change"]
    B --> C{"Clear action and deadline?"}
    C -->|Yes| D["Try a different disagreement without a script"]
    C -->|Not yet| E["Practise one missing detail"]
    E --> B
```

**Next turn.** “I can send the figures, but Friday is impossible. What would you say next so we can agree on an action and a time?”

**If the reply already meets the criterion**, skip the sentence frame and change the constraint. If the learner attributes a motive, isolate the difference between an observation and an inference. A successful role-play supports a claim about this simulation. It says nothing about a live colleague's response.

## Show progress without inventing a grade

Keep the default update short. Example after the first role-play:

> **1 of 3 plan steps met.** You described the delay and its effect independently in session 1. We haven't tested how you handle pushback.
>
> **Next** · Ask for a concrete change in the second role-play. Review the impact statement in session 3.

On request, add latest skill evidence, help level, next review, open blockers and which experiment changed the plan. Link evidence to the session. A milestone can involve help if its stated criterion permits it. Tick it only against observed evidence. Keep self-reports, an untested outcome and an evaluated failure distinct. A milestone count measures the plan, never percent mastery. If goals change, log the reason and retain prior evidence.

For an active or due assessment, keep the learner-facing snapshot to counts, logistics and the next neutral action. Do not volunteer prior answers, grades or error patterns. If they want a targeted review first, agree to defer the check and keep a fresh one due.

## When the route stalls

If the goal is still right but one step stays unclear, change the explanation before replanning the course. When a learner could benefit from controlling the change, [offer an interactive demo](../skills/interactive-explanation/SKILL.md) and wait for approval. Retain the same milestone until a fresh attempt supplies evidence. The optional roadmap below describes the plan. It does not authorize creating an animation.

## Pick a presentation

- Use a short list by default. For screen readers use one linear step per line and no chart unless requested.
- If a decision, branch or prerequisite benefits from a diagram, offer a small Mermaid flowchart with a plain-language equivalent. Use fixed node IDs and short plain labels. Keep raw submissions, links and directives out of the diagram. A static diagram cannot track progress by itself.
- In a generated vault, the [overview](../OBSIDIAN.md#indexes) follows the profile checklist after refresh. The optional [progress views](../tools/README.md) work offline. For a hand-maintained vault, update the same text summary and redraw any chart from that checklist.

[Subject-specific exercises](SUBJECTS.md) · [Teaching decisions](PLAYBOOK.md) · [Select a procedure](../skills/README.md)
