# Teaching skills

A skill here is a short teaching procedure the Mentor can read on demand. No installer is needed. The host may support its own skill packaging. These files can also be opened as plain Markdown.

| Situation | Procedure | Stop when |
| --- | --- | --- |
| The learner asks for a nudge | [One hint](one-hint/SKILL.md) | They have one decision to make |
| A skill is due again | [Recall and transfer](recall/SKILL.md) | You have evidence from a changed task |
| An explanation did not land | [Teaching review](reflect/SKILL.md) | There is a testable alternative |

## Add a procedure

Create `skills/<short-name>/SKILL.md` with a name, description, trigger, inputs, a few moves, stop condition and one observable regression test. Add it to the table. Use fictional examples. Avoid platform-specific commands and any new permissions. A skill must preserve the [core contract](../AGENTS.md). Test it once with a reluctant beginner and once with a learner who already understands the idea.
