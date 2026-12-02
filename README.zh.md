<p align="center"><img src="docs/media/cover-zh.png" alt="millen-reels：排骨架、出片、配乐" width="880"></p>

<p align="center"><a href="README.md">English</a> · <b>中文</b> · <a href="README.ja.md">日本語</a></p>

# millen-reels

**三个给 AI 助手用的技能，合起来做一条解说短片：一个排故事，一个出片，一个挑配乐。每一个也都能单独用。**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

这个仓库里没有程序。它是门面：三个技能各是什么、怎么接在一起、共用哪些约定。

```mermaid
flowchart LR
  T["一个题目或一条新闻网址"] --> P["millen-plotreel<br>挑骨架，<br>排好每一拍"]
  P --> V["millen-vfreel<br>带出处的稿子、配音、<br>代码画的画面、自审"]
  V --> M["millen-tunereel<br>挑一首现成的音乐，<br>铺上去，自查"]
  M --> O["发布包<br>人看过、听过，<br>自己上传"]
```

## 三个技能

| 技能 | 做什么 | 单独用 | 仓库 |
|---|---|---|---|
| **millen-plotreel** | 故事结构。从一句想法、一份稿子或一个素材文件夹出发，在库里挑最贴的结构，把内容排进每一拍；逐句写口播，并查是不是一直有问题悬着 | 可以：任何解说片、剪辑、短片 | [millennialdreamer/millen-plotreel](https://github.com/millennialdreamer/millen-plotreel) |
| **millen-vfreel** | 出片。一个题目变成 30–90 秒的竖屏解说片：每句事实都挂出处，每帧画面都是代码画的，最后打好包给人上传 | 可以：不靠另外两个也能写稿、配音、出片、自审 | [millennialdreamer/millen-vfreel](https://github.com/millennialdreamer/millen-vfreel) |
| **millen-tunereel** | 配乐。给一条片挑一首现成的音乐，铺到片子底下，按人声定音量，自查。它不生成音乐 | 可以：有对白的、口播的、没有台词的片都行 | [millennialdreamer/millen-tunereel](https://github.com/millennialdreamer/millen-tunereel) |

## 怎么接在一起

millen-vfreel 是主线。它出片时会找另外两个：装了哪个就用哪个，没装就照旧出片。另外两个都不需要 millen-vfreel。

- **写稿之前**，millen-plotreel 挑最贴的解说骨架，按选题把每一拍排好。然后照拍写句子，每句挂出处。写完跑它的口播检查：开头的问题结尾答上，每 8 秒内都有问题悬着，一句不超过一口气。
- **片子出来之后**，把只有旁白和音效的一版交给 millen-tunereel。它挑一首现成的音乐，定音量，铺上去，自查。返工重出片时，按同一份点歌单自动重铺。
- **只能在平台站内用的歌**不混进成片。交片说明里写清上传时加哪首、从第几秒起、多大声。

millen-vfreel 里的 `./vf doctor` 会报找到了哪一个。每一个都能用一行设置关掉。

## 安装

| 技能 | 怎么装 |
|---|---|
| millen-vfreel | 克隆它的仓库，跑 `./setup.sh`。这个技能要调仓库里的程序，所以只在克隆下来的目录里能用 |
| millen-plotreel | 当 Claude Code 插件装、用 Skills CLI 装、或克隆。见它的首页 |
| millen-tunereel | 当 Claude Code 插件装、用 Skills CLI 装、或克隆。见它的首页 |

一步把三个都加进 Claude Code 的插件列表：

```text
/plugin marketplace add millennialdreamer/millen-reels
```

只装用得上的。只想要配乐的人，装 millen-tunereel 一个就够。

## 真跑过的一次

2026-12-01，三个都装着，把一条新闻选题从头做到尾（中文，60.5 秒，全自动）。

- millen-plotreel 排出三种骨架，用的是「并且—但是—因此」；它的口播检查五项都没报问题。
- millen-tunereel 挑了一首曲子；它的自查没有报硬伤，最挤的一句口播比音乐高 10.7 dB。
- 自审要求返工四次；每次都按同一份点歌单把音乐重铺上了。

## 老实话

- 那一次用的是商业录音，所以片子没有放在这里。能公开展示的例子（开放许可的音乐、预置音色）还没有做。
- 那条片还没有人从头到尾听过。自查只找毛病，不代表片子合格。
- 插件和 Skills CLI 两种装法还没有在干净的机器上试过。
- millen-plotreel 现在有英文和中文页；日文在做。

## 三个共用的约定

英文为准，中文、日文是全文。私人口味和本机设置放在 `local/`，不进任何仓库。没有任何东西会自己发布。全部约定见 [docs/zh/CONVENTIONS.zh.md](docs/zh/CONVENTIONS.zh.md)。

## 不做什么

- 不发布视频，不登录网站，不过验证码。
- 不用 AI 生成图片、视频或音乐。画面是代码画的；音乐从现成的里面挑。
- 不替人判断一首歌能不能用。版权由使用的人自己负责。
- 不用没有授权的声音。只用自己的声音、已获授权的声音，或官方服务提供的声音。

## 许可

本仓库和三个技能的代码是 Apache-2.0。millen-plotreel 的结构库和例子是 CC BY 4.0。许可管的是这些仓库，不管你用的音乐和图片。
