[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/honoka-citle/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/honoka-citle/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Entry for the make.fun bounty [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) — an exact Python solver for directed shortest-path queries.

`main.py` (Python 3.13, standard library only) reads the single case file `/input/<id>.in` — first line `N M Q`, then `M` directed edges `u v w`, then `Q` queries `s t` — and writes `/output/<id>.out` with one exact answer per query: the least total weight from `s` to `t`, or `-1` when `t` is unreachable. Queries are grouped by source and answered with one binary-heap Dijkstra per distinct source, stopping as soon as that source's targets are settled; distance state is reused across sources via generation stamps. See `STRATEGY.md` for the design and measurements.

## Run

```sh
python3 main.py            # reads /input/<id>.in, writes /output/<id>.out
```

For local testing the directories can be overridden (the grader sets neither):

```sh
SP_INPUT_DIR=./in SP_OUTPUT_DIR=./out python3 main.py
```
