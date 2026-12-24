<p align="center">
  <img src="assets/banner.png" width="100%" alt="SenPai Academy · Agent native · Obsidian compatible">
</p>

<p align="center">
  <strong>English</strong> · <a href="README.fa.md">فارسی</a> ·
  <a href="examples/obsidian/Home.md">Explore the vault</a> ·
  <a href="OBSIDIAN.md">Obsidian setup</a> ·
  <a href="SPEC.md">Protocol</a>
</p>

# SenPai Academy

**Bring your own agent. Build your own university.**

Learn Japanese at breakfast, debug Rust after work and pick up a design exercise over the weekend. Your AI tutor remembers where you paused in each course through Markdown notes you control.

**Agent native · Obsidian compatible · No required plugins or packages**

## Start with one question

[Download the ZIP](https://github.com/MatinSenPai/senpai-academy/archive/refs/heads/main.zip) and extract it, or clone the project.

```sh
git clone https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

Open your agent in that folder. If you already have OpenCode, run `opencode`. Use `/models` to select an available model. Paste this prompt or change the goal.

> Read AGENTS.md. I have 15 minutes. Teach me Japanese for a trip. Give me a station scenario and wait for my answer. Keep my lessons in Academy/Courses/japanese and update my Obsidian index.

A first exercise might be **券売機は駅＿あります。** Which particle fits, に or で? What does the verb tell you? [See the lesson](examples/obsidian/Courses/japanese/sessions/0001.md#reflection) after you try.

## One vault, four subjects

Open the **Academy** folder with **Open folder as vault** in Obsidian. Start at **Home**. Each course has its own lesson history, open questions, hint levels and review schedule. The agent and Obsidian use the same files.

| Explore the [sample vault](examples/obsidian/Home.md) | Open a lesson | Try a next step |
| --- | --- | --- |
| [日本語 · Japanese](examples/obsidian/Courses/japanese/Overview.md) | [Two particles, one library](examples/obsidian/Courses/japanese/sessions/0002.md#reflection) | Describe an action in a new place |
| [Design](examples/obsidian/Courses/design/Overview.md) | [Group text with space](examples/obsidian/Courses/design/sessions/0001.md#reflection) | Fit a longer title |
| [Rust](examples/obsidian/Courses/rust/Overview.md) | [Borrow a title](examples/obsidian/Courses/rust/sessions/0001.md#reflection) | [Resume the paused prediction](examples/obsidian/Courses/rust/NEXT.md) |
| [Français · French](examples/obsidian/Courses/french/Overview.md) | [A change of plans](examples/obsidian/Courses/french/sessions/0001.md#reflection) | Change the meeting point |

These five lessons are fictional. [Open a copy of the demo](OBSIDIAN.md#try-it-before-taking-a-lesson) before starting your own course. You can also stay in your editor or [use plain chat](adapters/README.md).

## One hint at a time

<img src="assets/lesson-loop.svg" width="100%" alt="A learner compares a third and a quarter. Equal-size diagrams help them revise their guess. The tutor saves the lesson for review.">

The Mentor waits for your attempt. Ask for a nudge and the first hint is a question. Request a full answer and the next independent check uses a fresh task. A correct answer after coaching counts as assisted practice.

- **Pause and resume.** “Save my attempt. Next time, pick up at the last question.” The next agent can read which clues you already used.
- **Switch subjects.** “Add French as a separate course.” The Japanese lesson stays exactly where you left it.
- **Review what matters.** Open errors return next session. Independent successes space out later reviews. Every fourth session brings a combined challenge.
- **Change the teaching.** Each participating teacher records one thing to try differently. The next lesson tests whether it helped.

One agent can cover [seven roles](teaching/ROLES.md). A host with delegation can involve a separate reviewer. Solo reviews stay labeled. See [three conversations](examples/README.md) or start from [five course ideas](teaching/SUBJECTS.md).

## Keep your learning history

With permission, the Mentor saves plain text under `Academy/`. To move between hosts, pause and privately copy that folder. A fresh clone omits it. Already using `.academy/`? [Keep it or import a copy](OBSIDIAN.md#already-using-version-01).

> [!IMPORTANT]
> Keep personal notes outside the public examples. Git ignore rules do not provide access control. Your agent may send content to its provider. [Read about privacy](PRIVACY.md).

<details>
<summary><strong>Under the hood · protocol 0.2</strong></summary>

The [entry point](AGENTS.md) and [playbook](teaching/PLAYBOOK.md) work as Markdown. An optional [Python inspector](tools/README.md) checks record structure and review dates. The vault helper builds indexes and protects manual edits. No Academy account or background service is needed. Your agent's own costs, features and data policies still apply.

[Host recipes](adapters/README.md) · [Teaching skills](skills/README.md) · [Acceptance tests](tests/acceptance.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

</details>

## License

SenPai Academy uses the [Apache License 2.0](LICENSE). Third-party trademarks belong to their owners. SenPai Academy is an independent project.

<p align="center"><img src="assets/logo.png" width="90" alt="SenPai brush mark"></p>
