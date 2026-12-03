# Conventions the three skills share

millen-plotreel, millen-vfreel and millen-tunereel are separate repositories. They follow the same conventions, so that a person or an agent who knows one can find their way in the others.

## Names

- Every skill is named `millen-<name>`: the GitHub repository, the skill name and the plugin name are the same.
- Commands, environment variables and config folders keep their short names (`./vf`, `VF_*`; `tools/bgm.py`, `BGM_*`; `PLOTREEL_*`), so existing setups keep working.

## Languages

- English is authoritative. Chinese and Japanese are full copies, not summaries.
- A program in each repository compares the copies: same sections, same number of table rows. A change goes into the English page first, then the other two.
- Values a program reads (field names, fixed options, file names) are not translated.

## What is private

- Each skill keeps a person's taste and machine settings in a `local/` folder or a local page. These never enter a repository.
- Keys stay in each person's own files or environment. No program prints them, and they are never pasted into a conversation.

## A person's feedback

- Feedback is recorded in a taste profile in the person's own words.
- An opinion about one video changes only that video. It becomes a rule only when it recurs across two or three videos.

## Checks and publishing

- A self-check finds faults that can be measured. It does not approve a video.
- Nothing publishes by itself. A person watches and listens from start to finish, then uploads.
- A number in a rule is a starting value, and the rule says what sample it came from.

## Rights

- A factual line in a script carries a source.
- Whether a song may be used is the user's responsibility. A song that may be used only inside a platform is added there when uploading, not mixed into the finished video.
- Narration uses your own voice, a voice you have permission to use, or a voice an official service provides.

## Working together

- Each skill works alone. No skill requires another.
- millen-vfreel looks for the other two at run time and uses the ones it finds. Either can be switched off with one setting.
- What millen-vfreel calls is listed below. A change to any of these is announced before it is made.

| Called skill | What is called | What comes back |
|---|---|---|
| millen-plotreel | `scripts/fit.py`, `check.py`, `narrate.py`, `blindread.py`, run inside the episode's `plot/` folder | Exit code 0 passed, 1 failed, 2 waiting for an answer; a beat sheet and a narration sheet |
| millen-tunereel | `tools/bgm.py` with `analyze-video`, `reactions`, `fetch`, `lyrics`, `analyze-track`, `find-repeats`, `lay`, `check`, `preview`, run inside the episode's `music/` folder | A cue sheet, the video with music, and a self-check file that lists hard faults (programs read its `machine` block, which does not change with the interface language); a song that may be used only inside a platform comes back as `platform_music.json` instead of being mixed in |

## Licence

- Code is Apache-2.0 in all three.
- millen-plotreel's structure library and examples are CC BY 4.0.
