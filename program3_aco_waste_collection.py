# Program 3 - Ant Colony Optimization
# Optimization of waste collection routes using ACO.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random

random.seed(10)

# Collection points (A = depot / central point)
LOCATIONS = ["A", "B", "C", "D", "E", "F", "G"]

# Road distance between collection points in km (symmetric)
DIST = [
    #  A   B   C   D   E   F   G
    [0,  3,  9, 11, 12,  8,  4],   # A
    [3,  0,  4,  8, 10, 11,  7],   # B
    [9,  4,  0,  3,  9, 12, 10],   # C
    [11, 8,  3,  0,  5,  9, 12],   # D
    [12, 10, 9,  5,  0,  4,  8],   # E
    [8,  11, 12, 9,  4,  0,  3],   # F
    [4,  7,  10, 12, 8,  3,  0],   # G
]
N = len(DIST)

N_ANTS = 10
ITERATIONS = 100
ALPHA = 1.0      # importance of pheromone
BETA = 2.0       # importance of distance (heuristic)
RHO = 0.5        # evaporation rate
Q = 100.0        # pheromone deposit constant
START = 0        # every truck (ant) starts at depot A

tau = [[1.0] * N for _ in range(N)]                          # pheromone tau_ij
eta = [[0 if i == j else 1.0 / DIST[i][j] for j in range(N)]  # heuristic eta_ij = 1/d_ij
       for i in range(N)]


def route_length(route):
    """D_total = sum d(i, i+1) + d(n, 1)"""
    return sum(DIST[route[i]][route[i + 1]] for i in range(len(route) - 1))


def build_route():
    route = [START]
    unvisited = set(range(N)) - {START}
    while unvisited:
        cur = route[-1]
        # P_ij = tau_ij^alpha * eta_ij^beta / sum over allowed k
        weights = [(j, (tau[cur][j] ** ALPHA) * (eta[cur][j] ** BETA)) for j in unvisited]
        total = sum(w for _, w in weights)
        r = random.random() * total
        for j, w in weights:
            r -= w
            if r <= 0:
                nxt = j
                break
        else:
            nxt = weights[-1][0]
        route.append(nxt)
        unvisited.remove(nxt)
    route.append(START)            # return to depot
    return route


def aco():
    best_route, best_len = None, float("inf")
    for it in range(1, ITERATIONS + 1):
        routes = [build_route() for _ in range(N_ANTS)]
        for r in routes:
            L = route_length(r)
            if L < best_len:
                best_route, best_len = r, L
        # evaporation: tau_ij(t+1) = (1 - rho) * tau_ij(t)
        for i in range(N):
            for j in range(N):
                tau[i][j] *= (1 - RHO)
        # deposition: delta tau_ij^k = Q / L_k
        for r in routes:
            L = route_length(r)
            for a, b in zip(r, r[1:]):
                tau[a][b] += Q / L
                tau[b][a] += Q / L
        avg = sum(route_length(r) for r in routes) / N_ANTS
        if it <= 3 or it % 20 == 0:
            print("Iteration %3d : best distance = %d km | colony average = %.1f km"
                  % (it, best_len, avg))
    return best_route, best_len


if __name__ == "__main__":
    print("Collection points :", ", ".join(LOCATIONS), "(A = depot)")
    print("Ants = %d, Iterations = %d, alpha = %.1f, beta = %.1f, rho = %.1f"
          % (N_ANTS, ITERATIONS, ALPHA, BETA, RHO))
    print("-" * 50)
    route, length = aco()
    if route[1] > route[-2]:          # same loop, print it in A -> B order
        route = route[::-1]
    print("-" * 50)
    print("Optimal Garbage Collection Route:")
    print("  " + " -> ".join(LOCATIONS[i] for i in route))
    print("Leg distances (km):",
          [DIST[a][b] for a, b in zip(route, route[1:])])
    print("Iteration %d : best distance = %d km" % (ITERATIONS, length))
