<p align="center"><b>English</b> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# Example: the leap second ends

One news topic, made from start to finish by millen-vfreel with millen-plotreel and millen-tunereel installed. English, 60.2 seconds, vertical 1080×1920, fully automatic, made on 2026-12-03. Nothing in the video was fixed by hand.

<p align="center"><a href="https://millennialdreamer.github.io/millen-reels/"><img src="../../docs/media/example-leap-second.jpg" alt="A frame from the example: critical systems largely unprepared, 30% odds of a negative leap second by 2035" width="300"></a></p>

Watch it with sound on [the example page](https://millennialdreamer.github.io/millen-reels/), or download [the video file](../../docs/media/example-leap-second.mp4) (compressed to 720×1280 for the web).

## How it was made

```text
./vf hot produce --local topics/leap-second.json
```

The command runs inside a millen-vfreel clone, with the other two installed; to make it again, pass the path of this folder's [topic.json](topic.json) instead (for example `../millen-reels/examples/leap-second/topic.json`). The topic file holds one angle, the sources, and the depth (analysis). The run picked the voice, the structure, the frames and the music without a person.

The music pool was limited on purpose, because the video had to be shareable: a project note in millen-tunereel's `local/` folder ([music/project_public_demo.md](music/project_public_demo.md)) allowed only five CC BY 4.0 tracks by Kevin MacLeod from incompetech.com (Investigations, Ether Vox, Pamgaea, Wallpaper, Thinking Music). To make it again the same way, download those five and put that note, with your folder's path, into tunereel's `local/`. Without it, tunereel chooses freely and may pick a song you cannot publish.

## What each skill did

| Step | Skill | What happened | File |
|---|---|---|---|
| Structure | millen-plotreel | Ranked three skeletons and used "Situation, Complication, Question, Answer" | [plot/fit.json](plot/fit.json), [plot/beats_A.json](plot/beats_A.json) |
| Script | millen-vfreel | 15 lines, each factual line tied to a claim and each claim to a quoted sentence from a source | [script.json](script.json), [sources.md](sources.md) |
| Voice | millen-vfreel | A preset voice of Qwen3-TTS ("ryan"); no cloned voice | [script.json](script.json) (`voice`) |
| Frames | millen-vfreel | Every frame drawn by code; the map uses NASA's Blue Marble base map | [captions.en.srt](captions.en.srt) |
| Music | millen-tunereel | Picked "Investigations" from a pool limited to five CC BY 4.0 tracks and laid it under the whole video | [music/cue_sheet.json](music/cue_sheet.json), [music/self_check.json](music/self_check.json), [music/notes.zh.txt](music/notes.zh.txt) |

## What the checks said

- The music self-check reported no hard fault. The tightest line of narration sits 10.7 dB above the music; the threshold is 10.5. The video measures -14.0 LUFS.
- The music self-check flagged one cut for a person to hear: the song enters at its 23.8th second, and no phrase boundary was found there.
- Self-review ran four rounds and left three items: in line 13 nothing new appears for 3.5 seconds; the first frame shows only "2027" and does not yet say what the news is; the cover uses a dark look while the video uses warm paper.
- On 2026-12-04 the causes of all three were fixed in millen-vfreel ([69edd81](https://github.com/millennialdreamer/millen-vfreel/commit/69edd81)): the first line now starts settled, the slam word comes in three beats, and the dark cover counts as intended. This video was not made again.

## Honest notes

- No person has listened to this video from start to finish. The self-checks find faults; they do not approve a video.
- The structure files and the music notes are in Chinese, because the two skills ran with Chinese as their working language. The video, script and captions are in English.
- The facts are as the sources stated them on 2026-12-03. Check the sources again before reusing a line.

## Credits

- Music: "Investigations" Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/
- Base map: NASA Blue Marble. NASA does not endorse this video.
- Sources: BIPM (CGPM 2026 Resolution 5 and meeting page), NIST Leap Seconds FAQs, Meta Engineering. Full list in [sources.md](sources.md).
- The video and its poster (`docs/media/example-leap-second.*`) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "millen-reels". The other files in this folder fall under this repository's licence (Apache-2.0). The music and the base map keep their own terms above.
