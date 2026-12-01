# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in a single `main.py` of at most
4,096 bytes, Python 3.13 standard library only.

It plays through the env at `MAKEFUN_ENV_URL`: alpha-beta search with a
transposition table, capture (quiescence) extension and iterative
deepening under a fixed node budget — never a clock, no randomness, so
every replay plays the same moves. Evaluation is material (man 100,
king about 300) plus a piece-square table built from advancement and
centrality. A lone legal move is played at once.

MIT licensed (see LICENSE).
