<p align="center"><img src="docs/media/cover-ja.png" alt="millen-reels：構成・動画・音楽" width="880"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.zh.md">中文</a> · <b>日本語</b></p>

# millen-reels

**短い解説動画を一緒に作る、AI エージェント用の 3 つのスキルです。1 つが物語を組み立て、1 つが動画を作り、1 つが音楽を選びます。どれも単独で使えます。**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Install test](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml/badge.svg)](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml)

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="docs/media/example-leap-second.jpg" alt="例の動画の一コマ" width="260"></a><br><sub>3 つを使って全自動で作った 60 秒の例：<a href="https://millennialdreamer.github.io/millen-reels/">音つきで見る</a></sub></p>

このリポジトリにプログラムはありません。入口です。3 つのスキルが何か、どうつながるか、共通の約束は何かを書いています。

```mermaid
flowchart LR
  T["題材、またはニュースの URL"] --> P["millen-plotreel<br>骨組みを選び、<br>ビートを並べる"]
  P --> V["millen-vfreel<br>出典付きの台本、音声、<br>コードで描く画面、セルフレビュー"]
  V --> M["millen-tunereel<br>既存の曲を 1 曲選び、<br>敷いて、セルフチェック"]
  M --> O["公開パック<br>人が見て、聞いて、<br>アップロードする"]
```

## 3 つのスキル

| スキル | すること | 単独で | リポジトリ |
|---|---|---|---|
| **millen-plotreel** | 物語の構成。一行のアイデア、台本、素材フォルダのどれからでも、ライブラリで一番合う構成を選び、内容を各ビートに並べます。ナレーションを一文ずつ書き、問いが常に残っているかを確かめます | 使えます：解説動画、編集、短編のどれでも | [millennialdreamer/millen-plotreel](https://github.com/millennialdreamer/millen-plotreel) |
| **millen-vfreel** | 動画。題材が 30〜90 秒の縦型解説動画になります。事実を述べる文にはすべて出典が付き、画面はすべてコードで描かれ、人がアップロードできる形にまとめます | 使えます：ほかの 2 つがなくても、書き、読み上げ、レンダリングし、レビューします | [millennialdreamer/millen-vfreel](https://github.com/millennialdreamer/millen-vfreel) |
| **millen-tunereel** | 音楽。動画に合う既存の曲を 1 曲選び、動画の下に敷き、声に合わせて音量を決め、セルフチェックします。音楽は生成しません | 使えます：セリフのある動画、ナレーションの動画、言葉のない動画のどれでも | [millennialdreamer/millen-tunereel](https://github.com/millennialdreamer/millen-tunereel) |

## どうつながるか

millen-vfreel が本線です。動画を作るときにほかの 2 つを探し、入っていれば使い、入っていなければこれまでどおり作ります。ほかの 2 つは millen-vfreel を必要としません。

- **台本を書く前に**、millen-plotreel が一番合う解説用の骨組みを選び、題材を各ビートに並べます。そのあとビートごとに文を書き、それぞれに出典を付けます。書き終えたらナレーションの確認が走ります：冒頭の問いが最後に答えられているか、少なくとも 8 秒ごとに問いが残っているか、一文が一息を超えていないか。
- **動画ができたあと**、ナレーションと効果音だけの版を millen-tunereel に渡します。既存の曲を 1 曲選び、音量を決め、動画の下に敷き、セルフチェックします。作り直しで動画をもう一度作るときは、同じキューシートで自動で敷き直します。
- **プラットフォーム内でしか使えない曲**は完成版に混ぜません。アップロード時にどの曲を何秒目から、どのくらいの音量で付けるかを引き渡しメモに書きます。

millen-vfreel の `./vf doctor` が、どちらを見つけたかを表示します。どちらも設定一つでオフにできます。

## インストール

| スキル | 方法 |
|---|---|
| millen-vfreel | リポジトリをクローンして `./setup.sh` を実行します。このスキルはリポジトリ内のプログラムを動かすので、クローンしたフォルダの中でだけ使えます |
| millen-plotreel | Claude Code のプラグインとして、Skills CLI で、またはクローンで。README を見てください |
| millen-tunereel | Claude Code のプラグインとして、Skills CLI で、またはクローンで。README を見てください |

コレクションを Claude Code に加えてから、必要なものだけ入れてください。音楽だけ欲しい人は millen-tunereel だけで足ります：

```text
/plugin marketplace add millennialdreamer/millen-reels
/plugin install millen-plotreel@millen-reels
/plugin install millen-tunereel@millen-reels
```

millen-vfreel もコレクションに載っていますが、プラグインとして入れてもエージェントがクローンを案内するだけです。クローンして、同梱の例の動画を作ってみてください。モデルもキーも要りません（数分。できたものは `dist/` に入ります）：

```text
git clone https://github.com/millennialdreamer/millen-vfreel
cd millen-vfreel && ./setup.sh
./vf hot produce --local episodes/demo-costco-hundred-dollars/选题.json --no-agent
```

1 つのスキルは 1 つの経路で入れてください。そのスキル自身のマーケットプレイス（`@millen-plotreel`、`@millen-tunereel`）をもう加えているなら、ここから同じスキルを重ねて入れないでください。

## 見られる例

2026-12-03、3 つとも入れた状態で、題材を一つ（うるう秒が終わる）最初から最後まで作りました（英語、60.2 秒、全自動）。声はプリセット音声、音楽は CC BY 4.0 なので、動画をここに置けます。音つきで見るには [例のページ](https://millennialdreamer.github.io/millen-reels/)。この回で出たすべてのファイル、チェックの結果、クレジットは [examples/leap-second](examples/leap-second/README.ja.md) にあります。

## 実際に動かした 1 回

2026-12-01、3 つとも入れた状態で、ニュースの題材を一つ最初から最後まで作りました（中国語、60.5 秒、全自動）。

- millen-plotreel は 3 つの骨組みを順位付けし、「And, But, Therefore」を使いました。ナレーションの確認は 5 項目とも何も報告しませんでした。
- millen-tunereel は 1 曲選びました。セルフチェックは重大な不具合を報告せず、一番きつい一文でもナレーションは音楽より 10.7 dB 上でした。
- セルフレビューは 4 回作り直しを求めました。そのたびに、同じキューシートで音楽を敷き直しました。

## 正直なメモ

- 2026-12-01 の回は市販の録音を使ったので、その動画はここに置いていません。上の例はオープンライセンスの音楽とプリセット音声を使っています。
- どちらの動画も、最初から最後まで聞いた人はまだいません。セルフチェックは不具合を見つけるもので、動画を合格にするものではありません。
- Skills CLI での入れ方はまっさらな Linux と macOS のマシンで、プラグインでの入れ方はまっさらな Linux のマシンで、[自動テスト](.github/workflows/install.yml)が入れて確かめています。変更のたびと週に 1 回です。ファイルが入ったことと、millen-vfreel が他の 2 つを見つけることを確かめます。そこで動画は作りません。
- 3つのスキルとも、英語・中国語・日本語のページがあります。

## 3 つに共通の約束

英語が正で、中国語と日本語は全文の写しです。個人の好みとマシンの設定は `local/` に置き、どのリポジトリにも入れません。自動で公開するものはありません。全部の約束は [docs/ja/CONVENTIONS.ja.md](docs/ja/CONVENTIONS.ja.md) にあります。

## しないこと

- 動画を公開すること、サイトにログインすること、CAPTCHA を越えること。
- AI で画像、動画、音楽を生成すること。画面はコードで描き、音楽は既存のものから選びます。
- 曲を使ってよいかを決めること。権利は使う人の責任です。
- 許可のない声を使うこと。自分の声、使用許可のある声、公式サービスが提供する声だけで読み上げます。

## コントリビュート

貢献はそれぞれのスキルのリポジトリで受け付けています。[millen-plotreel](https://github.com/millennialdreamer/millen-plotreel/blob/main/CONTRIBUTING.md)、[millen-vfreel](https://github.com/millennialdreamer/millen-vfreel/blob/main/CONTRIBUTING.md)、[millen-tunereel](https://github.com/millennialdreamer/millen-tunereel/blob/main/CONTRIBUTING.md) の CONTRIBUTING.md を見てください。共通の約束ごとの変更は、ここの [CONVENTIONS.md](CONVENTIONS.md) へ。

## ライセンス

このリポジトリと 3 つのスキルのコードは Apache-2.0 です。millen-plotreel の構成ライブラリと例、そしてここにある例の動画とポスター画像は CC BY 4.0 です。ライセンスの対象はリポジトリで、あなたが使う音楽や画像は対象外です。

<!-- more-from-author:start -->

## 役に立ったら

[millen-reels](https://github.com/millennialdreamer/millen-reels) に ⭐ を付けてもらえると、ほかの人が見つけやすくなります。質問・アイデア・作ったものは [Discussions](https://github.com/millennialdreamer/millen-reels/discussions) へどうぞ。

同じ作者のほかのプロジェクト：

- [millen-prism](https://github.com/millennialdreamer/millen-prism): いいね数ではなく保存率で SNS 投稿を分析（小紅書・ビリビリ・抖音）
- [millen-cheaplane](https://github.com/millennialdreamer/millen-cheaplane): 雑務を安いモデルに回してメインモデルの枠を節約する MCP サーバー
- [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel): 一行のアイデアから物語構成とナレーションを作る
- [millen-vfreel](https://github.com/millennialdreamer/millen-vfreel): 話題を入れると出典付きの縦型解説動画が出る（Remotion）
- [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel): 既存の曲で動画に BGM を付ける
- [millen-mirage](https://github.com/millennialdreamer/millen-mirage): ブラウザ自動化が絞られ始めたら BAN の前に気づく
- [millen-projtree](https://github.com/millennialdreamer/millen-projtree): チーム・目標・プロジェクトを、全ノードが同じ問いに答えるツリーに分解

<!-- more-from-author:end -->
