# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Ajot00/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Ajot00/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for the
[make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## The engine

`main.py` (4,089 bytes, Python 3.13 stdlib only) plays 8x8 English
draughts against the house ladder through the env at `MAKEFUN_ENV_URL`:

- Bitboard move generation (32 dark squares), precomputed step/jump
  tables, recursive multi-jump generation mirroring the referee
  (compulsory captures, crowning ends the move).
- Negamax alpha-beta with a transposition table, killer moves and a
  history table, move ordering TT > captures > crowning > killers >
  history, iterative deepening, quiescence through forced captures.
- Piece-square evaluation in the house family (man 100, king 130,
  advance/centre/edge/back-rank terms, king centrality, trade term).
- Fixed node budget of 12,000 nodes per move, cumulative across
  depths — fully deterministic: no clock, no unseeded randomness.

Practice trial-0: **Elo 1,237** (official scorer), ~410 Elo above the
house-baseline clone, at 47% of the 360 s trial clock. Move generation
verified against the real referee on 1,145 positions, 0 mismatches;
root choices verified identical to the reference engine on 700 random
positions; two full trials byte-identical under a fixed house seed.

## Run it

`main.py` is the whole engine: it reads `MAKEFUN_ENV_URL`, plays the
trial the env serves, and exits when the trial is done. Grade locally
with the kit:

    node cli/makefun.mjs grade-local --kit . --bot . --driver process

## License

MIT — see LICENSE.
