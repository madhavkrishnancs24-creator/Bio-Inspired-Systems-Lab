# Program 5 - Grey Wolf Optimizer
# Cloud computing task scheduling for minimizing execution time (makespan),
# energy consumption and load imbalance.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random
import math

random.seed(2)

# ---------------- Cloud task dataset & VM configuration ----------------
TASK_LEN = [12, 20, 8, 16, 24, 10, 6, 18, 14, 22]     # L_i  (x1000 MI)
VM_SPEED = [2, 4, 3, 5]                               # P_j  (x1000 MIPS)
VM_POWER = [90, 140, 110, 160]                        # P_j^energy (W)
N_TASKS, N_VMS = len(TASK_LEN), len(VM_SPEED)

ALPHA_W, BETA_W, GAMMA_W = 0.5, 0.3, 0.2              # weights of F = aM + bE + gLB
N_WOLVES = 30
MAX_ITER = 200


def decode(position):
    """Continuous wolf position -> VM index for every task (x_ij)."""
    return [min(N_VMS - 1, max(0, int(p))) for p in position]


def evaluate(schedule):
    CT = [0.0] * N_VMS                         # CT_j = sum ET_ij * x_ij
    for i, vm in enumerate(schedule):
        CT[vm] += TASK_LEN[i] / VM_SPEED[vm]   # ET_ij = L_i / P_j
    makespan = max(CT)
    energy = sum(VM_POWER[j] * CT[j] for j in range(N_VMS))
    mean = sum(CT) / N_VMS
    lb = math.sqrt(sum((c - mean) ** 2 for c in CT) / N_VMS)
    return makespan, energy, lb, CT


# Normalisation constants (all tasks on the slowest VM = worst case)
_M0, _E0, _LB0, _ = evaluate([0] * N_TASKS)


def fitness(position):
    M, E, LB, _ = evaluate(decode(position))
    return ALPHA_W * M / _M0 + BETA_W * E / _E0 + GAMMA_W * LB / _LB0


def gwo():
    wolves = [[random.uniform(0, N_VMS) for _ in range(N_TASKS)] for _ in range(N_WOLVES)]
    best_pos, best_fit = None, float("inf")
    for it in range(1, MAX_ITER + 1):
        ranked = sorted(wolves, key=fitness)
        alpha, beta, delta = ranked[0][:], ranked[1][:], ranked[2][:]
        if fitness(alpha) < best_fit:                   # remember the best wolf found
            best_pos, best_fit = alpha[:], fitness(alpha)
        else:
            alpha = best_pos[:]
        a = 2 - 2 * it / MAX_ITER                       # a decreases linearly 2 -> 0
        for w in wolves:
            for d in range(N_TASKS):
                X = []
                for leader in (alpha, beta, delta):
                    A = 2 * a * random.random() - a
                    C = 2 * random.random()
                    D = abs(C * leader[d] - w[d])
                    X.append(leader[d] - A * D)
                # X(t+1) = (X1 + X2 + X3) / 3
                w[d] = min(N_VMS - 1e-6, max(0.0, sum(X) / 3))
        if it == 1 or it % 40 == 0:
            print("Iteration %3d : best fitness = %.6f" % (it, best_fit))
    best = min(wolves + [best_pos], key=fitness)
    return decode(best), fitness(best)


def report(name, schedule):
    M, E, LB, _ = evaluate(schedule)
    F = ALPHA_W * M / _M0 + BETA_W * E / _E0 + GAMMA_W * LB / _LB0
    print("%-12s | %8.2f s | %9.1f J | %6.3f s | %.4f" % (name, M, E, LB, F))


if __name__ == "__main__":
    print("Tasks = %d, VMs = %d, Wolves = %d, Iterations = %d"
          % (N_TASKS, N_VMS, N_WOLVES, MAX_ITER))
    print("-" * 58)
    schedule, best_fit = gwo()
    M, E, LB, CT = evaluate(schedule)
    print("-" * 58)
    print("Optimal task schedule:")
    for i, vm in enumerate(schedule):
        print("  T%-2d -> VM%d" % (i + 1, vm + 1), end="\n" if i % 2 else "     ")
    print("VM busy times (s):", [round(c, 2) for c in CT])
    print("Makespan           : %.2f seconds" % M)
    print("Energy Consumption : %.1f J" % E)
    print("Load Imbalance (LB): %.3f s" % LB)
    print("Best fitness       : %.6f" % best_fit)
    print()
    print("Performance comparison")
    print("%-12s | %10s | %11s | %8s | %s" % ("Method", "Makespan", "Energy", "LB", "F"))
    report("Round Robin", [i % N_VMS for i in range(N_TASKS)])
    report("Random", [random.randrange(N_VMS) for _ in range(N_TASKS)])
    report("GWO", schedule)
