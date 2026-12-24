<p align="center">
  <img src="assets/banner.png" width="100%" alt="SenPai Academy. Bring your own agent. Build your own university.">
</p>

<p align="center">
  <strong>English</strong> · <a href="README.fa.md">فارسی</a> ·
  <a href="examples/README.md">Sample lessons</a> ·
  <a href="SPEC.md">Specification</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

# SenPai Academy

Turn a goal into a course you can run in your own AI agent. Practice a skill, get one hint at a time and pick up where you stopped, even if you switch agents.

**The tutor is a set of Markdown instructions.** Your agent reads them and teaches in your language. A private folder can hold your learning plan and evidence. The core needs no package install, hosted backend or separate Academy account. Your agent's own costs and data policies still apply.

## Try a lesson in two minutes

Clone the project or [download the ZIP](https://github.com/MatinSenPai/senpai-academy/archive/refs/heads/main.zip) and extract it.

```sh
git clone https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

Open that folder in a workspace agent. Paste this message or replace the goal with your own.

> Read AGENTS.md. I have 15 minutes. I want to ask for prices at a market in Spanish. I can count to a hundred but freeze when I have to speak. Give me one small exercise and wait for my attempt. Ask before saving notes.

The first useful response should give you something to try. If the agent cannot read the files, use the [plain chat instructions](adapters/README.md). If you want to test the flow without starting a personal course, try the [fictional checkpoint](tests/fixtures/course/NEXT.md) in read-only mode.

## What makes a correct answer worth revisiting?

> **Learner** · ¿Cuánto cuestan las manzanas? I used the plural because the last word ends in *s*.
>
> **Mentor** · That question works. Now ask about a single bag of apples, *una bolsa de manzanas*. What controls the verb?

The learner got the first question right for a reason that might fail on the second. The tutor probes the decision, records how much help was needed and returns to it in a different setting.

| Try a worked conversation | Look for |
| --- | --- |
| [Spanish at a market](examples/language.md) | How the teacher changes the next lesson after a misleading success |
| [A poster for a new venue](examples/design.md) | How a solo examiner separates a defensible decision from an unverified claim |
| [Counting late deliveries in Python](examples/programming.md) | How a new agent resumes a debugging exercise without forgetting a hint |

## How a course works

1. **Pick a destination.** Describe something you want to do independently. The Mentor checks a prerequisite and sketches a route with visible milestones. Start with [five course ideas](teaching/SUBJECTS.md) or invent a subject.
2. **Make an attempt.** Ask for a nudge when stuck. The [hint ladder](teaching/PLAYBOOK.md#3-give-the-least-help-that-moves-the-learner-forward) starts with a question. A complete answer requires an explicit request.
3. **Check independence.** A copied answer and an unaided explanation receive different records. An open mistake returns in the next session. Independent successes lengthen the gap between reviews.
4. **Test a new situation.** Every fourth session, try a combined challenge without hints. The teacher also reviews which explanation helped and what to change.
5. **Keep the evidence.** With permission, the Mentor saves a short checkpoint. Say “Pause here” to stop or “Read AGENTS.md and resume my pending task” to continue.

One agent can perform all [seven teaching roles](teaching/ROLES.md). A host with delegation can ask a separate reviewer to evaluate a submission. A solo review stays labeled as such. You can also add a [teaching skill](skills/README.md).

## Keep your course portable

Your local `.academy/` folder holds a plan, a checkpoint and one Markdown record per completed session. Move that folder privately to resume elsewhere. A fresh Git clone will not include it. For chat-only learning, request a text handoff instead.

**Check your host's privacy settings.** Local files can still be read by your agent and sent to its provider. Git ignore rules are a convenience, not access control. Read [privacy and storage](PRIVACY.md) before sharing a workspace.

## Explore the project

| Task | Start here |
| --- | --- |
| Configure a host or switch agents | [Host recipes](adapters/README.md) |
| Understand the decisions and file format | [SPEC.md](SPEC.md) and [the playbook](teaching/PLAYBOOK.md) |
| Look at upcoming reviews | [Optional local inspector](tools/README.md) |
| Test a host's actual tutoring behavior | [Manual acceptance suite](tests/acceptance.md) |
| Report a problem or improve a lesson | [Contributing](CONTRIBUTING.md) and [security](SECURITY.md) |

**Current scope · 0.1.** A Markdown protocol, sample lessons and optional checks. Behavior depends on your host and model. The automated checks validate records and repository structure. Independent evaluations across all named hosts are still pending.

## License

SenPai Academy is licensed under the [Apache License 2.0](LICENSE) (SPDX `Apache-2.0`). This covers the code, agent instructions, teaching materials, examples, documentation and artwork in this repository.

<p align="center"><img src="assets/logo.png" width="104" alt="An open book bound in chains with a red bookmark"></p>
