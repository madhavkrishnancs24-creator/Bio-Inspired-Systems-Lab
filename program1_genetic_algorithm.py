# Program 1 - Genetic Algorithm
# Optimal 3D curve and shape of a car's body panels that achieves
# lowest drag and maximum downforce.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random
import math

random.seed(7)

# ---------------- Problem set-up ----------------
# Chromosome = 5 genes (key points of the body shape)
GENE_NAMES = ["Front bumper height (m)", "Hood curvature angle (deg)",
              "Windshield slope (deg)", "Roofline taper (m)",
              "Rear wing angle (deg)"]
BOUNDS = [(0.05, 0.25),    # front bumper height
          (5.0, 25.0),     # hood curvature angle
          (20.0, 40.0),    # windshield slope
          (-0.15, 0.05),   # roofline taper
          (0.0, 20.0)]     # rear wing angle

POP_SIZE = 100
GENERATIONS = 50
TOURNAMENT_K = 3
CROSSOVER_RATE = 0.9
MUTATION_RATE = 0.1
SBX_ETA = 15            # distribution index for simulated binary crossover
MIN_VOLUME = 1.2        # m^3 cabin volume constraint
PENALTY = 9999

BASELINE_CAR = [0.15, 12.5, 28.0, -0.05, 14.2]   # Car A (standard baseline)


def cfd_simulator(car):
    """Surrogate CFD model at 250 kph.
    Returns Drag D (N), Downforce L (N), cabin Volume V (m^3)."""
    h, hood, ws, roof, wing = car
    # Downforce contributions
    L = 600.0
    L += 500.0 * math.exp(-((h - 0.11) / 0.05) ** 2)      # ground effect under the bumper
    L += 20.0 * hood - 0.75 * hood ** 2                    # hood pressure recovery
    L += 58.0 * wing - 4.0 * wing ** 2                     # rear wing
    L += 300.0 * (-roof)                                   # tapered roof feeds the wing
    # Drag contributions
    D = 640.0
    D += 250.0 * h                                         # more air under the car
    D += 1.5 * hood
    D += 0.25 * (ws - 24.0) ** 2                           # steeper windshield = more drag
    D += 2500.0 * (roof + 0.07) ** 2                       # too much / too little taper separates flow
    D += 0.9 * wing ** 2                                   # induced drag of wing
    # Cabin volume
    V = 1.0 + 0.012 * ws + 2.0 * roof
    return D, L, V


def fitness(car):
    D, L, V = cfd_simulator(car)
    score = L / D
    if V < MIN_VOLUME:
        score -= PENALTY
    return score


def clip(value, i):
    lo, hi = BOUNDS[i]
    return max(lo, min(hi, value))


def initial_population():
    pop = [BASELINE_CAR[:]]
    while len(pop) < POP_SIZE:
        pop.append([random.uniform(lo, hi) for lo, hi in BOUNDS])
    return pop


def tournament_selection(pop, scores):
    contenders = random.sample(range(len(pop)), TOURNAMENT_K)
    best = max(contenders, key=lambda i: scores[i])
    return pop[best]


def sbx_crossover(p1, p2):
    """Simulated Binary Crossover - interpolates gene values of two parents."""
    c1, c2 = p1[:], p2[:]
    if random.random() > CROSSOVER_RATE:
        return c1, c2
    for i in range(len(p1)):
        u = random.random()
        if u <= 0.5:
            beta = (2 * u) ** (1.0 / (SBX_ETA + 1))
        else:
            beta = (1.0 / (2 * (1 - u))) ** (1.0 / (SBX_ETA + 1))
        c1[i] = clip(0.5 * ((1 + beta) * p1[i] + (1 - beta) * p2[i]), i)
        c2[i] = clip(0.5 * ((1 - beta) * p1[i] + (1 + beta) * p2[i]), i)
    return c1, c2


def gaussian_mutation(car):
    """Mutated value = original + Gaussian noise N(0, sigma^2)."""
    for i in range(len(car)):
        if random.random() < MUTATION_RATE:
            lo, hi = BOUNDS[i]
            sigma = 0.1 * (hi - lo)
            car[i] = clip(car[i] + random.gauss(0, sigma), i)
    return car


def genetic_algorithm():
    pop = initial_population()
    print("Baseline Car A :", BASELINE_CAR,
          "-> score %.4f" % fitness(BASELINE_CAR))
    print("-" * 52)
    best = None
    for gen in range(1, GENERATIONS + 1):
        scores = [fitness(c) for c in pop]
        best_idx = max(range(POP_SIZE), key=lambda i: scores[i])
        best = pop[best_idx][:]
        if gen == 1 or gen % 10 == 0:
            print("Generation %2d has score %.4f" % (gen, scores[best_idx]))
        new_pop = [best]                     # elitism
        while len(new_pop) < POP_SIZE:
            p1 = tournament_selection(pop, scores)
            p2 = tournament_selection(pop, scores)
            c1, c2 = sbx_crossover(p1, p2)
            new_pop.append(gaussian_mutation(c1))
            if len(new_pop) < POP_SIZE:
                new_pop.append(gaussian_mutation(c2))
        pop = new_pop
    return best


if __name__ == "__main__":
    best = genetic_algorithm()
    D, L, V = cfd_simulator(best)
    print("-" * 52)
    print("Optimal bumper height   : %.3f meters" % best[0])
    print("Optimal hood angle      : %.2f degrees" % best[1])
    print("Optimal windshield tilt : %.2f degrees" % best[2])
    print("Optimal roof taper      : %.2f meters" % best[3])
    print("Optimal rear wing angle : %.2f degrees" % best[4])
    print("Drag = %.1f N, Downforce = %.1f N, Volume = %.3f m^3" % (D, L, V))
    print("Ultimate Efficiency     : %.4f" % fitness(best))
