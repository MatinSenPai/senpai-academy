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

**[下载入门包](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.1/academy-starter.zip)** · [▶ 英文视频 · 58 秒](https://matinsenpai.github.io/senpai-academy/?v=0.7.1#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.1#film)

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

<p align="center"><a href="#start">开始</a> · <a href="#uses">用途</a> · <a href="#lesson">练习</a> · <a href="#course">课程</a> · <a href="#notebook">继续学习</a> · <a href="#faq">常见问题</a></p>

<a id="start"></a>

## 从这里开始

1. 下载并解压入门包，或使用仅聊天的说明。
2. 在你的智能体中打开包含 `AGENTS.md` 的文件夹。
3. 说明你的目标，以及希望自己能够完成的事情。

开始学习不需要安装 Python 或 Obsidian。你的智能体需要有自己的模型访问权限。

<a id="uses"></a>

## 可以学习什么？

| 目标 | 示例 |
| --- | --- |
| 编程 | 用小项目学习 Python 或 Rust，并亲自写出第一步。 |
| 语言 | 练习法语或英语对话，在尝试之后再获得纠正。 |
| 学校和大学 | 学习物理、数学或研究摘要，区分证据与猜测。 |
| 考试 | 隐藏答案，练习新的相似题。 |
| 网络和计算机 | 分步骤追踪 HTTP 请求或网络数据包。 |
| 软技能 | 练习面试或困难对话，获得具体反馈。 |

<a id="lesson"></a>

## 先做一个小练习

如果是零基础，可以说“先用一个小例子讲解，再让我自己试一步”。让智能体等待你的尝试。遇到困难时只要一个提示，然后再次尝试。

<a id="course"></a>

## 长期课程如何进行？

对于严肃的学习目标，导师会先展示可编辑的 Blueprint 并等待你的批准。之后会**单独询问**是否可以创建 Academy 课程文件夹，并展示路径、记录和仅聊天选项。你同意保存后，导师会单独询问是否维护互相链接的学习笔记或持续笔记本。随后询问是否已经有 Obsidian，或是否需要安装建议。没有明确批准，就不会写笔记或安装软件。普通 Markdown 始终可用。

编程项目与课程记录保存在不同目录。创建文件、运行代码和安装工具都需要单独授权。简短问题或练习不会强制进入完整课程流程。

<a id="notebook"></a>

## 暂停并回来

选择可复制的 handoff，或授权项目外的私人文件夹。如果不想使用文件，可以继续使用聊天和 Markdown。只有在你同意后才保存尝试和提示。不要在未决定前分享文件或学习记录。

<a id="faq"></a>

## 常见问题

<details><summary>智能体会自动记住我吗？</summary>

不会。智能体之间不会自动同步。课程文件夹、学习笔记和 Obsidian 是分别需要授权的选项。分享前请检查文件。
</details>

<details><summary>可以使用其他智能体吗？</summary>

可以。选择能够读取项目文件夹或 `CHAT.md` 的智能体，让它先阅读 `AGENTS.md`，并在无法访问时明确说明。
</details>

<details><summary>最终挑战是必须的吗？</summary>

可以不参加最终挑战就结束课程。若要确认掌握程度，需要通过独立的最终挑战。
</details>

## 参与贡献

本项目由 MatinSenPai 维护。请通过 Issue 提交错误和建议。请不要提交 Pull Request。
<a id="guide"></a>

## 项目指南

技术参考、权限和隐私说明请查看下面的链接。 [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## 参与贡献

本项目由 MatinSenPai 维护。请通过 Issue 提交错误和建议，不要提交 Pull Request。

<a id="license"></a>

## 许可证

SenPai Academy 使用 Apache-2.0 许可证。 [LICENSE](../../LICENSE)
