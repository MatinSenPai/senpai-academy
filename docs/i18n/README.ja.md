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

**[スターターキットをダウンロード](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.0/academy-starter.zip)** · [▶ 英語の動画を見る（58 秒）](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.0#film)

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

<p align="center"><a href="#start">始める</a> · <a href="#uses">用途</a> · <a href="#lesson">練習</a> · <a href="#course">コース</a> · <a href="#notebook">再開</a> · <a href="#faq">FAQ</a></p>

<a id="start"></a>

## ここから始める

1. スターターキットをダウンロードして展開するか、チャット用の手順を使います。
2. `AGENTS.md` があるフォルダーをエージェントで開きます。
3. 目標と、自分だけでできるようになりたいことを伝えます。

開始に Python や Obsidian のインストールは必要ありません。エージェントには利用できるモデルが必要です。

<a id="uses"></a>

## 何を学べますか？

| 目標 | 例 |
| --- | --- |
| プログラミング | 小さなプロジェクトで Python や Rust を学び、最初の一歩を自分で書く。 |
| 言語 | フランス語や英語を会話で練習し、試した後に直してもらう。 |
| 学校・大学 | 物理、数学、研究要約で証拠と推測を分ける。 |
| 試験 | 答えを隠した新しい類題を解く。 |
| ネットワークとコンピューター | HTTP リクエストやネットワークパケットを順に追う。 |
| ソフトスキル | 面接や難しい会話を練習し、具体的なフィードバックを受ける。 |

<a id="lesson"></a>

## 短い練習

初めてなら「短い例を見せてから、一つだけ自分で試させて」と伝えてください。エージェントが回答を待つようにします。困ったらヒントを一つだけ求め、もう一度試します。

<a id="course"></a>

## 長いコースの進み方

本格的な目標では、メンターが先に Blueprint を表示して同意を待ちます。その後、Academy のコースフォルダーを作成してよいか**別に確認**し、パス、記録、チャットだけの選択肢を示します。保存に同意した後、リンクされた学習ノートや継続ノートを作るかを別に尋ねます。続いて Obsidian が利用可能か、インストールの提案が必要かを尋ねます。明示的な同意なしにノートを書いたりソフトウェアをインストールしたりしません。通常の Markdown はいつでも使えます。

コーディングプロジェクトはコース記録と別の場所に置きます。ファイル作成、実行、ツールのインストールはそれぞれ別の許可が必要です。短い質問や練習は完全なコース開始手順を強制しません。

<a id="notebook"></a>

## 一時停止して戻る

コピーできる handoff を選ぶか、プロジェクト外の非公開フォルダーを許可します。ファイルを使わない場合はチャットと Markdown で続けられます。試行とヒントは同意した後だけ保存します。ファイルや学習履歴を許可なく共有しないでください。

<a id="faq"></a>

## よくある質問

<details><summary>エージェントは自動的に私を覚えますか？</summary>

いいえ。エージェント間の自動同期はありません。コースフォルダー、ノート、Obsidian はそれぞれ別の許可が必要です。共有する前にファイルを確認してください。
</details>

<details><summary>別のエージェントを使えますか？</summary>

はい。プロジェクトフォルダーまたは `CHAT.md` を読めるエージェントを使い、`AGENTS.md` を読むよう頼んでください。アクセスできなければ明示するよう求めます。
</details>

<details><summary>最終チャレンジは必須ですか？</summary>

チャレンジなしでコースを終えることはできます。習得を確認するには独立した最終チャレンジに合格する必要があります。
</details>

## 貢献

このプロジェクトは MatinSenPai が保守しています。バグや提案は Issue で送ってください。Pull Request は送らないでください。
<a id="guide"></a>

## プロジェクトガイド

技術リファレンス、権限、プライバシーは下のリンクから確認できます。 [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## 貢献

このプロジェクトは MatinSenPai が保守しています。バグや提案は Issue で送り、Pull Request は送らないでください。

<a id="license"></a>

## ライセンス

SenPai Academy は Apache-2.0 ライセンスです。 [LICENSE](../../LICENSE)
