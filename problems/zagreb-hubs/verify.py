"""Rational constants for all q, then the sharp tricyclic result for a = 1."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def constants():
    s, r = 50000, Q(1, 250)
    x, y, p = Q(34, 100), Q(7, 10), Q(24, 100)
    for z in (x, y):
        assert z/(Q(1, 4)+z*z) < Q(19, 20)
    assert 3*x*(s-1)-3 > s+Q(s, 5000)
    assert (y+r)*s < s-2
    t = (1+2*r)/s+r*r
    assert t < Q(1, 20000)
    assert max(t/p, 2*y*y*t/p**2) < Q(1, 100)
    assert 25*(1+Q(4, 5000)) < 26
    assert 9*Q(26, s) < 2*(1-Q(26, s))**2
    assert (1-Q(26, s))*(1-r/2) > Q(9, 10)
    assert 18/p == 75
    assert (y*y+(1-y)**2)*18/p**2/(1-75*r*r) < 182
    assert 182*r < Q(9, 10)


def comparable(n, edges):
    neigh = [set() for _ in range(n)]
    for i, j in edges:
        neigh[i].add(j)
        neigh[j].add(i)
    reached = {0}
    for _ in range(n):
        reached |= set().union(*(neigh[i] for i in reached))
    return len(reached) == n and all(
        j in neigh[i] or neigh[i].isdisjoint(neigh[j])
        or neigh[i] <= neigh[j] or neigh[j] <= neigh[i]
        for i in range(n) for j in range(i))


def bases():
    """Each item gives the core order, edges, and one maximal support for leaves."""
    return [
        (4, list(combinations(range(4), 2)), (0, 1, 2, 3)),
        (5, [(0, 1)]+[(i, j) for i in (0, 1) for j in (2, 3, 4)], (0, 1, 2)),
        (5, [(0, 1)]+[(i, j) for i in (0, 1) for j in (2, 3)]+[(2, 4), (3, 4)], (0, 1, 2)),
        (6, [(0, 1), (0, 2), (1, 3), (2, 3), (0, 4), (3, 4), (1, 5), (2, 5)], (0, 1)),
        (6, [(i, j) for i in (0, 1) for j in (2, 3, 4, 5)], (0, 2)),
    ]


def check_bases():
    """Enumerate all high vertex pairs and the unordered pairs met by degree-two vertices."""
    seen = set()
    count = 0
    for h in range(2, 5):
        pairs = list(combinations(range(h), 2))
        for r in range(min(len(pairs), h+2)+1):
            for internal in combinations(pairs, r):
                t = h+2-r
                for ext in combinations_with_replacement(pairs, t):
                    degree = Counter(v for edge in internal+ext for v in edge)
                    if any(degree[v] < 3 for v in range(h)):
                        continue
                    e = list(internal)+[(i, h+j) for j, pair in enumerate(ext) for i in pair]
                    n = h+t
                    if not comparable(n, e):
                        continue
                    isos = [(idx, p, support) for idx, (b, edges, support) in enumerate(bases())
                            if b == n for p in permutations(range(n))
                            if {tuple(sorted((p[i], p[j]))) for i, j in e} == set(edges)]
                    assert isos
                    seen.add(isos[0][0])
                    for size in range(n+1):
                        for a in combinations(range(n), size):
                            if comparable(n+size, e+[(i, n+j) for j, i in enumerate(a)]):
                                assert any({p[i] for i in a} <= set(support)
                                           for _, p, support in isos)
                                count += 1
    assert seen == set(range(5))
    print('Five core types cover', count, 'passing core and support cases.')


def minors(n, edges, leaves, numerator=None, scale=20):
    """Leading minors after leaf elimination by fraction-free symmetric elimination."""
    s = n+sum(leaves)+3
    if numerator is None:
        numerator = 5*s*s+10*s+272
    degrees = list(leaves)
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
    a = [[0]*n for _ in range(n)]
    for i, w in enumerate(leaves):
        a[i][i] = numerator**2-scale**2*w*degrees[i]**2
    for u, v in edges:
        i, j = sorted((u, v))
        a[i][j] = -numerator*scale*degrees[i]*degrees[j]
    prev = 1
    for i in range(n):
        val = a[i][i]
        yield val
        assert val
        for j in range(i+1, n):
            for k in range(j, n):
                a[j][k], rem = divmod(a[j][k]*val-a[i][j]*a[i][k], prev)
                assert rem == 0
        prev = val


def book_check():
    """The two parity polynomials have degree at most eight."""
    for odd in (0, 1):
        values = []
        for t in range(9):
            s = 18+odd+2*t
            x, y = s//2, (s+1)//2
            z = 5*s*s+10*s+272
            f = (z**2-400*x*x*(x+8))*(z**2-400*y*y*(y+8))-(20*x*y*(z+240))**2
            values.append(f)
        assert values[0] < 0
        while values:
            assert values[0] <= 0
            values = [y-x for x, y in zip(values, values[1:])]


@lru_cache(None)
def simplex(d, b):
    if d == 1:
        return tuple((i,) for i in range(b+1))
    return tuple((i,)+j for i in range(b+1) for j in simplex(d-1, b-i))


def coefficients(table, d, m):
    """Successive forward differences on axes of a total-degree simplex."""
    for j in range(d):
        old, table = table, {}
        for v in simplex(d, m):
            if v[j]:
                continue
            keys = [v[:j]+(i,)+v[j+1:] for i in range(m-sum(v)+1)]
            a = [old[t] for t in keys]
            for t in keys:
                table[t] = a[0]
                a = [y-x for x, y in zip(a, a[1:])]
    return table


def families():
    complete, book, diamond, square, bipartite = bases()
    yield *complete, None
    for k in range(3):
        # The two interchangeable carriers 0,1 are in decreasing leaf order.
        order = (0, 1)[:k]+(2,)+(0, 1)[k:]
        yield *book[:2], order, 2
        yield *diamond[:2], order, None
    yield *square, None
    yield *bipartite, None
    yield *bipartite[:2], bipartite[2][::-1], None


def counts(n, order, start, gaps):
    a = [0]*n
    if start is not None:
        a[start] += 1
    for i, u in enumerate(order):
        a[u] += sum(gaps[i:])
    return a


def certify(n, e, order, start):
    d = len(order)
    table = {v: tuple(minors(n, e, counts(n, order, start, v))) for v in simplex(d, 4*n)}
    for k in range(1, n+1):
        base = {v: a[k-1] for v, a in table.items() if sum(v) <= 4*k}
        assert set(base) == set(simplex(d, 4*k))
        coeff = coefficients(base, d, 4*k)
        if n == k == 4:
            limits = (3, 8, 1, 1)
            for j, shift in enumerate(limits):
                for v in coeff:
                    value = sum(comb(shift, i)*coeff[v[:j]+(v[j]+i,)+v[j+1:]]
                                for i in range(min(4*k-sum(v), shift)+1))
                    assert value > 0 or (value == 0 and sum(v))
            for v in product(*(range(b) for b in limits)):
                if n+sum(counts(n, order, start, v)) >= 15:
                    assert table[v][-1] > 0
        else:
            assert coeff[(0,)*d] > 0 and min(coeff.values()) >= 0
    return len(table), sum(len(simplex(d, 4*k)) for k in range(1, n+1))


def all_allocations(h, count):
    if h == 1:
        yield (count,)
        return
    for i in range(count+1):
        for other in all_allocations(h-1, count-i):
            yield (i,)+other


def small(n):
    size, e, _ = bases()[0]
    best = ((n-3)//2, (n-4)//2, 0, 0)
    scale = 10**8
    lo, hi = 0, n**3*scale
    while hi-lo > 1:
        mid = (lo+hi)//2
        if all(v > 0 for v in minors(size, e, best, mid, scale)):
            hi = mid
        else:
            lo = mid
    # Choose a slightly lower rational cutoff and require a negative minor.
    cut = lo-1
    assert any(v < 0 for v in minors(size, e, best, cut, scale))
    total = 0
    for b, edges, support in bases():
        if b > n:
            continue
        for loads in all_allocations(len(support), n-b):
            if b == 4 and tuple(sorted(loads, reverse=True)) == best:
                continue
            leaves = [0]*b
            for i, v in enumerate(support):
                leaves[v] = loads[i]
            assert all(x > 0 for x in minors(b, edges, leaves, cut, scale))
            total += 1
    return total


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    constants()
    check_bases()
    book_check()
    cases = [certify(*row) for row in families()]
    print(len(cases), 'orders,', sum(a for a, _ in cases), 'grid points,',
          sum(b for _, b in cases), 'Newton coefficients')
    print('Orders 4 through 14:', sum(small(n) for n in range(4, 15)), 'comparisons')
