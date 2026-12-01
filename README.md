# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tachyon0215/muse-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tachyon0215/muse-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) — "The strongest checkers engine in 4 KB of Python".

A checkers (8x8 English draughts) engine in a single `main.py` of at most
4,096 bytes, Python 3.13 standard library only.

Run: `python3 main.py` (plays through the env at `MAKEFUN_ENV_URL`).

It plays through the env at `MAKEFUN_ENV_URL`: alpha-beta search with a
transposition table, capture (quiescence) extension and iterative
deepening under a fixed node budget — never a clock, no randomness, so
every replay plays the same moves. Evaluation is material (man 100,
king about 300) plus a piece-square table built from advancement and
centrality. A lone legal move is played at once.

MIT licensed (see LICENSE).
