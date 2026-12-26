"""Exact first-step equations with repeated draws. Python standard library only."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import factorial


def tables(n, edges):
    mat = [[0 if x == y else n for y in range(n)] for x in range(n)]
    for x, y in edges:
        mat[x][y] = mat[y][x] = 1
    for j, row in enumerate(mat):
        for i in range(n):
            if mat[i] is not row:
                d = mat[i][j]
                mat[i] = [min(z, d+x) for z, x in zip(mat[i], row)]
    assert max(map(max, mat)) < n
    return mat, [[min(x, y) for x, y in zip(mat[i], mat[j])] for i, j in edges]


def variance(objects, n):
    # Every subset of an equalizer is an unfinished state.
    maximal = {sum(1 << i for i in range(n) if a[i] == b[i])
               for a, b in combinations(objects, 2)}
    unfinished = set()
    for m in maximal:
        s = m
        while True:
            unfinished.add(s)
            if not s:
                break
            s = (s-1) & m
    return state_variance(unfinished, n)


def state_variance(unfinished, n):
    # Scale the first two raw moments by n! and (n!)^2 respectively.
    scale = factorial(n)

    @cache
    def moments(s):
        if s not in unfinished:
            return 0, 0
        k = s.bit_count()
        successors = [moments(s | (1 << i)) for i in range(n) if not (s >> i) & 1]
        mean, remainder = divmod(n*scale+sum(x for x, _ in successors), n-k)
        assert not remainder
        raw, remainder = divmod(n*scale*(2*mean-scale)+sum(y for _, y in successors), n-k)
        assert not remainder
        return mean, raw

    mean, raw = moments(0)
    return Fraction(raw-mean**2, scale**2)


def family(deg):
    if max(deg) <= 2:
        return 'cycle' if min(deg) == 2 else 'path'
    return 'branch'


def prediction(n):
    if n <= 2:
        return Fraction(0), {'path'}
    path = Fraction(3*(n-2), (n-1)**2)
    cycle = Fraction(n, (n-1)**2) if n % 2 else Fraction(2*n, (n-2)**2)
    return min(path, cycle), {k for v, k in [(path, 'path'), (cycle, 'cycle')]
                             if v == min(path, cycle)}


def connected(n):
    # Order the vertices starting at a root, with every later vertex having
    # a neighbor earlier in the order. This covers every connected graph.
    for choices in product(*(range(1, 1 << j) for j in range(1, n))):
        yield [(i, j) for j, m in enumerate(choices, 1)
               for i in range(j) if (m >> i) & 1]


def coupon_variance(n):
    return sum(Fraction(n*i, (n-i)**2) for i in range(n))


def antichains(pool):
    yield ()
    while pool:
        a, *pool = pool
        for tail in antichains([b for b in pool if a & b != a and a & b != b]):
            yield (a,)+tail


def check_families(n):
    # Specify an increasing family by the antichain of its minimal successes.
    total = 0
    bound = coupon_variance(n)
    for basis in antichains(list(range(1, 1 << n))):
        if not basis:
            continue
        unfinished = {s for s in range(1 << n) if all(s & b != b for b in basis)}
        v = state_variance(unfinished, n)
        sharp = len(basis) == 1 and basis[0].bit_count() >= n-1
        assert v <= bound and (v == bound) == sharp, (n, basis)
        total += 1
    assert total == {2: 4, 3: 18, 4: 166, 5: 7579}[n]
    print(n, total, 'nonconstant increasing families, maximum', bound)


def exhaustive(n):
    best, expected = prediction(n)
    largest = coupon_variance(n)
    found = [Counter(), Counter()]
    total = 0
    for edges in connected(n):
        total += 1
        degree = [0]*n
        for a, b in edges:
            degree[a] += 1
            degree[b] += 1
        kind = family(degree)
        vertices, links = tables(n, edges)
        mixed = variance(vertices+links, n)
        closed = [{i for i, d in enumerate(row) if d <= 1} for row in vertices]
        optional = sum(not any(a <= b for j, b in enumerate(closed) if j != i)
                       for i, a in enumerate(closed))
        assert mixed <= largest and (mixed == largest) == (optional <= 1), (edges, mixed)
        for t, objects in enumerate((vertices, links)):
            v = variance(objects, n)
            assert v >= best and (v == best) == (kind in expected), (edges, t, v)
            if v == best:
                found[t][kind] += 1
    assert all(set(x) == expected for x in found)
    print(n, total, 'ordered encodings, minimum', best, *sorted(expected))


if __name__ == '__main__':
    for n in range(2, 7):
        exhaustive(n)
        if n <= 5:
            check_families(n)
    for n in range(3, 81):
        for cycle in (False, True):
            edges = [(i, i+1) for i in range(n-1)] + ([(n-1, 0)] if cycle else [])
            target = (Fraction(3*(n-2), (n-1)**2) if not cycle else
                      Fraction(n, (n-1)**2) if n % 2 else Fraction(2*n, (n-2)**2))
            for objects in tables(n, edges):
                assert variance(objects, n) == target
            winner = (n == 3 or (cycle == (n % 2 == 1 or n >= 12)))
            assert (target == prediction(n)[0]) == winner
    print('Path and cycle formulas agree with both first-step recursions up to order 80.')
