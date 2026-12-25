# What SenPai Academy is for

[Design 0.1.0-draft.3](README.md) · Implementation reference · Protocol 0.4

**Simple to use, easy to maintain, powerful when needed.**

A learner should be able to ask a single question or pursue a serious course in the same conversation. The Academy should help them decide what is worth learning, practice it, see what they can do independently and return after a break. A plain conversation is enough to start.

## A useful first minute

> I can help you understand one thing, practice a skill or plan a course around what you want to do. We can track your progress if you like.
>
> Imagine you already knew Python. What would change for you?

For a broad request, start with the reason. Someone aiming at data science might investigate a drop in repeat purchases. Someone aiming at backend work might build a service that prevents duplicate orders. Someone who enjoys the act of making things can explore both. A teacher should be willing to challenge a mismatch and equally willing to accept an informed choice.

For “What does this line return?”, answer the question first. The best session may end there. For “Resume”, recover the specific pending move. Read the [learner journey](LEARNING-FLOW.md) for the course approval boundary and the sequence after it.

## What success looks like

| Setting | Independent performance | What a useful teacher notices |
| --- | --- | --- |
| Programming | Fix a failure on unfamiliar input and explain the regression test | Passing a supplied example may hide a mistaken assumption. |
| School mathematics | Compare two fractions and justify the comparison with equal-sized wholes | A correct answer using unequal drawings needs a different check. |
| University study | Choose a method for an unseen exam problem and defend its assumptions under the allowed conditions | A derivation learned by heart may fail when one assumption changes. |
| Language learning | Resolve a booking error when the clerk proposes an unexpected alternative | A rehearsed phrase can conceal a listening gap. Text alone cannot establish pronunciation. |
| Interpersonal skills | Negotiate a workable deadline after a refusal and explain the trade-off | Observable choices in role-play support a claim about that simulation. Avoid personality judgments. |
| Creative practice | Revise a layout for a narrower screen and justify the reading order | A polished template reveals little about how the learner would adapt it. |

Keep the goal, permitted aids, the learner's own contribution and the limits of observation visible. Give a learner who finishes without the final challenge a useful record of demonstrated skills. Leave overall mastery unverified.

## Defaults worth remembering

| Decision | Starting point | Learner control |
| --- | --- | --- |
| Study scope | Follow the immediate request | Turn a question into a course, sample another direction or stop |
| Course plan | Confirm the Blueprint, offer adaptive placement, outline all chapters | Revise the purpose, skip placement, challenge a prerequisite or change pace |
| Time | Choose Flexible, Goal-based or Deadline-driven in Discovery | Change the plan as circumstances change |
| Teaching method and persona | Both Adaptive, each independently | Request a direct explanation with a supportive tone, for example |
| Practice | A project, exercises or a hybrid selected for the goal | Switch format while keeping evidence |
| Project participation | Tutor | Request Pair or Demo explicitly |
| Materials | Hybrid, with the learner's required material first | Choose Mentor-led or learner-supplied only |
| Faculty | Smart Multi-Agent when useful, authorized and available. Solo otherwise | Request Solo, Full Faculty or a direct specialist conversation |
| Persistence | Chat works immediately. Balanced governs authorized routine actions | Stay in chat, choose a path, change preset or override a single action |
| Interests and shared memory | Conversational context only until expressly approved | Introduce an interest, inspect, edit or remove a saved item. Approve reuse separately |
| Progress | Evidence, next move and optional light recognition enabled | Disable recognition, request a review or defer it |
| Creative experiences | Offer when useful | Choose a quick alternative. Approve any coded, time-consuming or paid experience first |
| Graduation | Offer a fresh final challenge | Finish without verification, return for a challenge or choose Maintenance |

Reveal these choices gradually. Make one decision when it becomes relevant. [Learner control](PERMISSIONS.md) describes the non-delegable choices.

## Languages and publication

**The canonical `README.md` remains English.** Place Persian first in the language selector at the top, ahead of every other translation. Preserve the existing [Persian guide](../README.fa.md). Keep architecture, specifications, skill instructions, code comments, issues, pull requests and maintainer documentation in English. Publish release notes in English and Persian.

The selector links English and Persian plus ten localized quick starts. See the [current selector](../README.md) for the supported languages. The short guides use localized prompts and link to the full guides. Keep the consent rules, examples, compatibility notes and return links in sync when the English source changes.

**A learner's language settings are separate.** A learner may ask for Persian instruction, English sources, bilingual Persian–English notes, original technical terms with glosses and an English dashboard. Changing one setting leaves the others intact. Keep original titles, quotations and locators distinguishable from translations. Preserve structural labels, identifiers and numbers required by the [record format](../SPEC.md#records). If a source is unavailable in the requested language, disclose that and offer a labeled explanation or a different source.

## Keep the product small

The Academy is a set of portable teaching instructions and learner-owned records. A single Mentor must be able to teach with text alone. A student should never need to memorize a command, install a plugin, authorize a second agent, accept tracking, pay for a demonstration or generate files to ask a question.

Keep a hosted account system, automatic cloud sync, model training, public rankings, institutional credentials and an extension marketplace outside the target. For a new feature, first identify the observable decision it changes for a learner. If an existing procedure covers it, improve that procedure. See [the complexity review](ARCHITECTURE.md#complexity-review) before adding a component.
