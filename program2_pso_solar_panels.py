# Program 2 - Particle Swarm Optimization
# Optimization of solar panel placement & orientation on a rooftop.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random
import math

random.seed(11)

# ---------------- Rooftop & panel data ----------------
ROOF_W, ROOF_H = 20.0, 12.0          # rooftop size (m)
PANEL_L, PANEL_W = 1.7, 1.0          # panel footprint (m)
N_PANELS = 5
P_RATED = 0.400                      # rated panel power (kW) = 400 W
PEAK_SUN_HOURS = 5.0                 # H = 5 hr/day
LATITUDE = 13.0                      # Bengaluru -> best tilt ~ latitude, facing south

# Restricted areas on roof (x1, y1, x2, y2): water tank and staircase head-room
RESTRICTED = [(8.0, 4.0, 12.0, 8.0), (0.0, 0.0, 3.0, 3.0)]

# Bounds for each panel: x, y, tilt theta, azimuth phi
LOW = [0.85, 0.5, 0.0, 0.0]
HIGH = [ROOF_W - 0.85, ROOF_H - 0.5, 45.0, 360.0]
DIM = 4 * N_PANELS

N_PARTICLES = 40
ITERATIONS = 100
W_INERTIA = 0.7     # inertia weight
C1, C2 = 1.5, 1.5   # cognitive / social learning factors


def bounds(d):
    return LOW[d % 4], HIGH[d % 4]


def orientation_factor(theta, phi):
    """Fraction of ideal sunlight captured for a given tilt and azimuth."""
    tilt_term = math.cos(math.radians(theta - LATITUDE))
    az_loss = 0.8 * math.sin(math.radians(theta)) * (1 - math.cos(math.radians(phi - 180))) / 2
    return max(0.0, tilt_term * (1 - az_loss))


def overlap(a, b):
    """Overlap area of two rectangles (x1, y1, x2, y2)."""
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0.0, w) * max(0.0, h)


def panel_rect(x, y):
    return (x - PANEL_L / 2, y - PANEL_W / 2, x + PANEL_L / 2, y + PANEL_W / 2)


def energy(position):
    """E_total = sum(Pr * H * eta_i) and the constraint penalty."""
    panels = [position[4 * i:4 * i + 4] for i in range(N_PANELS)]
    e_total, penalty = 0.0, 0.0
    for i, (x, y, th, ph) in enumerate(panels):
        eta = orientation_factor(th, ph)
        rect = panel_rect(x, y)
        # shading: a tilted panel casts a shadow of length ~ 2*L*sin(theta) behind it
        shade = 0.0
        for j, (x2, y2, th2, _) in enumerate(panels):
            if i == j:
                continue
            shadow = PANEL_W + 2 * PANEL_L * math.sin(math.radians(th2))
            if abs(x - x2) < PANEL_L and 0 < (y - y2) < shadow:
                shade += 0.5 * (1 - (y - y2) / shadow)
            penalty += 5.0 * overlap(rect, panel_rect(x2, y2))     # physical clash
        eta *= max(0.0, 1 - shade)
        for r in RESTRICTED:
            penalty += 5.0 * overlap(rect, r)
        e_total += P_RATED * PEAK_SUN_HOURS * eta
    return e_total, penalty


def fitness(position):
    e, pen = energy(position)
    return -e + pen          # minimise  -E_total


def pso():
    X = [[random.uniform(*bounds(d)) for d in range(DIM)] for _ in range(N_PARTICLES)]
    V = [[0.0] * DIM for _ in range(N_PARTICLES)]
    pbest = [x[:] for x in X]
    pbest_fit = [fitness(x) for x in X]
    g = min(range(N_PARTICLES), key=lambda i: pbest_fit[i])
    gbest, gbest_fit = pbest[g][:], pbest_fit[g]

    for it in range(1, ITERATIONS + 1):
        for i in range(N_PARTICLES):
            for d in range(DIM):
                r1, r2 = random.random(), random.random()
                V[i][d] = (W_INERTIA * V[i][d]
                           + C1 * r1 * (pbest[i][d] - X[i][d])
                           + C2 * r2 * (gbest[d] - X[i][d]))
                X[i][d] += V[i][d]
                lo, hi = bounds(d)                 # check boundaries
                if X[i][d] < lo or X[i][d] > hi:
                    X[i][d] = max(lo, min(hi, X[i][d]))
                    V[i][d] = 0.0
            f = fitness(X[i])
            if f < pbest_fit[i]:
                pbest[i], pbest_fit[i] = X[i][:], f
                if f < gbest_fit:
                    gbest, gbest_fit = X[i][:], f
        if it == 1 or it % 20 == 0:
            print("Iteration %3d : Best fitness = %.4f" % (it, gbest_fit))
    return gbest, gbest_fit


if __name__ == "__main__":
    print("Roof %.0f m x %.0f m | %d panels of %.1f m x %.1f m | Pr = 400 W | H = 5 h/day"
          % (ROOF_W, ROOF_H, N_PANELS, PANEL_L, PANEL_W))
    print("-" * 60)
    best, best_fit = pso()
    print("-" * 60)
    print("Best arrangement  (x, y, tilt, azimuth):")
    for i in range(N_PANELS):
        x, y, th, ph = best[4 * i:4 * i + 4]
        print("Panel %d : x=%6.2f  y=%6.2f  tilt=%6.2f  azimuth=%7.2f"
              % (i + 1, x, y, th, ph))
    e, pen = energy(best)
    print("Total daily energy = %.3f kWh   (penalty = %.3f)" % (e, pen))
    print("Best fitness (iteration %d) = %.3f" % (ITERATIONS, best_fit))
