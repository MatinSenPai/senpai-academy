<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh-CN.md">简体中文</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>いつもの AI エージェントで、好きなことを学ぼう</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[スターターキットをダウンロード (190 KB)](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.5.0/academy-starter.zip)** · [▶ 英語の動画を見る（58 秒）](https://matinsenpai.github.io/senpai-academy/?v=0.5.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.5.0#film)

ZIP ファイルを展開します。手元の AI エージェントと同梱の Markdown ファイルだけで始められます。Python のインストールは不要です。

Markdown ファイルを読める AI アシスタントでプロジェクトのフォルダーを開きます。まず [AGENTS.md](../../AGENTS.md) を読むように頼み、学びたいことを伝えてください。解説、参考資料、ノートはそれぞれ別の言語を選べます。「メニューを全部見せて」と頼むか、`/academy` と入力すると、使える機能を確認できます。

チャットしか使えない場合は、[CHAT.md](../../adapters/CHAT.md) の指示を貼り付けて、学びたいことを伝えてください。ファイルを開くように頼む必要はありません。

<details>
<summary>Git で履歴全体を取得せずにサンプルと任意のツールを入手する</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## 練習してみる

初めてなら「まず短い例で説明してから、一つだけ自分で試させて」と伝えてください。すぐに練習したい場合は、次のメッセージを使えます。

```text
AGENTS.md を読んでください。英語で会議の日程を変更する練習がしたいです。取引先の担当者として英語で候補日を一つ挙げてください。私が返事をしたら日本語で改善点を教えてください。保存は不要です。
```

質問や短い練習はすぐに始められます。途中で困ったら「ヒントを一つだけください。もう一度自分で考えます」と伝えてください。

Python のループのデバッグや、物理のグラフの読み取り、面接の練習もできます。

## コースを組み立てる

メンターと目標を整理し、学習方針の提案を確認します。方針に同意したら、現在のレベルを調べる課題に進むか、スキップするかを選べます。その後、コース全体の見通しと最初の章の詳しい計画が示されます。

## 続きから学ぶ

チャットだけでも学べます。進み具合を保存する場合は、プロジェクト外の個人用フォルダーか、[Obsidian の保管庫](../../OBSIDIAN.md)内の専用フォルダーを指定し、保存を許可してください。中断するときに途中の回答と受け取ったヒントを記録してもらい、再開時にはコース名を伝えます。ファイルを使わない場合は、次のチャットに貼り付けるための要約を頼めます。修了後に復習を続けるかどうかも自分で選べます。

ヒントを使ったら、次は別の問題を自力で解いてみましょう。最終課題を受けずにコースを終えることもできます。習得の確認には最終課題の合格が必要です。

[不具合の報告・改善の提案](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
