# Guide for agents

This repository is the front door of three skills. It holds no program.

## What is here

- `README.md` (English, authoritative), `README.zh.md`, `README.ja.md`: what the three skills are and how they connect.
- `CONVENTIONS.md`, `docs/zh/CONVENTIONS.zh.md`, `docs/ja/CONVENTIONS.ja.md`: the conventions the three share.
- `.claude-plugin/marketplace.json`: lists the three skills. `/plugin marketplace add millennialdreamer/millen-reels` adds the list; each skill is then installed with `/plugin install <name>@millen-reels`. millen-vfreel installed this way only tells the user to clone it.
- `docs/index.html`: the web page (GitHub Pages, served from `docs/`), with the example video.
- `docs/media/`: the cover in three languages, the example video and its poster.
- `examples/leap-second/`: every file of the example run, what the checks said, and the credits.

## Installing for a user

Ask which of the three they need. For millen-plotreel and millen-tunereel, run `/plugin marketplace add millennialdreamer/millen-reels`, then `/plugin install <name>@millen-reels`, or follow that skill's own README. millen-vfreel must be cloned and set up with `./setup.sh`; the other two can be installed as plugins, through the Skills CLI, or by cloning.

## Rules for changes

- Change the English page first, then the Chinese and Japanese copies. `python3 tools/check_docs.py` compares the three.
- A statement about what one of the skills does must match that skill's own README. Do not describe a feature here before it exists there.
- Do not write that a video was judged good. The checks find faults; a person watches and listens.
- Run `claude plugin validate .` after changing the marketplace file.
