# Guide for agents

This repository is the front door of three skills. It holds no program.

## What is here

- `README.md` (English, authoritative), `README.zh.md`, `README.ja.md`: what the three skills are and how they connect.
- `CONVENTIONS.md`, `docs/zh/CONVENTIONS.zh.md`, `docs/ja/CONVENTIONS.ja.md`: the conventions the three share.
- `.claude-plugin/marketplace.json`: lists the three skills so Claude Code can add them in one step.
- `docs/media/`: the cover in three languages.

## Installing for a user

Ask which of the three they need, then follow that skill's own README. millen-vfreel must be cloned and set up with `./setup.sh`; the other two can be installed as plugins, through the Skills CLI, or by cloning.

## Rules for changes

- Change the English page first, then the Chinese and Japanese copies. `python3 tools/check_docs.py` compares the three.
- A statement about what one of the skills does must match that skill's own README. Do not describe a feature here before it exists there.
- Do not write that a video was judged good. The checks find faults; a person watches and listens.
- Run `claude plugin validate .` after changing the marketplace file.
