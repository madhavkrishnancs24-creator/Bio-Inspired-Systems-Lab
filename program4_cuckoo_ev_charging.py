# Program 4 - Cuckoo Search
# Optimal placement of EV charging stations on campus.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random
import math

random.seed(4)

# Campus locations 1..10 (along the main road) and number of EV users at each
LOCATIONS = list(range(1, 11))
EV_USERS = [20, 35, 14, 52, 38, 24, 67, 30, 52, 13]

N_NESTS = 25        # n
K = 3               # number of charging stations
MAX_ITER = 100
PA = 0.25           # abandonment probability
ALPHA = 0.5         # step size
LAMBDA = 1.5        # Levy exponent
LOW, HIGH = 1, 10   # campus boundaries


def fitness(nest):
    """F(X) = sum_i U_i * min_j |L_i - X_j|  (total weighted walking distance)."""
    stations = [round(x) for x in nest]
    return sum(u * min(abs(loc - s) for s in stations)
               for loc, u in zip(LOCATIONS, EV_USERS))


def levy_step():
    """Mantegna's algorithm for a Levy-distributed step."""
    sigma = (math.gamma(1 + LAMBDA) * math.sin(math.pi * LAMBDA / 2) /
             (math.gamma((1 + LAMBDA) / 2) * LAMBDA * 2 ** ((LAMBDA - 1) / 2))) ** (1 / LAMBDA)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / LAMBDA)


def keep_inside(x):
    return min(HIGH, max(LOW, x))


def random_nest():
    return [random.uniform(LOW, HIGH) for _ in range(K)]


def cuckoo_search():
    nests = [random_nest() for _ in range(N_NESTS)]
    fit = [fitness(n) for n in nests]
    best_i = min(range(N_NESTS), key=lambda i: fit[i])
    best, best_fit = nests[best_i][:], fit[best_i]
    print("Initial nests : Best Fitness = %.2f" % best_fit)

    for it in range(1, MAX_ITER + 1):
        # 1. get a cuckoo by Levy flight: x(t+1) = x(t) + alpha (+) Levy(lambda)
        for i in range(N_NESTS):
            new = [keep_inside(x + ALPHA * levy_step() * (x - b + 1e-9) + ALPHA * levy_step())
                   for x, b in zip(nests[i], best)]
            j = random.randrange(N_NESTS)          # drop the egg in a random nest
            f_new = fitness(new)
            if f_new < fit[j]:
                nests[j], fit[j] = new, f_new
        # 2. abandon a fraction PA of the worst nests and build new ones
        order = sorted(range(N_NESTS), key=lambda i: fit[i], reverse=True)
        for i in order[:int(PA * N_NESTS)]:
            nests[i] = random_nest()
            fit[i] = fitness(nests[i])
        # 3. keep the best nest
        i = min(range(N_NESTS), key=lambda i: fit[i])
        if fit[i] < best_fit:
            best, best_fit = nests[i][:], fit[i]
        if it <= 3 or it % 20 == 0:
            print("Iteration %3d : Best Fitness = %.2f" % (it, best_fit))
    return best, best_fit


if __name__ == "__main__":
    print("Nests = %d, Stations k = %d, Iterations = %d, Pa = %.2f, alpha = %.1f"
          % (N_NESTS, K, MAX_ITER, PA, ALPHA))
    print("-" * 56)
    best, best_fit = cuckoo_search()
    stations = sorted(round(x) for x in best)
    print("-" * 56)
    print("Optimal Charging Station Locations :", stations)
    print("Minimum total weighted distance    : %.2f" % best_fit)
    print()
    print("EV users per location  (# = 5 users, S = charging station)")
    for loc, u in zip(LOCATIONS, EV_USERS):
        mark = " S" if loc in stations else "  "
        print("Loc %2d%s | %-14s %d" % (loc, mark, "#" * round(u / 5), u))
