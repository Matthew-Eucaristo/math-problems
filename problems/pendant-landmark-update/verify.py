"""Exact old/new resolving profiles and mixed expectation by a stopping recurrence."""
from fractions import Fraction
from itertools import combinations
from math import comb


def distances(n, edges):
    d = [[0 if i == j else n for i in range(n)] for j in range(n)]
    for i, j in edges:
        d[i][j] = d[j][i] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d


def rows(d, edges, model):
    out = [] if model == 'edges' else d.copy()
    if model != 'vertices':
        out.extend([[min(x, y) for x, y in zip(d[u], d[v])] for u, v in edges])
    return out


def mask(a, b):
    return sum(1 << i for i, (x, y) in enumerate(zip(a, b)) if x != y)


def resolving(table, n):
    masks = {mask(a, b) for a, b in combinations(table, 2)}
    return [all(s & m for m in masks) for s in range(1 << n)]


def expected(success, n):
    wait = [Fraction(0)] * (1 << n)
    for s in reversed(range(1 << n)):
        if not success[s]:
            wait[s] = (n + sum(wait[s | (1 << i)] for i in range(n)
                               if not (s >> i & 1))) / (n - s.bit_count())
    return wait[0]


def check(n, edges, d, u):
    enlarged = edges + [(u, n)]
    after = distances(n+1, enlarged)
    for model in ('vertices', 'edges', 'mixed'):
        table = rows(d, edges, model)
        old = resolving(table, n)
        new = resolving(rows(after, enlarged, model), n+1)
        extra = [v+1 for v in d[u]] if model == 'vertices' else d[u]
        masks = [mask(row, extra) for row in table]
        for s in range(1 << n):
            assert new[s | (1 << n)] == old[s | (1 << u)]
            assert new[s] == (old[s] and all(s & m for m in masks))
        if model == 'mixed':
            missed = sum(Fraction(1, n*comb(n-1, s.bit_count()))
                         for s, valid in enumerate(old) if valid and not s >> u & 1)
            assert expected(new, n+1) == Fraction(n+1, n)*expected(old, n) + (n+1)*missed
            dominated = any(v != u and all(d[v][w] <= 1 for w in range(n) if d[u][w] <= 1)
                            for v in range(n))
            assert dominated == (missed == 0)


if __name__ == '__main__':
    tested = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for code in range(1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if code >> i & 1]
            d = distances(n, edges)
            if n in d[0]:
                continue
            for u in range(n):
                check(n, edges, d, u)
                tested += 1
    print(f'{tested} rooted connected labeled graphs, all three models')
