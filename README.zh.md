<p align="center"><img src="docs/media/cover-zh.png" alt="millen-reels：排骨架、出片、配乐" width="880"></p>

<p align="center"><a href="README.md">English</a> · <b>中文</b> · <a href="README.ja.md">日本語</a></p>

# millen-reels

**三个给 AI 助手用的技能，合起来做一条解说短片：一个排故事，一个出片，一个挑配乐。每一个也都能单独用。**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Install test](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml/badge.svg)](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml)

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="docs/media/example-leap-second.jpg" alt="例片里的一帧" width="260"></a><br><sub>三个一起全自动做出来的 60 秒例片：<a href="https://millennialdreamer.github.io/millen-reels/">带声音看</a></sub></p>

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

先把合集加进 Claude Code，再只装用得上的。只想要配乐的人，装 millen-tunereel 一个就够：

```text
/plugin marketplace add millennialdreamer/millen-reels
/plugin install millen-plotreel@millen-reels
/plugin install millen-tunereel@millen-reels
```

millen-vfreel 也在合集里，但当插件装只能让智能体提醒你去克隆。克隆下来，先出一条自带的示例片，不用模型、不用钥匙（几分钟，成品在 `dist/`）：

```text
git clone https://github.com/millennialdreamer/millen-vfreel
cd millen-vfreel && ./setup.sh
./vf hot produce --local episodes/demo-costco-hundred-dollars/选题.json --no-agent
```

同一个技能只走一条路。已经加过某个技能自己的商店（`@millen-plotreel`、`@millen-tunereel`），就别再从合集里重复装。

## 能看的例子

2026-12-03，三个都装着，把一个选题（闰秒要停了）从头做到尾（英文，60.2 秒，全自动）。配音是预置音色，音乐是 CC BY 4.0 的，所以片子可以放在这里。带声音看：[例片页面](https://millennialdreamer.github.io/millen-reels/)；这次跑出来的全部文件、检查报了什么、署名，都在 [examples/leap-second](examples/leap-second/README.zh.md)。

## 真跑过的一次

2026-12-01，三个都装着，把一条新闻选题从头做到尾（中文，60.5 秒，全自动）。

- millen-plotreel 排出三种骨架，用的是「并且—但是—因此」；它的口播检查五项都没报问题。
- millen-tunereel 挑了一首曲子；它的自查没有报硬伤，最挤的一句口播比音乐高 10.7 dB。
- 自审要求返工四次；每次都按同一份点歌单把音乐重铺上了。

## 老实话

- 2026-12-01 那一次用的是商业录音，所以那条片没有放在这里。上面的例子用的是开放许可的音乐和预置音色。
- 两条片都还没有人从头到尾听过。自查只找毛病，不代表片子合格。
- Skills CLI 装法在全新的 Linux 和 macOS 机器上、插件装法在全新的 Linux 机器上，由[自动测试](.github/workflows/install.yml)装：每次改动跑一次，每周再跑一次。它查文件装到了、millen-vfreel 找得到另外两个；不在那里出片。
- 三个技能都有英文、中文、日文页。

## 三个共用的约定

英文为准，中文、日文是全文。私人口味和本机设置放在 `local/`，不进任何仓库。没有任何东西会自己发布。全部约定见 [docs/zh/CONVENTIONS.zh.md](docs/zh/CONVENTIONS.zh.md)。

## 不做什么

- 不发布视频，不登录网站，不过验证码。
- 不用 AI 生成图片、视频或音乐。画面是代码画的；音乐从现成的里面挑。
- 不替人判断一首歌能不能用。版权由使用的人自己负责。
- 不用没有授权的声音。只用自己的声音、已获授权的声音，或官方服务提供的声音。

## 参与贡献

三个技能各在自己的仓库收贡献，见 [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel/blob/main/CONTRIBUTING.md)、[millen-vfreel](https://github.com/millennialdreamer/millen-vfreel/blob/main/CONTRIBUTING.md) 和 [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel/blob/main/CONTRIBUTING.md) 的 CONTRIBUTING.md。共用约定的改动提到这里的 [CONVENTIONS.md](CONVENTIONS.md)。

## 许可

本仓库和三个技能的代码是 Apache-2.0。millen-plotreel 的结构库和例子、本仓库的例片和封面图是 CC BY 4.0。许可管的是这些仓库，不管你用的音乐和图片。

<!-- more-from-author:start -->

## 觉得有用

给 [millen-reels](https://github.com/millennialdreamer/millen-reels) 点个 ⭐，别人才搜得到它。有问题、想法，或者用它做了什么，欢迎[发个讨论](https://github.com/millennialdreamer/millen-reels/discussions)。

同一作者的其他项目：

- [millen-prism](https://github.com/millennialdreamer/millen-prism): 按收藏率而不是点赞给小红书、B站、抖音内容排序
- [millen-cheaplane](https://github.com/millennialdreamer/millen-cheaplane): MCP 服务：把杂活交给便宜模型，省下主力模型的额度
- [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel): 一句想法排成故事结构，逐句写口播
- [millen-vfreel](https://github.com/millennialdreamer/millen-vfreel): 给一个话题，出一条每句都有出处的竖屏解说片（Remotion）
- [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel): 给视频挑一首现成的配乐并铺好
- [millen-mirage](https://github.com/millennialdreamer/millen-mirage): 浏览器自动化被限流时提前知道，别等到封号
- [millen-projtree](https://github.com/millennialdreamer/millen-projtree): 把团队、目标、项目拆成树，每个节点回答同样几个问题

<!-- more-from-author:end -->
