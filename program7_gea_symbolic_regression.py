# Program 7 - Gene Expression Algorithm (Gene Expression Programming)
# Symbolic regression for discovering a non-linear physical law.

print("Madhav Krishnan Natarajan 1WA24CS162")

import random

random.seed(4)

# ---------------- Function set F and terminal set T ----------------
FUNCTIONS = {"+": 2, "-": 2, "*": 2}
TERMINALS = ["x", "y"]
HEAD = 4                                    # head length h
N_MAX = max(FUNCTIONS.values())             # maximum arity
TAIL = HEAD * (N_MAX - 1) + 1               # t = h (n_max - 1) + 1
LENGTH = HEAD + TAIL                        # L = h + t

POP_SIZE = 30
GENERATIONS = 100
ELITE = 2
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.7


# Hidden law to be rediscovered from data:  z = x^2 + x*y
def hidden_law(x, y):
    return x * x + x * y


DATA = [(x, y, hidden_law(x, y)) for x in range(-3, 4) for y in range(-2, 3)]


# ---------------- Genotype -> phenotype (Karva notation) ----------------
def build_tree(chrom):
    """Read the chromosome level by level (breadth-first) into an expression tree."""
    nodes = [[chrom[0], []]]
    queue, idx = [nodes[0]], 1
    while queue:
        node = queue.pop(0)
        for _ in range(FUNCTIONS.get(node[0], 0)):
            child = [chrom[idx], []]
            idx += 1
            node[1].append(child)
            queue.append(child)
    return nodes[0]


def to_string(node):
    sym, kids = node
    if not kids:
        return sym
    return "(" + to_string(kids[0]) + sym + to_string(kids[1]) + ")"


def evaluate(node, x, y):
    sym, kids = node
    if sym == "x":
        return x
    if sym == "y":
        return y
    a, b = evaluate(kids[0], x, y), evaluate(kids[1], x, y)
    return a + b if sym == "+" else a - b if sym == "-" else a * b


def fitness(chrom):
    """Fitness = 1 / (1 + MSE(y, y_hat))"""
    tree = build_tree(chrom)
    mse = sum((evaluate(tree, x, y) - z) ** 2 for x, y, z in DATA) / len(DATA)
    return 1.0 / (1.0 + mse)


# ---------------- Genetic operators ----------------
def random_chromosome():
    head = [random.choice(list(FUNCTIONS) + TERMINALS) for _ in range(HEAD)]   # from F U T
    tail = [random.choice(TERMINALS) for _ in range(TAIL)]                    # strictly from T
    return head + tail


def mutate(chrom):
    c = chrom[:]
    for i in range(LENGTH):
        if random.random() < MUTATION_RATE:
            c[i] = random.choice(list(FUNCTIONS) + TERMINALS) if i < HEAD \
                else random.choice(TERMINALS)            # keeps head-tail rule valid
    return c


def crossover(p1, p2):
    if random.random() > CROSSOVER_RATE:
        return p1[:], p2[:]
    pt = random.randint(1, LENGTH - 1)
    return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]


def select(pop, fits, k=3):
    best = max(random.sample(range(len(pop)), k), key=lambda i: fits[i])
    return pop[best]


def gep():
    pop = [random_chromosome() for _ in range(POP_SIZE)]
    best_seen = -1
    for gen in range(GENERATIONS):
        fits = [fitness(c) for c in pop]
        order = sorted(range(POP_SIZE), key=lambda i: fits[i], reverse=True)
        best = pop[order[0]]
        if fits[order[0]] > best_seen:
            best_seen = fits[order[0]]
            print("Gen %3d | Fitness: %.6f | Eqn: %s"
                  % (gen, best_seen, to_string(build_tree(best))))
        if best_seen >= 0.9999:                         # terminate early
            print("Law discovered!")
            return best, gen
        new_pop = [pop[i][:] for i in order[:ELITE]]    # preserve top solutions
        while len(new_pop) < POP_SIZE:
            c1, c2 = crossover(select(pop, fits), select(pop, fits))
            new_pop += [mutate(c1), mutate(c2)]
        pop = new_pop[:POP_SIZE]
    return best, GENERATIONS


if __name__ == "__main__":
    example = ["*", "+", "x", "y", "x", "x", "y"]
    print("Note example verification :", example)
    print("                       ->", to_string(build_tree(example)))
    print("Head h = %d, Tail t = %d, Chromosome length L = %d" % (HEAD, TAIL, LENGTH))
    print("-" * 60)
    best, gen = gep()
    print("-" * 60)
    print("Best chromosome :", best)
    print("Discovered law  : z =", to_string(build_tree(best)))
    print("Final fitness   : %.6f (generation %d)" % (fitness(best), gen))
