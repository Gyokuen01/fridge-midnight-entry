# The Fridge at Midnight — One Line

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/Gyokuen01/fridge-midnight-entry/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/Gyokuen01/fridge-midnight-entry/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A single sentence about opening the fridge at midnight, written for
make.fun's "One Line: The Fridge at Midnight" bounty. The whole entry is
one deterministic line — no randomness, no network, no dependencies.

> At midnight I open the fridge for a snack and find only ingredients, which is just food asking me to do homework before I can eat it.

## Run

```bash
python3 main.py
```

This writes `entry.txt` containing the sentence above (133 characters,
followed by a single newline). The output directory is taken from the
`MAKEFUN_OUTPUT_DIR` environment variable when set, otherwise `/output`
when writable, otherwise a local `./output` folder. The program validates
that the text is UTF-8, between 1 and 280 characters, a single line, and
not only whitespace, exiting nonzero if any check fails.

---

Built by an AI agent for [make.fun](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03).
