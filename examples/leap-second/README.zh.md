<p align="center"><a href="README.md">English</a> · <b>中文</b> · <a href="README.ja.md">日本語</a></p>

# 例子：闰秒要停了

一条新闻选题，由 millen-vfreel 从头做到尾，装着 millen-plotreel 和 millen-tunereel。英文，60.2 秒，竖屏 1080×1920，全自动，2026-12-03 做的。片子里没有一处是人手改的。

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="../../docs/media/example-leap-second.jpg" alt="例片里的一帧：关键系统大多没准备好，到 2035 年要减一秒的可能是 30%" width="300"></a></p>

带声音看：[例片页面](https://millennialdreamer.github.io/millen-reels/)；或者下载 [视频文件](../../docs/media/example-leap-second.mp4)（为网页压成了 720×1280）。

## 怎么做出来的

```text
./vf hot produce --local topics/leap-second.json
```

命令在 millen-vfreel 的克隆目录里跑，另外两个装好。想重做一遍，把路径换成本目录的 [topic.json](topic.json)（比如 `../millen-reels/examples/leap-second/topic.json`）。选题文件里是一个角度、几条来源、分析深度（分析）。配音、结构、画面、配乐都是程序自己定的，没有人参与。

配乐的曲库是特意限定的，因为片子要能公开放：跑之前在 millen-tunereel 的 `local/` 里放了一份项目说明（[music/project_public_demo.md](music/project_public_demo.md)），只许用 Kevin MacLeod 在 incompetech.com 上五首 CC BY 4.0 的曲子（Investigations、Ether Vox、Pamgaea、Wallpaper、Thinking Music）。想照样重做，先下这五首，再把这份说明（改成你的文件夹路径）放进 tunereel 的 `local/`。不放的话，tunereel 会自由挑歌，可能挑到不能公开发布的歌。

## 每个技能做了什么

| 步骤 | 技能 | 做了什么 | 文件 |
|---|---|---|---|
| 结构 | millen-plotreel | 排了三种骨架，用的是「情境—冲突—疑问—回答」 | [plot/fit.json](plot/fit.json)、[plot/beats_A.json](plot/beats_A.json) |
| 稿子 | millen-vfreel | 15 句，每句事实挂一条论断，每条论断挂来源里原文的一句话 | [script.json](script.json)、[sources.md](sources.md) |
| 配音 | millen-vfreel | Qwen3-TTS 的预置音色（"ryan"），没用克隆声音 | [script.json](script.json)（`voice`） |
| 画面 | millen-vfreel | 每一帧都由代码画；地图用的是 NASA 的 Blue Marble 底图 | [captions.en.srt](captions.en.srt) |
| 配乐 | millen-tunereel | 曲库限定为五首 CC BY 4.0 的曲子，挑了 "Investigations"，从头铺到尾 | [music/cue_sheet.json](music/cue_sheet.json)、[music/self_check.json](music/self_check.json)、[music/notes.zh.txt](music/notes.zh.txt) |

## 检查报了什么

- 配乐自查没有报硬伤。最挤的一句口播比音乐高 10.7 dB，线是 10.5。成片量出来是 -14.0 LUFS。
- 配乐自查标了一刀要人听：歌从它的第 23.8 秒进，那里没量到乐句交界。
- 自审跑了四轮，剩下三项：第 13 句有 3.5 秒画面没有新东西；第一帧只有「2027」，还说不清是什么新闻；封面是深色的样子，正片是暖白纸面。
- 2026-12-04 已在 millen-vfreel 里把这三项的根修掉（[69edd81](https://github.com/millennialdreamer/millen-vfreel/commit/69edd81)）：第一句开场就是站稳的样子，重音字分三拍出，深底封面算有意为之。这条片没有重出。

## 老实话

- 这条片还没有人从头到尾听过。自查只找毛病，不代表片子合格。
- 结构文件和配乐说明是中文的，因为这两个技能跑的时候工作语言是中文。片子、稿子、字幕是英文。
- 事实按 2026-12-03 来源里的写法。要重用哪一句，先再查一遍来源。

## 署名

- 音乐："Investigations" Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/
- 底图：NASA Blue Marble。NASA 没有为这条片背书。
- 来源：BIPM（CGPM 2026 第 5 号决议和会议页）、NIST 闰秒问答、Meta Engineering。全部见 [sources.md](sources.md)。
- 片子和封面图（`docs/media/example-leap-second.*`）按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，署名「millen-reels」。本目录里的其他文件按本仓库的许可（Apache-2.0）。音乐和底图照上面各自的条款。
