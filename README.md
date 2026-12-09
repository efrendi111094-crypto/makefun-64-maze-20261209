# makefun-64-maze-20261209

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/efrendi111094-crypto/makefun-64-maze-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/efrendi111094-crypto/makefun-64-maze-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast deterministic maze solver in pure standard-library Python. It reads a batch of 2D grid mazes from /input/<id>.in and writes one line per maze to /output/<id>.out: the minimum number of 4-directional steps from 'S' to 'E', or -1 if unreachable. Breadth-first search on a wall-padded grid (no bounds checks in the neighbour loop), stopping the moment 'E' is reached. No network, no randomness; the same bytes on every run.

Tested locally against all three kit examples (byte-identical to the reference outputs) and cross-checked against a naive BFS on 40 random batches, plus a 119x119 perfect maze (answer verified against naive BFS). Stress-timed locally: 17 open 120x120 mazes (244,800 cells) in 0.07 s; 64 random-wall 60x60 mazes in 0.05 s.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=tzrh51cg&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
