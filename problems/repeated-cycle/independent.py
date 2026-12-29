"""Exact coefficient extraction by enumerating rooted walks with a budget."""
from collections import Counter
from functools import lru_cache


def key(a, b):
    return min(a, b), max(a, b)


def host(degrees):
    # The unique cycle has the prescribed cyclic degree list.
    size = len(degrees)
    graph = [{(i-1) % size, (i+1) % size} for i in range(size)]
    for i, target in enumerate(degrees):
        while len(graph[i]) < target:
            graph[i].add(len(graph))
            graph.append({i})
    return graph


def coefficient(g, pattern):
    variables = Counter()
    for a, b in zip(pattern, pattern[1:]+pattern[:1]):
        variables[a, a] += 1
        variables[key(a, b)] += 1
    types = list(variables)
    budget = tuple(variables.values())
    positions = [(i, j) for i, row in enumerate(g) for j in row]
    moves = [[] for _ in positions]
    for p, (i, j) in enumerate(positions):
        for q, (x, y) in enumerate(positions):
            if (i == x and j != y) or (x == j and y == i):
                k = key(len(g[i]), len(g[x]))
                if k in variables:
                    moves[p].append((q, types.index(k)))

    total = 0
    for root in range(len(positions)):
        @lru_cache(None)
        def finish(p, unused):
            if not any(unused):
                return int(p == root)
            return sum(finish(q, unused[:j]+(unused[j]-1,)+unused[j+1:])
                       for q, j in moves[p] if unused[j])
        total += finish(root, budget)
        finish.cache_clear()
    return total


if __name__ == "__main__":
    for k in range(6, 9):
        for a in (2, 3, 4, 6):
            b = tuple(i for i in range(2, k+2) if i != a)[:k-2]
            adjacent = (a, a) + b
            apart = (a, b[0], a) + b[1:]
            short = (a,) + b
            tests = [(adjacent, adjacent, 1), (short, adjacent, a*a-3*a+3),
                     (apart, apart, 1), (short, apart, 0),
                     (apart, adjacent, 0), (adjacent, apart, 0)]
            for g, target, answer in tests:
                actual = coefficient(host(g), target)
                assert actual == 4*k*answer, (g, target, actual, answer)
        print("24 coefficient checks at length", k)
