<p align="center"><a href="README.md">English</a> · <a href="README.zh.md">中文</a> · <b>日本語</b></p>

# 例：うるう秒が終わる

ニュースの題材を一つ、millen-vfreel が最初から最後まで作りました。millen-plotreel と millen-tunereel も入れた状態です。英語、60.2 秒、縦型 1080×1920、全自動、2026-12-03 に作成。動画の中で人が手で直したところはありません。

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="../../docs/media/example-leap-second.jpg" alt="例の動画の一コマ：重要なシステムの多くは未対応、2035 年までに 1 秒減らす確率は 30%" width="300"></a></p>

音つきで見るには [例のページ](https://millennialdreamer.github.io/millen-reels/)、またはダウンロード：[動画ファイル](../../docs/media/example-leap-second.mp4)（ウェブ用に 720×1280 に圧縮）。

## どう作ったか

```text
./vf hot produce --local topics/leap-second.json
```

コマンドは millen-vfreel のクローンの中で、ほかの 2 つを入れた状態で実行します。作り直すときは、このフォルダの [topic.json](topic.json) のパスに置き換えてください（たとえば `../millen-reels/examples/leap-second/topic.json`）。題材ファイルには切り口が一つ、出典、分析の深さ（分析）が入っています。声、構成、画面、音楽は人を介さずプログラムが決めました。

動画を公開できるように、音楽の候補はわざと絞りました。実行前に millen-tunereel の `local/` にプロジェクトのメモ（[music/project_public_demo.md](music/project_public_demo.md)）を置き、incompetech.com にある Kevin MacLeod の CC BY 4.0 の 5 曲（Investigations、Ether Vox、Pamgaea、Wallpaper、Thinking Music）だけを使うようにしました。同じように作り直すなら、その 5 曲をダウンロードし、このメモ（自分のフォルダのパスに直したもの）を tunereel の `local/` に置いてください。置かなければ tunereel は自由に選び、公開できない曲を選ぶこともあります。

## 各スキルがしたこと

| 段階 | スキル | したこと | ファイル |
|---|---|---|---|
| 構成 | millen-plotreel | 3 つの骨組みを順位付けし、「状況・葛藤・疑問・答え」を使った | [plot/fit.json](plot/fit.json)、[plot/beats_A.json](plot/beats_A.json) |
| 原稿 | millen-vfreel | 15 文。事実の文はそれぞれ主張に結び、主張はそれぞれ出典の原文一文に結んだ | [script.json](script.json)、[sources.md](sources.md) |
| 声 | millen-vfreel | Qwen3-TTS のプリセット音声（"ryan"）。複製した声は使っていない | [script.json](script.json)（`voice`） |
| 画面 | millen-vfreel | すべてのコマをコードで描いた。地図は NASA の Blue Marble を下地に使った | [captions.en.srt](captions.en.srt) |
| 音楽 | millen-tunereel | CC BY 4.0 の 5 曲に限った中から "Investigations" を選び、最初から最後まで敷いた | [music/cue_sheet.json](music/cue_sheet.json)、[music/self_check.json](music/self_check.json)、[music/notes.zh.txt](music/notes.zh.txt) |

## チェックの結果

- 音楽のセルフチェックは重大な不具合を報告しませんでした。一番きつい一文でもナレーションは音楽より 10.7 dB 上で、基準は 10.5 です。動画は -14.0 LUFS でした。
- 音楽のセルフチェックは、人が聞くべき切れ目を一つ挙げました。曲は 23.8 秒目から入り、そこにフレーズの区切りは見つかりませんでした。
- セルフレビューは 4 回回り、3 項目が残りました。13 文目で 3.5 秒間画面に新しいものが出ない。最初のコマは「2027」だけで、何のニュースかまだ分からない。表紙は暗い見た目で、本編は温かい紙の見た目。
- 2026-12-04、この 3 項目の原因を millen-vfreel で直しました（[69edd81](https://github.com/millennialdreamer/millen-vfreel/commit/69edd81)）。最初の文は出そろった状態で始まり、叩きつけ文字は 3 拍で出て、暗いカバーは意図どおりとして扱います。この動画は作り直していません。

## 正直なメモ

- この動画を最初から最後まで聞いた人はまだいません。セルフチェックは不具合を見つけるもので、動画を合格にするものではありません。
- 構成ファイルと音楽のメモは中国語です。2 つのスキルが中国語を作業言語にして動いたためです。動画、原稿、字幕は英語です。
- 事実は 2026-12-03 時点の出典の書き方に従っています。どれかの文を使い回す前に、出典をもう一度確かめてください。

## クレジット

- 音楽："Investigations" Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/
- 下地の地図：NASA Blue Marble。NASA はこの動画を推奨していません。
- 出典：BIPM（CGPM 2026 決議 5 と会議ページ）、NIST の Leap Seconds FAQs、Meta Engineering。全部は [sources.md](sources.md) にあります。
- 動画とポスター画像（`docs/media/example-leap-second.*`）は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) で、クレジットは「millen-reels」です。このフォルダのほかのファイルは、このリポジトリのライセンス（Apache-2.0）に従います。音楽と下地の地図は上のそれぞれの条件に従います。
