"""Check the multiplication in the lifted basis against independent sets."""
from itertools import combinations, product


def table(m, edges):
    w = m+2
    a = {}
    for i, j in product(range(w), repeat=2):
        a[i, j] = (j, j+1)
    for j in range(1, m+1):
        z = w+j-1
        a[0, z] = (j, j+1)
        a[j, z] = (j, -j-1)
        a[z, z] = (0, 1)
    for i, j in edges:
        a[w+i, w+j] = a[w+j, w+i] = (0, 1)
    return a


def valid(a, t):
    w = len(t)+2
    basis = [{i: 1} for i in range(w)]+[{w+i: 1, i+1: v} for i,v in enumerate(t)]
    for x, y in product(basis, repeat=2):
        out = [0]*w
        for i, j in product(x, y):
            if (i, j) in a:
                k, v = a[i, j]
                out[k] += v*x[i]*y[j]
        if sum(v != 0 for v in out) > 1:
            return False
    return True


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    graphs = checks = 0
    for m in range(5):
        pairs = list(combinations(range(m), 2))
        for flags in product((False, True), repeat=len(pairs)):
            edges = [e for e, keep in zip(pairs, flags) if keep]
            a = table(m, edges)
            count = 0
            for t in product((0, 1, -1, 2), repeat=m):
                actual = valid(a, t)
                expected = set(t) <= {0,1} and all(not (t[i] and t[j]) for i,j in edges)
                assert actual == expected
                count += actual
                checks += 1
            graphs += 1
            if all(flags):
                assert count == m+1
                print('Complete graph', m, 'vertices,', count, 'classes')
    print(graphs, 'graphs and', checks, 'lift choices checked')
