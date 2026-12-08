# Program 6 - Parallel Cellular Algorithm
# Crowd evacuation through a cluttered room (cellular automaton model).

print("Madhav Krishnan Natarajan 1WA24CS162")

import math
import random

random.seed(1)

# Cell states
EMPTY, WALL, EXIT, PERSON = 0, 1, 2, 3
SYMBOL = {EMPTY: ".", WALL: "#", EXIT: "E", PERSON: "P"}

# Input: 2D grid G of size M x N
GRID = [
    [0, 0, 0, 0, 2],
    [0, 3, 0, 3, 0],
    [0, 0, 1, 0, 0],
    [3, 0, 0, 3, 0],
    [0, 0, 0, 0, 0],
]
T_MAX = 50                          # maximum simulation steps
M, N = len(GRID), len(GRID[0])

# Moore neighbourhood (8 adjacent cells)
NEIGHBOURS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def find_exit(g):
    for r in range(M):
        for c in range(N):
            if g[r][c] == EXIT:
                return r, c


def distance_field(g):
    """D[r][c] = sqrt((r - r_exit)^2 + (c - c_exit)^2)"""
    re, ce = find_exit(g)
    return [[math.hypot(r - re, c - ce) for c in range(N)] for r in range(M)]


def show(g, title):
    print(title)
    for row in g:
        print("   " + " ".join(SYMBOL[v] for v in row))


def count_people(g):
    return sum(v == PERSON for row in g for v in row)


def step(g, D):
    """One synchronous update: every cell decides in parallel from the same old grid."""
    proposals = {}                         # target cell -> list of people wanting it
    for r in range(M):
        for c in range(N):
            if g[r][c] != PERSON:
                continue
            best_dist, best_cell = D[r][c], (r, c)
            for dr, dc in NEIGHBOURS:      # inspect adjacent cells only (local rule)
                nr, nc = r + dr, c + dc
                if 0 <= nr < M and 0 <= nc < N and g[nr][nc] in (EMPTY, EXIT) \
                        and D[nr][nc] < best_dist:
                    best_dist, best_cell = D[nr][nc], (nr, nc)
            if best_cell != (r, c):
                proposals.setdefault(best_cell, []).append((r, c))

    new = [row[:] for row in g]
    evacuated = 0
    for (tr, tc), movers in proposals.items():
        # conflict: only one person can enter a cell -> the closest one wins
        movers.sort(key=lambda p: (D[p[0]][p[1]], random.random()))
        wr, wc = movers[0]
        new[wr][wc] = EMPTY
        if g[tr][tc] != EXIT:
            new[tr][tc] = PERSON
        else:
            evacuated += 1
    return new, evacuated


if __name__ == "__main__":
    G = [row[:] for row in GRID]
    D = distance_field(G)
    print("Grid %d x %d | people = %d | exit at %s" % (M, N, count_people(G), find_exit(G)))
    show(G, "Initial grid:")
    t = 0
    total_out = 0
    while count_people(G) > 0 and t < T_MAX:
        G, out = step(G, D)
        t += 1
        total_out += out
        show(G, "Step %d:  (evacuated so far = %d)" % (t, total_out))
    if count_people(G) == 0:
        print("All people evacuated!  Total steps taken = %d" % t)
    else:
        print("Simulation stopped at T_max with %d people left" % count_people(G))
