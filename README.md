# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jinan86/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jinan86/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on [make.fun](https://make.fun/).

## The entry

`main.py` (Python 3.13, standard library only) answers single-source
shortest path queries on a large sparse directed graph. It reads one case
from `/input/<id>.in` and writes one answer per query to
`/output/<id>.out` — stdin/stdout are not used.

- Input: `N M Q`, then `M` lines `u v w` (directed edge, weight `0..10^12`),
  then `Q` lines `s t` (query).
- Answer per query: exact minimum total weight from `s` to `t`, or `-1`
  when unreachable; `s == t` answers `0`. All arithmetic is exact
  integers — no floats, so answers past 2^53 stay exact.

## Method

Dijkstra with a binary heap (`heapq`), once per distinct query source,
stopping as soon as every target asked from that source is settled.
Queries sharing a source reuse the one search, and repeated query pairs
share one result slot. Distances live in a single list that is reset only
over the nodes a search touched, so sources on tiny components cost
almost nothing. Fast I/O: the whole input file is read at once and
parsed with `map(int, ...)`.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

No network, no input besides the case file, deterministic: every run
writes the same bytes.
