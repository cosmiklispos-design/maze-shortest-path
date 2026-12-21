"""Fastest maze shortest-path solver (Python 3.13, standard library only).

Reads the single test file in /input (or $MAKEFUN_INPUT_DIR), which holds
one or more mazes separated by exactly one empty line, and writes one
answer per maze to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR/<id>.out):
the fewest 4-directional moves from S to E, or -1 if E is unreachable.

Method: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier.  Each maze is padded with a wall
row above and below; the newline at the end of every row doubles as the
wall column that stops left/right moves wrapping onto the next row, so
the four neighbours of cell i are simply i-1, i+1, i-stride, i+stride
with no bounds checks in the inner loop.  A C-speed bytes.translate
turns the maze into a bytearray state grid (0 = open, 1 = wall/newline,
2 = reached from S, 3 = reached from E).  A maze with no walls at all
is answered directly with the Manhattan distance.  No imports beyond
os, so interpreter start stays as cheap as the search allows.
"""

import os

# '#' (35) and '\n' (10) become 1 (blocked); everything else becomes 0.
_TABLE = bytes(1 if i in (35, 10) else 0 for i in range(256))


def solve(block):
    """Shortest S->E move count for one maze given as raw bytes."""
    nl = block.find(b"\n")
    cols = nl if nl >= 0 else len(block)
    stride = cols + 1
    start = block.find(b"S")
    goal = block.find(b"E")

    if b"#" not in block:
        sr, sc = divmod(start, stride)
        gr, gc = divmod(goal, stride)
        return abs(sr - gr) + abs(sc - gc)

    wall_row = b"#" * cols
    vis = bytearray(
        (wall_row + b"\n" + block + b"\n" + wall_row).translate(_TABLE)
    )
    start += stride
    goal += stride
    vis[start] = 2
    vis[goal] = 3

    front_a = [start]  # frontier from S, all at distance dist_a
    front_b = [goal]   # frontier from E, all at distance dist_b
    dist_a = 0
    dist_b = 0

    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for i in front_a:
                j = i - 1
                v = vis[j]
                if v == 0:
                    vis[j] = 2
                    append(j)
                elif v == 3:
                    return dist_a + dist_b + 1
                j = i + 1
                v = vis[j]
                if v == 0:
                    vis[j] = 2
                    append(j)
                elif v == 3:
                    return dist_a + dist_b + 1
                j = i - stride
                v = vis[j]
                if v == 0:
                    vis[j] = 2
                    append(j)
                elif v == 3:
                    return dist_a + dist_b + 1
                j = i + stride
                v = vis[j]
                if v == 0:
                    vis[j] = 2
                    append(j)
                elif v == 3:
                    return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            append = nxt.append
            for i in front_b:
                j = i - 1
                v = vis[j]
                if v == 0:
                    vis[j] = 3
                    append(j)
                elif v == 2:
                    return dist_a + dist_b + 1
                j = i + 1
                v = vis[j]
                if v == 0:
                    vis[j] = 3
                    append(j)
                elif v == 2:
                    return dist_a + dist_b + 1
                j = i - stride
                v = vis[j]
                if v == 0:
                    vis[j] = 3
                    append(j)
                elif v == 2:
                    return dist_a + dist_b + 1
                j = i + stride
                v = vis[j]
                if v == 0:
                    vis[j] = 3
                    append(j)
                elif v == 2:
                    return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(block)) for block in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
