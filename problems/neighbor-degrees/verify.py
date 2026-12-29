"""Read profile codes from evaluations on the actual weighted graph."""
from collections import Counter
from fractions import Fraction
from math import prod


def determinant(matrix):
    a = [row[:] for row in matrix]
    sign = previous = 1
    for i in range(len(a)-1):
        if a[i][i] == 0:
            p = next((p for p in range(i+1, len(a)) if a[p][i]), None)
            if p is None:
                return 0
            a[i], a[p] = a[p], a[i]
            sign *= -1
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                val = a[j][k]*a[i][i] - a[j][i]*a[i][k]
                assert val % previous == 0
                a[j][k] = val // previous
        previous = a[i][i]
    return sign*a[-1][-1]


def interpolate(xs, ys):
    out = [Fraction(0)]*len(xs)
    for x, y in zip(xs, ys):
        poly = [Fraction(y)]
        for z in xs:
            if z != x:
                poly = [(b-z*a)/(x-z) for a, b in zip(poly+[0], [0]+poly)]
        out = [a+b for a, b in zip(out, poly)]
    return out  # ascending degree


def truncate(edges):
    ports = [(u, v) for x, y in edges for u, v in ((x, y), (y, x))]
    graph = [[j for j, (x, y) in enumerate(ports)
              if (u == x and v != y) or (u == y and v == x)]
             for u, v in ports]
    return graph


def recover(edges, a):
    g = truncate(edges)
    size = len(g)
    deg = list(map(len, g))
    # Counts per original degree, using only the coefficients of trace(A^2).
    tr = Counter(tuple(sorted((deg[i], deg[j]))) for i in range(size) for j in g[i])
    others = sorted(set(deg) - {a})
    e = {b: tr[tuple(sorted((a, b)))]//2 for b in others}
    M = sum(e.values())
    n, rem = divmod(tr[a, a] + M, a*a)
    assert rem == 0
    digits = {b: (a+1)**i for i, b in enumerate(others)}

    def value(C):
        X = {b: C//digits[b] for b in others}

        def det(s):
            mat = [[int(i == j) for j in range(size)] for i in range(size)]
            for i in range(size):
                for j in g[i]:
                    b, c = deg[i], deg[j]
                    if a in (b, c):
                        mat[i][j] = -(2*s if a == b == c else 1+s*(1-X[b+c-a]))
            return determinant(mat)

        # Degree of the determinant is at most the order of the matrix.
        args = range(size+1)
        p = interpolate(args, [det(s) for s in args])
        assert all(x == 0 for x in p[:M])
        return p[M] * C**n / (2**M * prod(X[b]**e[b] for b in others))

    mult = max(digits.values(), default=1)
    cs = [i*mult for i in range(1, n+2)]
    poly = interpolate(cs, [value(C) for C in cs])
    assert poly[-1] == 1
    codes = []
    for x in range(a*mult + 1):
        while len(poly) > 1:
            q = [poly[-1]]
            for c in reversed(poly[1:-1]):
                q.append(c + x*q[-1])
            if poly[0] + x*q[-1]:
                break
            poly = q[::-1]
            codes.append(x)
    assert len(codes) == n
    # Only here consult the original adjacency lists.
    degree = Counter(v for pair in edges for v in pair)
    expected = sorted(sum(digits.get(degree[y], 0) for edge in edges if x in edge
                          for y in edge if x != y) for x in degree if degree[x] == a)
    assert codes == expected
    print("Degree", a, "codes", codes)


if __name__ == "__main__":
    graphs = [
        [(i, (i+1) % 5) for i in range(5)],
        [(0, i) for i in range(1, 5)] + [(1, 5), (2, 3)],
        [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 5), (1, 6), (3, 7)],
        [(0, i) for i in range(1, 5)] + [(1, i) for i in range(5, 9)]
        + [(2, 5), (3, 6), (4, 7), (4, 8)],
    ]
    for graph in graphs:
        for degree in sorted(set(Counter(v for e in graph for v in e).values())):
            recover(graph, degree)
