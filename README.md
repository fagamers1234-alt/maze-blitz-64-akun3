# 64-Maze Blitz: Fastest Python Solver Wins

![Bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)
![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fagamers1234-alt/maze-blitz-64-akun3/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fagamers1234-alt/maze-blitz-64-akun3/reward.svg)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun — $2 total prize (1st $1.00 / 2nd $0.60 / 3rd $0.40).

## What it does

`main.py` (Python 3.13, stdlib only) reads a batch of 2D mazes from `/input/<id>.in` and writes the shortest 4-directional distance from `S` to `E` (or `-1` if unreachable) per maze to `/output/<id>.out`.

Input format: line 1 is `T` (1–64 mazes). Each maze starts with a line `R C`, followed by `R` lines of exactly `C` characters (`.`, `#`, `S`, `E`). Output: `T` lines, one integer per maze.

## Approach

A layer-by-layer breadth-first search over a flat grid padded with walls:

- The grid is stored as a single flat `bytearray` with a one-cell wall border, so neighbours are reached with plain index arithmetic (`±1`, `±width`) and no bounds checks.
- Parsing uses `bytes.translate` (C speed) to turn each row into a wall/open mask.
- The wall mask doubles as the visited set, so each neighbour needs only one check.
- No dictionaries, sets, or per-cell objects — just flat arrays and lists.

Verified against all three public examples in the kit (`ex1-brief`, `ex2-edges`, `p1-practice` — 40 mazes, ~212,000 cells) with exact output matches. Local timing on Python 3.13: practice test ~55 ms, well under the 0.75 s per-test cap; a synthetic worst case of 64 mazes of 120×120 open cells (~922,000 cells, 3.7× the hidden-test cell cap) runs in ~274 ms.

## Files

- `main.py` — the solver
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the entry's Solana wallet
