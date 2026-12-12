<p align="center"><img src="docs/media/cover-en.png" alt="millen-reels: structure, video, music" width="880"></p>

<p align="center"><b>English</b> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# millen-reels

**Three agent skills that make a short explainer video together: one lays out the story, one makes the video, one picks the music. Each of them also works alone.**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Install test](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml/badge.svg)](https://github.com/millennialdreamer/millen-reels/actions/workflows/install.yml)

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="docs/media/example-leap-second.jpg" alt="A frame from the example video" width="260"></a><br><sub>A 60-second example, made fully automatically with all three: <a href="https://millennialdreamer.github.io/millen-reels/">watch it with sound</a></sub></p>

This repository holds no program. It is the front door: what the three skills are, how they connect, and the conventions they share.

```mermaid
flowchart LR
  T["a topic or a news URL"] --> P["millen-plotreel<br>pick a skeleton,<br>lay out the beats"]
  P --> V["millen-vfreel<br>sourced script, voice,<br>frames drawn by code, self-review"]
  V --> M["millen-tunereel<br>pick one existing track,<br>lay it under, self-check"]
  M --> O["publish pack<br>a person watches,<br>listens and uploads"]
```

## The three skills

| Skill | What it does | Alone | Repository |
|---|---|---|---|
| **millen-plotreel** | Story structure. From a one-line idea, a script or a folder of footage it fits the closest structure in its library and lays the content into every beat; it writes narration line by line and checks that a question always stays open | Yes: any explainer, edit or short film | [millennialdreamer/millen-plotreel](https://github.com/millennialdreamer/millen-plotreel) |
| **millen-vfreel** | The video. A topic becomes a 30–90 second vertical explainer: every factual line carries a source, every frame is drawn by code, and the result is packed for a person to upload | Yes: it writes, voices, renders and reviews without the other two | [millennialdreamer/millen-vfreel](https://github.com/millennialdreamer/millen-vfreel) |
| **millen-tunereel** | Music. It picks one existing piece of music for a video, lays it under the cut, sets the level against the voice and self-checks. It does not generate music | Yes: any video with dialogue, voiceover or no words | [millennialdreamer/millen-tunereel](https://github.com/millennialdreamer/millen-tunereel) |

## How they connect

millen-vfreel is the main line. When it makes a video it looks for the other two; if one is installed it is used, and if not, the video is made as before. Neither of the other two needs millen-vfreel.

- **Before the script is written**, millen-plotreel picks the closest explainer skeleton and lays the topic into each beat. The lines are then written beat by beat, each with its source. After writing, its narration check runs: the opening question is answered by the end, a question stays open at least every 8 seconds, and no line runs longer than one breath.
- **After the video is made**, a version with only narration and sound effects is handed to millen-tunereel. It picks one existing piece of music, sets the level, lays it under the video and self-checks. When rework makes the video again, the same cue sheet is laid again automatically.
- **A song that may be used only inside a platform** is not mixed into the finished video. The hand-off notes say which song to add when uploading, from which second and how loud.

`./vf doctor` in millen-vfreel reports which of the two it found. Either can be switched off with one setting.

## Install

| Skill | How |
|---|---|
| millen-vfreel | Clone its repository and run `./setup.sh`. The skill drives a program that lives in the repository, so it works only inside the clone |
| millen-plotreel | As a Claude Code plugin, through the Skills CLI, or by cloning. See its README |
| millen-tunereel | As a Claude Code plugin, through the Skills CLI, or by cloning. See its README |

Add the collection to Claude Code, then install only what you need. Someone who only wants music installs millen-tunereel and nothing else:

```text
/plugin marketplace add millennialdreamer/millen-reels
/plugin install millen-plotreel@millen-reels
/plugin install millen-tunereel@millen-reels
```

millen-vfreel is listed in the collection too, but as a plugin it can only tell the agent to clone it. Clone it and make the bundled example video, with no model and no keys (a few minutes; the result lands in `dist/`):

```text
git clone https://github.com/millennialdreamer/millen-vfreel
cd millen-vfreel && ./setup.sh
./vf hot produce --local episodes/demo-costco-hundred-dollars/选题.json --no-agent
```

Use one route per skill. If you already added a skill's own marketplace (`@millen-plotreel`, `@millen-tunereel`), do not install the same skill again from this one.

## An example you can watch

On 2026-12-03 one topic, the end of the leap second, was made from start to finish with all three installed (English, 60.2 seconds, fully automatic). The voice is a preset voice and the music is under CC BY 4.0, so the video can be shown here. Watch it with sound on [the example page](https://millennialdreamer.github.io/millen-reels/); every file of the run, what the checks said and the credits are in [examples/leap-second](examples/leap-second/).

## One real run

On 2026-12-01 one news topic was made from start to finish with all three installed (Chinese, 60.5 seconds, fully automatic).

- millen-plotreel ranked three skeletons and "And, But, Therefore" was used; its narration check reported nothing on five items.
- millen-tunereel picked one track; its self-check reported no hard fault, and the tightest line of narration sat 10.7 dB above the music.
- Self-review asked for rework four times; the music was laid again from the same cue sheet each time.

## Honest notes

- The 2026-12-01 run used a commercial recording, so that video is not published here. The example above uses open-licence music and a preset voice.
- No person has listened to either video from start to finish. The self-checks find faults; they do not approve a video.
- The Skills CLI route is installed on fresh Linux and macOS machines, and the plugin route on fresh Linux, by [an automatic test](.github/workflows/install.yml) on every change and once a week. It checks that the files land and that millen-vfreel finds the other two; it does not make a video there.
- All three skills have English, Chinese and Japanese pages.

## Conventions the three share

English is authoritative, with full Chinese and Japanese copies. Private taste and machine settings stay in `local/` and never enter a repository. Nothing publishes by itself. The full list is in [CONVENTIONS.md](CONVENTIONS.md).

## What it will not do

- Publish a video, log in to a site, or get past a CAPTCHA.
- Generate images, video or music with AI. Frames are drawn by code; music is picked from what already exists.
- Decide that a song may be used. Rights are the user's responsibility.
- Use a voice without permission. Narrate only with your own voice, a voice you have permission to use, or a voice an official service provides.

## Contributing

Each skill takes contributions in its own repository: see the CONTRIBUTING.md of [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel/blob/main/CONTRIBUTING.md), [millen-vfreel](https://github.com/millennialdreamer/millen-vfreel/blob/main/CONTRIBUTING.md) and [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel/blob/main/CONTRIBUTING.md). Changes to the shared conventions go to [CONVENTIONS.md](CONVENTIONS.md) here.

## License

Apache-2.0 for this repository and for the code of the three skills. millen-plotreel's structure library and examples, and the example video and its poster here, are CC BY 4.0. The licences cover the repositories, not the music or images you use.

<!-- more-from-author:start -->

## If it helped

A ⭐ on [millen-reels](https://github.com/millennialdreamer/millen-reels) is how other people find it. Questions, ideas, or what you made with it: [open a discussion](https://github.com/millennialdreamer/millen-reels/discussions).

More from the same author:

- [millen-prism](https://github.com/millennialdreamer/millen-prism): rank social posts by save-rate instead of likes (Xiaohongshu, Bilibili, Douyin)
- [millen-cheaplane](https://github.com/millennialdreamer/millen-cheaplane): an MCP server that hands grunt work to cheap models and keeps your premium quota
- [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel): story structure and voiceover, line by line, from a one-line idea
- [millen-vfreel](https://github.com/millennialdreamer/millen-vfreel): a news topic in, a sourced vertical explainer video out (Remotion)
- [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel): score a video with music that already exists
- [millen-mirage](https://github.com/millennialdreamer/millen-mirage): know when your browser automation is being throttled, before you are banned
- [millen-projtree](https://github.com/millennialdreamer/millen-projtree): break teams, goals and projects into trees where every node answers the same questions

<!-- more-from-author:end -->
