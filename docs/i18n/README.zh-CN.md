<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.tr.md">Türkçe</a> · <strong>简体中文</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>用自己的 AI 助手，学你想学的内容</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[下载入门包 (190 KB)](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.5.0/academy-starter.zip)** · [▶ 英文视频 · 58 秒](https://matinsenpai.github.io/senpai-academy/?v=0.5.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.5.0#film)

解压 ZIP 文件。只要有自己的 AI 助手和包里的 Markdown 文件，就能开始学习，无需安装 Python。

用能读取 Markdown 文件的 AI 助手打开项目文件夹，请它先阅读 [AGENTS.md](../../AGENTS.md)，再告诉它你想学什么。讲解、参考资料和笔记可以分别使用不同的语言。想查看完整菜单时，直接提出要求或输入 `/academy`。

如果你只能使用聊天窗口，请粘贴 [CHAT.md](../../adapters/CHAT.md) 里的说明，再说出你的学习目标，不用让助手打开文件。

<details>
<summary>用 Git 获取示例和可选工具，跳过完整历史记录</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## 先试一道题

如果是零基础，可以说“先用一个小例子讲解，再让我自己试一步”。想直接练习，可以发送下面这段话。

```text
请先读 AGENTS.md。我想练习读懂折线图。给我一家书店连续五天的销量，让我找出销量增长最多的是哪一天。等我解释完再点评。不要保存任何内容。
```

你可以直接提问或做练习。卡住时可以说“只给我一个提示，让我再试一次”。

你也可以练习调试 Python 循环、用法语点餐，或模拟一次求职面试。

## 规划一门课

导师会和你一起明确目标，提出一份简短的学习方案。你确认方案后，可以选择进行起点测评，也可以跳过。接着，导师会展示完整的学习路线，并详细安排第一章。

## 下次继续

你可以全程只用聊天。如果想保存进度，请授权导师使用项目目录之外的私人文件夹，或在现有的 [Obsidian 仓库](../../OBSIDIAN.md)中指定一个子文件夹。暂停时，请导师记下你的作答和已获得的提示。回来时说出课程名称即可。若不使用文件，可以请导师生成一段摘要，供你复制到下次对话中。结课后，你可以自行决定是否在下次回来时复习。

看过提示后，可以再独立做一道新题。你可以跳过最终挑战并结束课程。如果希望确认自己已掌握课程内容，就需要通过最终挑战。

[反馈问题或提出建议](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
