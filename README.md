<p align="center">
  <img src="assets/banner.png" width="100%" alt="SenPai Academy · Obsidian compatible">
</p>

<p align="center">
  <strong>English</strong> · <a href="README.fa.md">فارسی</a> &nbsp; / &nbsp;
  <a href="#start">Quick start</a> ·
  <a href="https://matinsenpai.github.io/senpai-academy/">Watch</a> ·
  <a href="examples/obsidian/Home.md">Sample courses</a> ·
  <a href="OBSIDIAN.md">Obsidian</a> ·
  <a href="SPEC.md">Protocol</a>
</p>

<h1 align="center">Bring your own agent. Build your own university.</h1>

**Learn anything with your own AI agent.** Ask for a short exercise, try it and take a hint if you need one. SenPai Academy keeps each course in its own Markdown folder so you can switch agents and pick up where you left off.

<p align="center">
  <strong><a href="examples/obsidian/Courses/rust/Overview.md">Rust</a> &nbsp; · &nbsp; <a href="examples/obsidian/Courses/design/Overview.md">Design</a> &nbsp; · &nbsp; <a href="examples/obsidian/Courses/japanese/Overview.md">Japanese</a> &nbsp; · &nbsp; <a href="examples/obsidian/Courses/french/Overview.md">French</a></strong>
</p>

<p align="center">
  <a href="https://matinsenpai.github.io/senpai-academy/">
    <picture>
      <source type="image/webp" srcset="assets/paper-wave.webp">
      <img src="assets/preview.gif" width="736" alt="The complete Paper Wave film with Japanese, design, Rust, seven teaching roles, a handoff between agents and a review in Obsidian.">
    </picture>
  </a>
</p>
<p align="center">
  <a href="https://matinsenpai.github.io/senpai-academy/"><strong>▶ Play with sound · 29.5 s</strong></a> &nbsp; · &nbsp;
  <a href="assets/SenPai-Academy-Paper-Wave-v2.mp4">Original MP4 in this repository</a> &nbsp; · &nbsp;
  <a href="https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Paper-Wave-v2.mp4">Download 1080p</a> &nbsp; · &nbsp;
  <a href="https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Obsidian-Demo.zip">Try the Obsidian vault</a>
</p>

<a id="start"></a>

## Start a lesson

1. [Download the project](https://github.com/MatinSenPai/senpai-academy/archive/refs/heads/main.zip) and unzip it, or use Git.
2. Open that folder in **Claude Code**, **OpenCode**, **Hermes**, **OpenMausBot** or another agent that can read Markdown. [Find your setup](adapters/README.md).
3. Copy a prompt below. Change the goal, language and time to fit your day.

<details>
<summary>Clone with Git and start OpenCode</summary>

```sh
git clone --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
opencode
```

The last command needs OpenCode installed. Use `/models` to choose an available model. Look for a free option if cost matters. Academy itself needs no account or plugins.

</details>

**One example · Japanese for a trip**

```text
Read AGENTS.md. I have 15 minutes. Teach me Japanese for a trip.
Give me a station scenario and wait for my answer.
Save my lessons in Academy/Courses/japanese and update the Obsidian index.
```

<details>
<summary><strong>Pick a different subject</strong> · Rust, design, French or your own goal</summary>

**Rust** · Predict what happens before running the code.

```text
Read AGENTS.md. Teach me Rust ownership in 10 minutes.
Show me a tiny function and let me predict whether the caller can still print a string.
Ask why before giving a hint. Keep this course in Academy/Courses/rust.
```

**Design** · Make the information on a poster easier to scan.

```text
Read AGENTS.md. Teach me visual hierarchy through a workshop poster.
Give me a title, time and venue. Let me group them with spacing alone.
Review my choices and save this course in Academy/Courses/design.
```

**French** · Change a plan in a text message.

```text
Read AGENTS.md. Suggest a meeting place in French and wait for my reply.
Ask me to suggest a different place. Give one hint if I get stuck.
Save this course separately in Academy/Courses/french.
```

**Any subject** · Replace the brackets. Keep the first lesson in chat.

```text
Read AGENTS.md. I want to learn [skill] so I can [specific outcome].
Teach me in [language]. I have [minutes] today.
Give me one small task and wait. Ask before saving anything.
```

</details>

## Try a lesson right here

You want to tell a friend where the ticket machine is. Which particle fits, **に** or **で**?

### 券売機は駅＿あります。

<details>
<summary>Give me one hint</summary>

Look at **あります**. Are you saying where something exists or where someone performs an action?

</details>

<details>
<summary>Check my reasoning</summary>

**券売機は駅にあります。** The ticket machine is at the station. In this pattern, **に** marks where something exists. In **駅で切符を買います**, you buy a ticket at the station. Here **で** marks where the action happens.

Try it again with [a map at the library](examples/obsidian/Courses/japanese/sessions/0002.md#reflection). If you needed the hint, the first answer counts as assisted practice.

</details>

## One vault, four subjects

Open the **Academy** folder with **Open folder as vault** in Obsidian. Start at **Home**. Each course has its own lesson history, open questions, hint levels and review schedule. The agent and Obsidian use the same files.

| Explore the [sample vault](examples/obsidian/Home.md) | Open a lesson | Try a next step |
| --- | --- | --- |
| [日本語 · Japanese](examples/obsidian/Courses/japanese/Overview.md) | [Two particles, one library](examples/obsidian/Courses/japanese/sessions/0002.md#reflection) | Describe an action in a new place |
| [Design](examples/obsidian/Courses/design/Overview.md) | [Group text with space](examples/obsidian/Courses/design/sessions/0001.md#reflection) | Fit a longer title |
| [Rust](examples/obsidian/Courses/rust/Overview.md) | [Borrow a title](examples/obsidian/Courses/rust/sessions/0001.md#reflection) | [Resume the paused prediction](examples/obsidian/Courses/rust/NEXT.md) |
| [Français · French](examples/obsidian/Courses/french/Overview.md) | [A change of plans](examples/obsidian/Courses/french/sessions/0001.md#reflection) | Change the meeting point |

[Download the sample vault](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Obsidian-Demo.zip), extract it and open the included `Academy` folder in Obsidian. The [five fictional lessons](examples/obsidian/Home.md) are ready to explore. Keep this copy separate from your own notes. You can also [study in plain chat](adapters/README.md).

## One hint at a time

<img src="assets/lesson-loop.svg" width="100%" alt="A learner compares a third and a quarter. Equal-size diagrams help them revise their guess. The tutor saves the lesson for review.">

The Mentor waits for your attempt. Ask for a nudge and the first hint is a question. Request a full answer and the next independent check uses a fresh task. A correct answer after coaching counts as assisted practice.

- **Pause and resume.** “Save my attempt. Next time, pick up at the last question.” The next agent can read which clues you already used.
- **Switch subjects.** “Add French as a separate course.” The Japanese lesson stays exactly where you left it.
- **Review what matters.** Open errors return next session. Independent successes space out later reviews. Every fourth session brings a combined challenge.
- **Change the teaching.** Each participating teacher records one thing to try differently. The next lesson tests whether it helped.

One agent can cover [seven roles](teaching/ROLES.md). A host with delegation can involve a separate reviewer. Solo reviews stay labeled. See [three conversations](examples/README.md) or start from [five course ideas](teaching/SUBJECTS.md).

## Switch agents mid-exercise

Pause in the first agent. Open the **same project folder** in the next one and try this with your Rust course.

```text
Read AGENTS.md and my Rust checkpoint. What question was I answering?
Tell me which hints I used and what is due for review. Wait for my attempt.
```

[Plan](examples/obsidian/Courses/rust/PROFILE.md) · [Completed lesson](examples/obsidian/Courses/rust/sessions/0001.md) · [Paused exercise](examples/obsidian/Courses/rust/NEXT.md) · [Review queue](examples/obsidian/Courses/rust/Overview.md#review)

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

---

<p align="center">
  <img src="assets/logo.png" width="74" alt="Matin SenPai"><br>
  <strong>Matin SenPai · 先輩</strong><br>
  <a href="https://matinsenpai.com/">Website</a> ·
  <a href="https://www.youtube.com/@Matin_SenPai">YouTube</a> ·
  <a href="https://t.me/MatinSenPaii">Telegram</a> ·
  <a href="https://www.instagram.com/matinsenpai">Instagram</a> ·
  <a href="https://x.com/MatinSenPai">X</a> ·
  <a href="https://linktr.ee/matinsenpai">Linktree</a><br>
  <a href="mailto:senpaimatin@gmail.com">senpaimatin@gmail.com</a>
</p>
