# makefun-shortest-path-blitz

Fast single-source shortest-path solver (Python 3.13, stdlib only). Reads `/input/<id>.in`, writes `/output/<id>.out`.

Dijkstra with `heapq` once per distinct query source, with heap entries packed into a single int (`dist << 15 | node`), early exit when all of a source's targets are settled, and only visited nodes reset between sources.

[![Competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/praturhap/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/praturhap/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
