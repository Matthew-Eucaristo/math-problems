"""Second tricyclic certificate. Requires SymPy.

Construct the five types separately and work in the ordinary monomial basis.
For small orders, use integer power iteration on the original graph.
"""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json

from sympy import ZZ
from sympy.polys.rings import ring


def types():
    yield 'clique', 4, list(combinations(range(4), 2)), [0, 1, 2, 3]
    yield 'book', 5, [(i, j) for i, j in combinations(range(5), 2) if i < 2], [0, 1, 2]
    for r in (1, 2):
        edges = list(combinations(range(4), 2))
        for w, (a, b) in enumerate([(2, 3)] if r == 1 else [(0, 3), (1, 2)], 4):
            edges.remove((a, b))
            edges.extend([(a, w), (b, w)])
        yield 'split'+str(r), 4+r, edges, [0, 1, 2][:4-r]
    yield 'bipartite', 6, list(product(range(2), range(2, 6))), [0, 2]


def ordinary(n, edges, order, extra, shift):
    dom, *variables = ring(','.join('g'+str(i) for i in range(len(order))), ZZ)
    load = [dom.zero]*n
    if extra:
        load[2] = dom.one
    for i, vertex in enumerate(order):
        load[vertex] += sum(v+t for v, t in zip(variables[i:], shift[i:]))
    s = sum(load)+n+3
    target = 5*s*s+10*s+272
    degree = load[:]
    for i, j in edges:
        degree[i] += 1
        degree[j] += 1
    matrix = [[dom.zero]*n for _ in range(n)]
    for i, j in edges:
        matrix[i][j] = matrix[j][i] = -20*target*degree[i]*degree[j]
    for i in range(n):
        matrix[i][i] = target*target-400*load[i]*degree[i]**2
    # Laplace expansion of the first |mask| rows, using exactly these columns.
    det = {0: dom.one}
    for mask in range(1, 1 << n):
        i = mask.bit_count()-1
        det[mask] = sum((-1)**((mask >> (j+1)).bit_count())
                        * det[mask ^ (1 << j)]*matrix[i][j]
                        for j in range(n) if (mask >> j) & 1)
        if mask & (mask+1) == 0:
            yield det[mask]


def symbolic():
    count = terms = 0
    for name, n, edges, main in types():
        orders = [main]
        if len(main) == 3:
            orders += [[2, 0, 1], [0, 2, 1]]
        if name == 'bipartite':
            orders.append([2, 0])
        for order in orders:
            shifts = [[0]*len(order)]
            if name == 'clique':
                shifts = [[3, 0, 0, 0], [0, 8, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
            for shift in shifts:
                for p in ordinary(n, edges, order, name == 'book', shift):
                    assert min(p.values()) >= 0 and p[(0,)*len(order)] > 0
                    count += 1
                    terms += len(p)
    print(count, 'direct determinant expansions with', terms, 'nonzero terms')


def bracket(n, edges, leaves):
    """Enclose the actual radius by Collatz–Wielandt, including every leaf."""
    graph = list(edges)
    for i, many in enumerate(leaves):
        for _ in range(many):
            graph.append((i, n))
            n += 1
    degree = [0]*n
    for i, j in graph:
        degree[i] += 1
        degree[j] += 1
    entries = [(i, j, degree[i]*degree[j]) for i, j in graph]
    shift = n*n//4
    x = [1]*n
    for k in range(400):
        y = [shift*v for v in x]
        for i, j, z in entries:
            y[i] += z*x[j]
            y[j] += z*x[i]
        if k % 12 == 11:
            values = [Fraction(a, b)-shift for a, b in zip(y, x)]
            low, high = min(values), max(values)
            if high-low < Fraction(1, 10**10):
                return low, high
        x = y
    raise AssertionError('interval too wide')


def balanced(n, index):
    _, m, edges, _ = list(types())[index]
    return bracket(m, edges, [(n-m+1)//2, (n-m)//2])


def direct():
    checks = 0
    for n in range(4, 19):
        best = int(n >= 15)
        lower, _ = balanced(n, best)
        for j, (_, m, edges, carriers) in enumerate(types()):
            if m > n:
                continue
            match = sorted([(n-m+1)//2, (n-m)//2]+[0]*(m-2))
            for loads in combinations(range(n-m+len(carriers)-1), len(carriers)-1):
                markers = (-1,)+loads+(n-m+len(carriers)-1,)
                leaves = [0]*m
                for v, i, h in zip(carriers, markers, markers[1:]):
                    leaves[v] = h-i-1
                assert sum(leaves) == n-m
                if j == best and sorted(leaves) == match and (j == 0 or leaves[2] == 0):
                    continue
                assert bracket(m, edges, leaves)[1] < lower
                checks += 1
    print(checks, 'full matrix comparisons through order 18')


def chart():
    def value(n, i):
        lo, hi = balanced(n, i)
        assert round(lo*10000) == round(hi*10000)
        return round(lo*10000)
    return [[n, value(n, 0), value(n, 1)] for n in range(5, 31)]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    symbolic()
    direct()
    demo = json.loads(Path(__file__).with_name('radii.json').read_text())
    assert demo == chart()
    print('Checked', 2*len(demo), 'rounded radii.')
