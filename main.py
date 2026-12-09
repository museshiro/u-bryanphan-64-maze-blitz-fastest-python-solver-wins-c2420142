"""64-Maze Blitz: fastest Python solver.

Reads a batch of grid mazes and writes the shortest 4-directional path
length from 'S' to 'E' per maze, or -1 when unreachable.

File mode (grader): reads the single <id>.in file in /input and writes
/output/<id>.out. The directories can be overridden for local testing with
the MAZE_INPUT_DIR / MAZE_OUTPUT_DIR environment variables (unset on the
grader, so the absolute /input and /output defaults apply there).
Stdin mode (public sample check): when /input holds no .in file, reads all
of stdin and writes the answers to stdout.

Method: bidirectional breadth-first search on a flat grid padded with
walls, so neighbours never need bounds checks (offsets -1, +1, -W, +W).
One visited bytearray marks walls (3), S-side cells (1) and E-side cells
(2); one int list holds each claimed cell's distance from its own side.
Levels expand one at a time, always expanding the side whose current
frontier is smaller. Every meeting of the two searches records a candidate
answer; the search stops as soon as ls + le + 2 >= best, which provably
means no undiscovered path can beat best (any path of length <= ls+le+1
has already been detected). If either side runs out of cells before any
meeting, the answer is -1: a path would have been detected through the
edge into 'E' (or 'S') while that side was being explored.

Only the Python standard library is used; no network, no recursion.
"""

import os
import sys

# Translate table for the visited array: '#' (wall) -> 3, everything else -> 0.
_TMP = bytearray(256)
_TMP[35] = 3
_TR = bytes(_TMP)


def solve(data):
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    ap = out.append
    for _ in range(t):
        r, c = lines[idx].split()
        r = int(r)
        c = int(c)
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        W = c + 2
        grid = bytearray(b'#' * (W * (r + 2)))
        for y in range(r):
            o = (y + 1) * W + 1
            grid[o:o + c] = rows[y]
        s = grid.find(b'S', W, W + r * W)
        e = grid.find(b'E', W, W + r * W)
        vis = bytearray(grid.translate(_TR))
        dist = [0] * len(grid)
        vis[s] = 1
        vis[e] = 2
        qs = [s]
        qe = [e]
        qsa = qs.append
        qea = qe.append
        hs = 0
        he = 0
        ls = -1
        le = -1
        best = -1
        while True:
            ns = len(qs) - hs
            ne = len(qe) - he
            if ns == 0 and ne == 0:
                break
            if best < 0 and (ns == 0 or ne == 0):
                break
            if ne == 0 or (ns != 0 and ns <= ne):
                cur = ls + 1
                nxt = cur + 1
                end = len(qs)
                while hs < end:
                    u = qs[hs]
                    hs += 1
                    v = u - 1
                    w = vis[v]
                    if w == 0:
                        vis[v] = 1
                        dist[v] = nxt
                        qsa(v)
                    elif w == 2:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u + 1
                    w = vis[v]
                    if w == 0:
                        vis[v] = 1
                        dist[v] = nxt
                        qsa(v)
                    elif w == 2:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u - W
                    w = vis[v]
                    if w == 0:
                        vis[v] = 1
                        dist[v] = nxt
                        qsa(v)
                    elif w == 2:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u + W
                    w = vis[v]
                    if w == 0:
                        vis[v] = 1
                        dist[v] = nxt
                        qsa(v)
                    elif w == 2:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                ls = cur
            else:
                cur = le + 1
                nxt = cur + 1
                end = len(qe)
                while he < end:
                    u = qe[he]
                    he += 1
                    v = u - 1
                    w = vis[v]
                    if w == 0:
                        vis[v] = 2
                        dist[v] = nxt
                        qea(v)
                    elif w == 1:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u + 1
                    w = vis[v]
                    if w == 0:
                        vis[v] = 2
                        dist[v] = nxt
                        qea(v)
                    elif w == 1:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u - W
                    w = vis[v]
                    if w == 0:
                        vis[v] = 2
                        dist[v] = nxt
                        qea(v)
                    elif w == 1:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                    v = u + W
                    w = vis[v]
                    if w == 0:
                        vis[v] = 2
                        dist[v] = nxt
                        qea(v)
                    elif w == 1:
                        cand = cur + 1 + dist[v]
                        if best < 0 or cand < best:
                            best = cand
                le = cur
            if best >= 0 and ls + le + 2 >= best:
                break
        ap(str(best))
    return ('\n'.join(out) + '\n').encode()


def main():
    in_dir = os.environ.get('MAZE_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAZE_OUTPUT_DIR', '/output')
    in_file = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in sorted(names):
        if name.endswith('.in'):
            in_file = name
            break
    if in_file is not None:
        with open(os.path.join(in_dir, in_file), 'rb') as f:
            data = f.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, in_file[:-3] + '.out'), 'wb') as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == '__main__':
    main()
