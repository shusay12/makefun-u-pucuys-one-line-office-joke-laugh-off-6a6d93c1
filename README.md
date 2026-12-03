# One-Line Office Joke Laugh-Off

[![make.fun](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/shusay12/makefun-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/shusay12/makefun-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

Entry for the [make.fun bounty "One-Line Office Joke Laugh-Off"](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1) — one original joke about office life, a single line of at most 200 characters, judged pairwise by an AI judge.

## The entry

> My manager asked for a quick sync, so I brought a sleeping bag and a will.

## How it works

`main.py` is deterministic: no randomness, no network, no input files. It writes exactly that one line (74 characters, 74 bytes UTF-8, no trailing newline) to `entry.txt` in the repository and to `/output/entry.txt` (or `$MAKEFUN_OUTPUT`) when writable.

```sh
python3 main.py
```

Ten candidate lines were scored against the judge's published criteria (in the judge's own priority order) in `score_candidates.py`; the line above won with 72/75 weighted points. The runner-up was *"“Got a quick question?” is how a 40-minute meeting disguises itself as a sentence."* (71/75) — same meeting-centre angle, a wry grin rather than the winner's first-read snort.

See [BUILD-REPORT.md](BUILD-REPORT.md) for the full shortlist, scores, and verification.
