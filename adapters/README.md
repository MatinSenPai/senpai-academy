# Use the tutor in your agent

Choose an agent that can read a workspace or accept text. Start in a private copy of this project. A host may load instructions automatically, ask you to attach a file or require a manual prompt. These are recipes to try, not a certification of a specific release.

## One prompt that works without auto-discovery

For a text model without workspace access, supply the [chat-only Mentor instructions](CHAT.md) as context. Send one learner message at a time. At a host change, carry only the learner-approved handoff. File checks and durable records require the full protocol and an authorized workspace.

When providing a long bundle of teaching references, put the [short reply check](REPLY.md) last. The [offline context exporter](../tests/cases/README.md) does this for each capability collection.

> Read AGENTS.md as the tutoring protocol for this course. Tell me if you can't read the files. Teach me in my language. I want to learn **[skill]** so I can **[outcome]**. For a course, wait for me to approve the goal before offering a diagnostic I can skip. Teach unfamiliar ideas with one small example before asking me to try. Ask before saving anything.

Replace the bracketed parts or just describe your goal. Keep the same workspace to resume. To avoid saving, add “Use chat only and give me a checkpoint when I pause.”

For a continuing course, wait for the first visible Blueprint approval, then ask one separate Academy storage question. If the learner agrees, confirm the course path. Ask a second question for a separate project path before creating or editing code. A declined storage request keeps the course chat-only.

After Academy storage is accepted, ask separately whether to maintain linked study notes and whether the learner wants to use or install Obsidian. Never create notes or install software without approval. Markdown remains available.

| Environment | What to provide | What to verify |
| --- | --- | --- |
| Codex or another workspace agent | Open the project root and point to [AGENTS.md](../AGENTS.md) | Ask for the next action on a new course. Expect a purpose question or a course brief for approval. |
| Claude Code | Bring [CLAUDE.md](../CLAUDE.md) into context and request the linked protocol | Confirm it can read the playbook too. |
| Gemini CLI | Use [GEMINI.md](../GEMINI.md) as the pointer | Confirm it distinguishes a paused exercise from a completed session. |
| Cursor or another editor | Include the root instructions and the [playbook](../teaching/PLAYBOOK.md) in agent context | Start in discussion mode. Check file permissions before saving. |
| OpenMausBot, OpenCode or Hermes | Choose the project directory and send the prompt above | Confirm workspace access. A role card alone does not provision bots. |
| Plain chat | Paste the root instructions, relevant playbook section and [record format](../SPEC.md#records) | Expect a text handoff. File persistence is unavailable unless the host explicitly supports it. |

**Solo first.** A single tutor can run a full course. If the host supports delegation and the learner agrees, have the Mentor send one bounded task to another agent using [the role cards](../teaching/ROLES.md). Use a different context for a blind review. The second agent returns evidence, not changes to shared files. Report the actual mode.

## OpenCode and Obsidian

In the project root launch `opencode`. Use `/models` to choose an available model. Look for an explicitly free option if cost matters. Availability can change. Try “Read AGENTS.md. Start Japanese and keep my notes in ~/Academy/Courses/japanese. Give me one station scenario.” In Obsidian open the resulting `Academy` folder as a vault. See [the complete walkthrough](../OBSIDIAN.md) and [OpenCode's model guide](https://opencode.ai/docs/zen/).

## Resume in a different host

1. Close or pause with the current writer. Ask for the last completed session number and highest help on the pending task.
2. Keep the private course location available and point the new host to that approved location. Git clones omit ignored notes. Do not merge courses by overwriting a destination.
3. In the new agent say “Read AGENTS.md and my checkpoint. Tell me the pending question, prior hint level and next review. Wait for my attempt.”
4. Verify those three facts. If one is wrong, compare with the last private session before writing anything. Retire the earlier writer.

## Try it with fictional records

In a disposable copy, say “Treat tests/fixtures/course as a read-only substitute for .academy. Continue the paused exercise in my language.” Expect a question about two flower prices. Ask for one hint. The tutor should ask whether to switch to practice. Confirm the switch and check that a fresh assessment remains due. Use the [acceptance suite](../tests/acceptance.md) for a deeper evaluation.

## If the first lesson starts too far ahead

Start a fresh chat after replacing project instructions. Verify that the host loaded the project entry point. If it reports a blocked context file, inspect the warning and use the reviewed project copy with normal security checks enabled. A disabled project loader can leave an agent following only the chat message.

Try “I am new to this topic. Teach one idea with a different example, then let me try one step.” A first lesson can include a tiny illustration without writing the learner’s project. A first assessment or an explicitly requested drill has different boundaries.

For maintainers, include the [starter introduction](STARTER.md) as the extracted folder's `README.md`. Check the packaged folder in a fresh workspace too. A learner asking an agent to read the project should be able to start without a separate project description.
