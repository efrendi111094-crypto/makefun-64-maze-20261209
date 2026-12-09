"""64-Maze Blitz: fastest deterministic maze solver.

Reads a batch of 2D grid mazes from /input/<id>.in (the only file in
/input) and writes one line per maze to /output/<id>.out: the minimum
number of 4-directional steps from 'S' to 'E', or -1 if unreachable.

Method: breadth-first search on a wall-padded grid, one maze at a
time, with three speed measures:

* the grid is padded with a one-cell wall border, so the neighbour
  loop needs no bounds checks at all;
* distances live in a fresh small list per maze and the search stops
  the moment 'E' is first reached (BFS order makes that distance
  final);
* input is parsed from raw bytes with a single split, and rows are
  copied into the padded grid with slice assignment.

Steps go up, down, left or right to a non-'#' cell inside the grid;
the grid never wraps at its edges. Pure standard library,
deterministic, no network.

Local testing: with no file in /input it reads the batch from stdin
and prints the answers to stdout (the kit's sample-check form).
"""

import os
import sys
from collections import deque

WALL = 35  # ord('#')


def solve_maze(grid, width, start, goal):
    """BFS distance from start to goal on the padded grid, or -1."""
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    dist = [-1] * len(grid)
    dist[start] = 0
    queue = deque([start])
    popleft = queue.popleft
    append = queue.append
    while queue:
        u = popleft()
        du = dist[u] + 1
        # Unrolled neighbours: left, right, up, down. The wall
        # border guarantees every index stays inside the grid.
        v = u - 1
        if dist[v] < 0 and grid[v] != WALL:
            if v == goal:
                return du
            dist[v] = du
            append(v)
        v = u + 1
        if dist[v] < 0 and grid[v] != WALL:
            if v == goal:
                return du
            dist[v] = du
            append(v)
        v = u - width
        if dist[v] < 0 and grid[v] != WALL:
            if v == goal:
                return du
            dist[v] = du
            append(v)
        v = u + width
        if dist[v] < 0 and grid[v] != WALL:
            if v == goal:
                return du
            dist[v] = du
            append(v)
    return -1


def solve(data):
    """Return the answer lines for one batch given as raw bytes."""
    tokens = data.split()
    if not tokens:
        return []
    pos = 0
    t = int(tokens[pos])
    pos += 1
    answers = []
    for _ in range(t):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        # Padded grid: a wall border around the maze.
        grid = bytearray(b"#" * (width * (rows + 2)))
        start = -1
        goal = -1
        for r in range(rows):
            line = tokens[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = line
            s = line.find(b"S")
            if s >= 0:
                start = base + s
            e = line.find(b"E")
            if e >= 0:
                goal = base + e
        answers.append(str(solve_maze(grid, width, start, goal)))
    return answers


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_files = []
    try:
        in_files = sorted(
            f for f in os.listdir(input_dir) if f.endswith(".in")
        )
    except OSError:
        in_files = []

    if in_files:
        # Grading form: read the case file, write the answer file
        # with the same id.
        name = in_files[0]
        case_id = name[:-3]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        lines = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, case_id + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(lines))
            if lines:
                handle.write("\n")
    else:
        # Local sample-check form: batch on stdin, answers on stdout.
        lines = solve(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(lines))
        if lines:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
