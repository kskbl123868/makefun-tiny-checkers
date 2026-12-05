[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kskbl123868/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kskbl123868/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine (8x8 English draughts, OpenSpiel dialect) in a single
`main.py` of 3,342 bytes, standard-library Python 3.13 only. It plays the
make.fun house ladder over HTTP: `POST /game` for the position in play,
`POST /move` with the chosen move, and exits when the trial is done. With no
`MAKEFUN_ENV_URL` it prints `no env` and exits 1.

## How it plays

- Board: the 32 dark squares as a flat list; a move is the start square, the
  landing squares and the captured squares, plus a crowning flag.
- Move generation: compulsory captures with full multi-jumps (a man crowning
  ends the move), kings moving one square in all four diagonal directions.
- Search: negamax alpha-beta with a transposition table, two killer moves per
  ply, capture-first ordering by victim value, and quiescence that plays out
  every forced capture at the horizon. Iterative deepening to depth 10 under
  one fixed 16,000-node budget per move — no clock, no unseeded randomness,
  so a replay plays the same moves.
- Evaluation: material (man 100, king 175) plus piece-square terms — men are
  rewarded for advancing, holding central files and guarding the back rank;
  kings for centralising.

## Local verification

Move generation checked against the known perft counts from the start
position (7 / 49 / 302 to depths 1–3), plus capture, multi-jump, king,
backwards-capture and crowning cases. Three full practice trials against the
kit's env server: Elo 959, 1006 and 1078 (24 games each, no illegal moves,
no timeouts; the last trial used 168 s of the 360 s clock, slowest move
378 ms).

## License

MIT. See `LICENSE`.
