from itertools import combinations, permutations
from math import gcd, prod
from random import Random


def minors(rows, size):
    for omitted in range(size):
        columns = [i for i in range(size) if i != omitted]
        total = 0
        for order in permutations(columns):
            inversions = sum(i > j for i, j in combinations(order, 2))
            total += (-1)**inversions * prod(row[j] for row, j in zip(rows, order))
        yield total


def determinant(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    sign = prev = 1
    for j in range(n-1):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            sign *= -1
            a[pivot], a[j] = a[j], a[pivot]
        for i in range(j+1, n):
            for t in range(j+1, n):
                value = a[i][t]*a[j][j] - a[i][j]*a[j][t]
                a[i][t], remainder = divmod(value, prev)
                assert remainder == 0
        prev = a[j][j]
    return sign*a[-1][-1]


def fundamental_cycles(n, edges):
    for tree in combinations(range(len(edges)), n-1):
        adj = [[] for _ in range(n)]
        for j, e in enumerate(tree):
            u, v = edges[e]
            adj[u].append((v, j, 1))
            adj[v].append((u, j, -1))
        paths = {0: [0]*(n-1)}
        pending = [0]
        while pending:
            u = pending.pop()
            for v, j, sign in adj[u]:
                if v not in paths:
                    paths[v] = paths[u][:]
                    paths[v][j] = sign
                    pending.append(v)
        if len(paths) < n:
            continue
        other = [e for e in range(len(edges)) if e not in tree]
        coeffs = []
        for e in other:
            u, v = edges[e]
            coeffs.append([a-b for a, b in zip(paths[u], paths[v])])
        yield tree, other, coeffs


def check(n, edges, slopes, rng):
    size = n-1
    assert len(edges) == 2*n-3
    identity = [[int(i == j) for j in range(size)] for i in range(size)]
    ideals = set()
    trees = checks = 0
    for tree, other, coeffs in fundamental_cycles(n, edges):
        trees += 1
        x = [slopes[e] for e in tree]
        y = [slopes[f] for f in other]
        rows = [[v*(a-b) for v, a in zip(row, x)] for row, b in zip(coeffs, y)]
        values = list(minors(rows, size))
        ideals.add(gcd(*values))
        upper = [[-b*v for v in row] + [-v for v in row] for row, b in zip(coeffs, y)]
        lower = [[a*v for v in row] + row for row, a in zip(identity, x)]
        for j, unit in enumerate(identity):
            det = determinant([unit+[0]*size]+upper+lower)
            assert det == (-1)**j * values[j]
            checks += 1
        p, q = [[rng.randint(-8, 8) for _ in x] for _ in range(2)]
        det = determinant([p+q]+upper+lower)
        assert det == sum((-1)**j*(p[j]-q[j]*x[j])*values[j] for j in range(size))
        checks += 1
    assert len(ideals) == 1
    return trees, checks


if __name__ == "__main__":
    rng = Random(410)
    graphs = [
        (2, [(0, 1)], 1),
        (3, [(0, 1), (1, 2), (2, 0)], 3),
        (4, list(combinations(range(4), 2))[:-1], 8),
        (5, list(combinations(range(4), 2))+[(0, 4)], 16),
        (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3),
             (0, 3), (1, 4), (2, 5)], 75),
    ]
    total = 0
    for n, edges, count in graphs:
        tests = [[0]*len(edges), list(range(len(edges)))]
        tests += [[rng.randint(-6, 6) for _ in edges] for _ in range(10)]
        for slopes in tests:
            oriented = [e if rng.randrange(2) else e[::-1] for e in edges]
            trees, checks = check(n, oriented, slopes, rng)
            assert trees == count
            total += checks
    print(sum(c for _, _, c in graphs), "spanning trees across", len(graphs), "graphs")
    print(total, "cofactor checks passed, gcd independent of tree in all 60 trials")
