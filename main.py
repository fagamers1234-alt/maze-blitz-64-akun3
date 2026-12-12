# 64-Maze Blitz solver (Akun 3, original work).
# Reads a batch of mazes from /input/<id>.in and writes the shortest
# 4-directional distance from 'S' to 'E' (or -1) per maze to
# /output/<id>.out.  Python 3.13 stdlib only.
# Local use:  python3 main.py <input.in> <output.out>
import sys
import os
from collections import deque


_TRANS = bytes.maketrans(b".#SE", b"\x00\x01\x00\x00")


def solve_one(rows, r, c):
    """rows: list of bytes, each exactly c chars. Returns shortest steps."""
    w = c + 2  # padded width
    n = (r + 2) * w
    grid = bytearray(b"\x01") * n  # everything wall by default (padding)
    start = -1
    goal = -1
    for i in range(r):
        row = rows[i]
        base = (i + 1) * w + 1
        grid[base:base + c] = row.translate(_TRANS)
        j = row.find(b"S")
        if j >= 0:
            start = base + j
        j = row.find(b"E")
        if j >= 0:
            goal = base + j
    # walls double as visited: seen starts as a copy of the wall mask.
    seen = bytearray(grid)
    seen[start] = 1
    frontier = [start]
    dist = 0
    seen_local = seen
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            q = p - w
            if not seen_local[q]:
                if q == goal:
                    return dist
                seen_local[q] = 1
                append(q)
            q = p + w
            if not seen_local[q]:
                if q == goal:
                    return dist
                seen_local[q] = 1
                append(q)
            q = p - 1
            if not seen_local[q]:
                if q == goal:
                    return dist
                seen_local[q] = 1
                append(q)
            q = p + 1
            if not seen_local[q]:
                if q == goal:
                    return dist
                seen_local[q] = 1
                append(q)
        frontier = nxt
    return -1


def solve_bytes(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        # "R C"
        sp = lines[idx].index(b" ")
        r = int(lines[idx][:sp])
        c = int(lines[idx][sp + 1:])
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        out.append(str(solve_one(rows, r, c)))
    return ("\n".join(out) + "\n").encode()


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        # The grader mounts the case at /input in a container; on the
        # process driver the same mount is exposed through env vars.
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = sorted(os.listdir(in_dir))
        in_name = names[0]
        in_path = os.path.join(in_dir, in_name)
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        out_path = os.path.join(out_dir, stem + ".out")
        os.makedirs(out_dir, exist_ok=True)
    with open(in_path, "rb") as f:
        data = f.read()
    result = solve_bytes(data)
    with open(out_path, "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
