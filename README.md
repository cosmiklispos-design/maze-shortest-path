[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) [![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cosmiklispos-design/maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) [![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cosmiklispos-design/maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

# Fastest Python 3.13 Maze Shortest-Path Solver

A [make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) entry. `main.py` (Python 3.13, standard library only) reads the single test file in `/input` — one or more mazes (`#`, `.`, `S`, `E`) separated by exactly one empty line — and writes one answer line per maze to `/output/<id>.out`: the fewest 4-directional moves from `S` to `E`, or `-1` if unreachable.

It runs a bidirectional breadth-first search, one whole level at a time, always expanding the smaller frontier. Each maze is padded with a wall row above and below and the row-ending newline doubles as the wall column that stops left/right wrap, so neighbours are `i-1`, `i+1`, `i-stride`, `i+stride` with no bounds checks in the inner loop; a C-speed `bytes.translate` builds the bytearray state grid. A wall-free maze is answered directly with the Manhattan distance.

Local check (the public examples from the kit):

```sh
mkdir -p in out && cp <kit>/examples/input/p1-practice.in in/
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
diff out/p1-practice.out <kit>/examples/reference/p1-practice.out
```

MIT licensed; see `LICENSE`.
