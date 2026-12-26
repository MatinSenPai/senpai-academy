<p align="center">
  <a href="README.fa.md">فارسی</a> · <strong>English</strong> · <a href="docs/i18n/README.ar.md">العربية</a> · <a href="docs/i18n/README.es.md">Español</a> · <a href="docs/i18n/README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="docs/i18n/README.fr.md">Français</a> · <a href="docs/i18n/README.de.md">Deutsch</a> · <a href="docs/i18n/README.tr.md">Türkçe</a> · <a href="docs/i18n/README.zh-CN.md">简体中文</a> · <a href="docs/i18n/README.ja.md">日本語</a> · <a href="docs/i18n/README.ko.md">한국어</a> · <a href="docs/i18n/README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Learn anything with your AI agent.</strong></p>

**Open this repository in your agent** and tell it your goal. Build a Python app, order lunch in French, or study for a physics exam. SenPai Academy gives your agent teaching instructions in Markdown. It plans lessons, checks your work and helps you pick up where you stopped.

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

<p align="center">
  <a href="#start"><strong>Get started</strong></a> · <a href="#uses">Pick a subject</a> · <a href="#lesson">Try a lesson here</a> · <a id="watch" href="https://matinsenpai.github.io/senpai-academy/?v=0.7.0#film">▶ Watch the 58s film</a> · <a href="#notebook">Resume</a> · <a href="#faq">FAQ</a>
</p>

<a href="#start">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/learning-path.still.svg">
    <img src="assets/learning-path.svg" width="100%" alt="Open the repository in one agent, try a task, then track what you can do independently.">
  </picture>
</a>

<a id="start"></a>

## Your first lesson

1. **[Download the starter ZIP](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.0/academy-starter.zip)** and unzip it. The Markdown files are enough to study. For the optional tools and examples, use the Git command below.
2. **Open your agent.** Open the folder containing [AGENTS.md](AGENTS.md) as its workspace. If you use a terminal, start your agent inside that folder. [Setup by agent](adapters/README.md)
3. **Send this message** in the agent's chat. Replace the first sentence with your own goal.

```text
I want to learn Python so I can organize my photos.
Read AGENTS.md and follow it as my tutor. Tell me if you can't open it.
I'm new to Python. Teach one idea with made-up filenames, then let me try one step.
Wait for my attempt. If I get stuck, give me one hint at a time.
Keep this in chat. Don't open my photos or change any files.
```

Expect a short example before your first guided step. If you already know the basics, ask for a drill. **No Academy install, account, API key or Python runtime is required to start.** Your agent still needs its own model access. [Plan a full course](#course) for a longer goal.

<details>
<summary><strong>Using a terminal?</strong> Clone the project once</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

This downloads the latest snapshot. A full clone also downloads old videos from Git history.

Start the agent you already have here. For example, run `opencode` if you have OpenCode installed. Confirm it can read [AGENTS.md](AGENTS.md) and [the playbook](teaching/PLAYBOOK.md) before relying on course features.

</details>

<details>
<summary><strong>Only have a chat window?</strong> Start without downloading anything</summary>

Copy the contents of [CHAT.md](adapters/CHAT.md) into a new conversation. Send the message above without the line about opening AGENTS.md. When you pause, ask for a short text handoff you can paste next time. A chat without file access can't update a notebook on your device.

</details>

<a id="uses"></a>

## What would you like to be able to do?

Pick a prompt below once your agent has read the instructions. You can spend five minutes on one question or build a course around the same goal.

| I want to… | Try saying this |
| --- | --- |
| **Learn programming** | “I can follow a Python tutorial but freeze on an empty file. Give me a tiny project and let me write the first function.” |
| **Speak a language** | “Be a French café owner. Run out of what I order. Let me find another way to ask before you correct me.” |
| **Understand school physics** | “Describe a bike slowing down. I'll sketch a velocity graph. Ask me to explain the slope.” |
| **Prepare for an entrance exam** | “I have 40 minutes. Give me three percentage problems, keep the answers hidden and reserve time to fix my mistakes.” |
| **Study for university** | “I’ll paste an abstract. Ask which claim the data supports and which would need an experiment.” |
| **Work with data** | “Give me two tiny SQL tables. Let me predict how duplicate rows change the result of a join.” |
| **Get better at interviews** | “Ask me about a project that went wrong. Push back once if my answer is vague, then give feedback.” |
| **Design for a small screen** | “Give me a poster brief. I'll group the title, venue and date with spacing alone. Then make the title twice as long.” |
| **Edit a video** | “My rough cut runs 45 seconds. Help me cut it to 30. Make me justify each cut before suggesting yours.” |
| **Have a hard conversation** | “Play a teammate who missed a deadline. Let me ask what happened and agree on a next step without assigning blame.” |

**Something else?** “I want to learn ___ so I can ___. I have ___ minutes. Teach me in ___.” You can also ask to compare two paths. [More starting points](teaching/SUBJECTS.md) · [Prompt library](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#prompts)

<a id="lesson"></a>

## Try a lesson without leaving GitHub

A shop raises a $100 price by 20%, then discounts the new price by 20%. **Is the final price above, below or exactly 100?** Make a prediction before opening the answer.

<details>
<summary>Give me one hint</summary>

What amount is the second 20% taken from?

</details>

<details>
<summary>Check my answer and reasoning</summary>

The new price is 120. The discount takes 24 off that price, so you pay **96**. The increase and the discount use different starting amounts.

If you used the hint, you've practiced with help. Try the next one independently.

</details>

**Now reverse the problem.** A price drops from 100 to 80. What percentage increase would bring it back to 100?

<details>
<summary>Check the second answer</summary>

You need 20 more, starting from 80. That’s **25%**. Multiply 80 by 1.25 to check.

</details>

The page saves nothing. [Try the interactive version](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#demo) or ask your agent for the same kind of exercise in a different subject.

<a id="course"></a>

## From a first question to a full course

“I want to learn Python.” A useful next question is **“What do you want to make with it?”** The answer changes the course.

```mermaid
flowchart TD
    Q{"Python for what?"} --> D["Data analysis"]
    Q --> B["Backend"]
    Q --> A["Automation"]
    D --> D1["Plot a trend"]
    B --> B1["Test an API"]
    A --> A1["Sort photos"]
    style Q fill:#be2017,stroke:#090909,color:#fff
```

For a single question, jump straight in. For a course, first agree on the goal, time and final task. Approve the [course brief](skills/plan/SKILL.md) before the roadmap. Then the tutor asks separately before creating an Academy course folder, maintaining linked study notes, or using and installing Obsidian. A coding-project path is a separate permission. Decline any of these and continue with chat or plain Markdown. Check your level gradually, ask for a full assessment or skip placement. See the whole route up front, with the next chapter shaped by your work.

<details>
<summary><strong>Copy a six-week course request</strong> · Data analysis</summary>

```text
Read AGENTS.md. In six weeks I want to explain a trend in a messy CSV.
I know a few formulas but haven't written code. I have 20 minutes a day.
Check whether I need Python for this goal. Challenge my assumptions.
Ask one question at a time. Wait for my approval before making a roadmap.
Use English sources, teach in Persian and write my notes in English.
Ask before saving anything.
```

You can change pace, depth, language and teaching style separately. The tutor asks before changing your main goal. Save a tempting side topic for later or explore it in chat.

</details>

### Make the tutor work your way

| Say this | What happens next |
| --- | --- |
| “Just point out my first mistake.” | In **Tutor** mode you keep control of the solution. Ask to **Pair** on one step or request a **Demo**. |
| “I still don’t see it.” | The tutor tries a different example. It can offer an [interactive explanation](skills/interactive-explanation/SKILL.md) and waits for permission before building one. |
| “I think you graded that wrong.” | The tutor [checks the question, your work and the criterion](teaching/QUALITY.md), explains any mistake and asks before correcting saved records. |
| “Could I do this without a hint?” | You get a [fresh problem](teaching/TRANSFER.md). After a break you can check what you remember before a recap. |

One agent can cover [all teaching roles](teaching/ROLES.md). Involving another agent requires your permission. [Explore a sample lesson](examples/README.md) · [See the full menu](teaching/ROUTE.md#menu)

Ask “What did I do on my own? Where did I need help? What comes next?” In this [sample progress report](examples/obsidian/Courses/design/Overview.md), the learner grouped information on a poster independently. The next test is a phone layout with a longer title.

<a id="notebook"></a>

## Come back tomorrow, even in another agent

Say **“Pause here. Keep my answer, the hints I used and the next question.”** Choose a text handoff or approve a private folder outside this repository. Open this project in your next agent and give it the handoff or access to that one course. Stop the previous writer first.

```text
Read AGENTS.md and my course checkpoint. What was I trying to solve?
Tell me which hints I already used and what's due for review.
Wait for my answer before showing me the solution.
```

In this [paused Rust exercise](examples/obsidian/Courses/rust/NEXT.md), one session is complete. The learner has predicted what a program will print in session two. They haven't used a hint yet. The next agent should pick up at that prediction.

<details>
<summary><strong>See progress across four sample courses</strong> · Markdown and Obsidian</summary>

| Course | Open a sample | Next step |
| --- | --- | --- |
| [Design](examples/obsidian/Courses/design/Overview.md) | [Group information with spacing](examples/obsidian/Courses/design/sessions/0001.md#reflection) | Adapt the layout to a phone |
| [French](examples/obsidian/Courses/french/Overview.md) | [Change plans](examples/obsidian/Courses/french/sessions/0001.md#reflection) | Suggest another meeting point |
| [Rust](examples/obsidian/Courses/rust/Overview.md) | [Borrow a title](examples/obsidian/Courses/rust/sessions/0001.md#reflection) | Explain who owns the text |
| [Japanese](examples/obsidian/Courses/japanese/Overview.md) | [Two particles, one library](examples/obsidian/Courses/japanese/sessions/0002.md#reflection) | Describe an action in a new place |

[Browse the sample notebook](examples/obsidian/Home.md) or [download the example vault](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Obsidian-Demo.zip). Extract it and open the included `Academy` folder in Obsidian. Start at **Home**. Keep the examples separate from your own notes.

With permission the agent can save courses in `~/Academy/Courses/` or a folder you choose. It asks separately whether to maintain linked notes and whether Obsidian is already available or should be proposed for installation. Each course has its own `PROFILE.md` for the plan, `NEXT.md` for the checkpoint and `sessions/` for lessons. [Obsidian setup](OBSIDIAN.md) · [Older courses](OBSIDIAN.md#already-using-version-01)

</details>

<a id="faq"></a>

## Frequently asked questions

<details>
<summary>Do I need to know how to code? Is there a free option?</summary>

No coding experience is needed. Download the ZIP or use the [chat-only instructions](adapters/CHAT.md). Academy is open source. Your agent or model provider may charge for use. You can use a model you already have access to.

</details>

<details>
<summary>Can I use a different agent? What if it ignores the instructions?</summary>

Try any agent that can read the project or accept text. Support varies by host. Ask it to read [AGENTS.md](AGENTS.md) and tell you if it can't. Check that you opened the folder containing that file. If it can't read files, paste [CHAT.md](adapters/CHAT.md). [Agent guide](adapters/README.md)

</details>

<details>
<summary>Can I study from my own textbook, slides or project?</summary>

Yes. Share an excerpt you're allowed to use and ask the tutor to stay within it. Ask it to identify any missing evidence. For your own project, specify what it may inspect. It should ask before editing or running anything.

</details>

<details>
<summary>Does the tutor remember me automatically? Where do my notes go?</summary>

There’s no automatic sync between agents. In chat-only mode you carry the handoff. The tutor asks separately before creating Academy records, maintaining linked study notes, or using and installing Obsidian. Plain Markdown remains enough. Your host may still process or retain messages. Keep private notes outside the public repository and check your provider’s settings. [Privacy](PRIVACY.md)

</details>

<details>
<summary>How do I know I'm improving? Are tests mandatory?</summary>

Ask “What can I do independently now?” or request a progress chart. Completed milestones, coached practice and [delayed checks](teaching/TRANSFER.md#after-a-real-gap) are separate. By default the tutor considers a test every four completed sessions. You can defer it. Finish whenever you want. Confirming mastery requires an independent final challenge. [Ongoing review](skills/review/SKILL.md) is optional.

</details>

<details>
<summary>Do I need to memorize commands?</summary>

Use ordinary language. If your host passes them through, try `/academy` for the menu, `/roadmap` for a plan, `/practice` for an exercise or `/progress` for a check-in. [All shortcuts](teaching/ROUTE.md#menu)

</details>

<details>
<summary>Can I trust every answer or grade?</summary>

Models can make mistakes. Ask for the source, the exact criterion and a counterexample. Challenge a decision with `/challenge` or in your own words. Verify important claims independently. Any certificate is personal and unofficial.

</details>

<details>
<summary>How do I keep the Academy up to date?</summary>

Ask “Check for an Academy update” or use `/update`. You can opt into a weekly reminder during a visit. Each installation needs separate approval and goes into a new folder. Your old copy and course notes stay where they are. [Updates and rollback](UPDATES.md)

</details>

<a id="guide"></a>

## Project guide

[Learning guide](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#start) · <a href="https://github.com/MatinSenPai/senpai-academy/releases/download/v0.4.0/academy-v4.mp4">Download film (1080p)</a> · [What changed](CHANGELOG.md) · [Teaching skills](skills/README.md) · [Protocol](SPEC.md) · [Security](SECURITY.md)

Markdown is enough to teach. The optional [Python tools](tools/README.md) support [course state](tools/STATE.md) and [progress reports](tools/TRANSFER.md). Explore the [274 teaching scenarios](tests/cases/README.md), [acceptance tests](tests/acceptance.md) and [CI workflow](.github/workflows/ci.yml).

<a id="contributing"></a>

## Contributing

[MatinSenPai](https://github.com/MatinSenPai) is the sole maintainer. Please [open an issue](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) for bugs, teaching feedback or feature requests. External pull requests will be closed without merging. See the [contribution guide](CONTRIBUTING.md) for examples.

**Technical reference** · [Protocol](SPEC.md) · [Permissions](docs/PERMISSIONS.md) · [Assessment](skills/assess/SKILL.md) · [Corrections](skills/correction/SKILL.md) · [Handoffs](skills/session-handoff/SKILL.md)

<a id="license"></a>

## License

SenPai Academy uses the [Apache License 2.0](LICENSE). The [agent icons](assets/agents/README.md) use the MIT license. Third-party trademarks belong to their owners. SenPai Academy is an independent project.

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
