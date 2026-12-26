"""Exact block counts vs distances from graph search, including every subset on small grids."""
from collections import deque
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb


@cache
def full(r, s, k):
    return sum((-1)**(r+s-i-j)*comb(r, i)*comb(s, j)*comb(i*j, k)
               for i in range(r+1) for j in range(s+1))


@cache
def indecomposable(r, s, k):
    if k < max(r, s) or k > r*s:
        return 0
    return full(r, s, k) - sum(
        indecomposable(i, j, t)*full(r-i, s-j, k-t)
        for i in range(1, r) for j in range(1, s) for t in range(1, k))


def counts(a, b, k):
    if min(a, b) == 1:
        n = a*b
        v = comb(n, k) if n == 1 or k >= 2 else (2 if k == 1 else 0)
        e = comb(n, k) if n <= 2 else v
        m = comb(n, k) if n == 1 else (comb(n-2, k-2) if k >= 2 else 0)
        return v, e, m
    v = 2*(comb(a-2, k-2)+comb(b-2, k-2)) if k >= 2 else 0
    m = 0
    for r, s in product(range(2, a+1), range(2, b+1)):
        c = 2*indecomposable(r, s, k)-full(r, s, k)
        x, y = comb(a-2, r-2), comb(b-2, s-2)
        v += c*(x*comb(b, s)+y*comb(a, r)-x*y)
        m += c*x*y
    return v, v, m


def minimal(family):
    result = set()
    for x in sorted(set(family), key=int.bit_count):
        if all(x & y != y for y in result):
            result.add(x)
    return result


def geometric(a, b):
    cells = list(product(range(a), range(b)))
    def mask(f):
        return sum(1 << k for k, p in enumerate(cells) if f(*p))

    whole = (1 << len(cells))-1
    cuts = set()
    for i, j in product(range(1, a), range(1, b)):
        x = mask(lambda r, s: (r < i) == (s < j))
        cuts.update([x, whole ^ x])
    outside, sides = set(), set()
    for d, t in enumerate((a, b)):
        for h in range(t):
            line = mask(lambda *p: p[d] == h)
            if 0 < h < t-1:
                outside.add(whole ^ line)
            else:
                sides.add(line)
    v = minimal(cuts | outside)
    return v, v, minimal(cuts | sides)


def direct(a, b):
    n = a*b
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in (i+1 if i % b != b-1 else n, i+b):
            if j < n:
                adj[i].add(j)
                adj[j].add(i)
    vertices = []
    for i in range(n):
        d = [n]*n
        d[i] = 0
        queue = deque([i])
        while queue:
            j = queue.popleft()
            for k in adj[j]:
                if d[k] == n:
                    d[k] = d[j]+1
                    queue.append(k)
        vertices.append(d)
    edges = [[min(x, y) for x, y in zip(vertices[i], vertices[j])]
             for i in range(n) for j in adj[i] if i < j]
    return tuple(minimal(sum(1 << j for j, (x, y) in enumerate(zip(p, q)) if x != y)
                         for p, q in combinations(objects, 2))
                 for objects in (vertices, edges, vertices+edges))


def check(a, b):
    n = a*b
    masks = direct(a, b)
    if min(a, b) > 1:
        assert masks == geometric(a, b), (a, b)
    if n > 20:
        return
    target = list(zip(*(counts(a, b, k) for k in range(n+1))))
    means = []
    for clauses, profile in zip(masks, target):
        # For each clause enumerate all its violating subsets, including zero.
        bad = bytearray(1 << n)
        for c in clauses:
            remaining = ((1 << n)-1) ^ c
            subset = remaining
            while True:
                bad[subset] = 1
                if not subset:
                    break
                subset = (subset-1) & remaining
        actual = [0]*(n+1)
        for s, failure in enumerate(bad):
            if not failure:
                actual[s.bit_count()] += 1
        assert tuple(actual) == profile, (a, b, profile, actual)
        means.append(sum(Fraction(n, n-k)*(1-Fraction(actual[k], comb(n, k)))
                         for k in range(n)))
    print(f'{a} x {b}', 'totals', *map(sum, target), 'means', *means)


if __name__ == '__main__':
    for a, b in [(1, n) for n in range(1, 7)]+[(2, 2), (2, 3), (2, 8), (3, 3),
                                              (3, 4), (3, 6), (4, 4), (4, 5)]:
        check(a, b)
    for a in range(2, 10):
        for b in range(a, 10):
            assert direct(a, b) == geometric(a, b), (a, b)
    print('All 36 rectangles with 2 <= a <= b <= 9 pass both minimal-mask tests.')
