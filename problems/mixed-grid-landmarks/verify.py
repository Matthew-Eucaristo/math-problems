"""Independent mixed distance vectors versus compressed matrix counts."""
from fractions import Fraction
from itertools import combinations, product
from functools import cache
from math import comb


@cache
def full(r, s, k):
    return sum((-1)**(r-i+s-j) * comb(r, i)*comb(s, j)*comb(i*j, k)
               for i in range(r+1) for j in range(s+1))


@cache
def direct_indec(r, s, k):
    if k < max(r, s) or k > r*s:
        return 0
    return full(r, s, k) - sum(
        direct_indec(i, j, h)*full(r-i, s-j, k-h)
        for i in range(1, r) for j in range(1, s) for h in range(1, k))


def formula(a, b, k):
    return sum(comb(a-2, r-2)*comb(b-2, s-2)*
               (2*direct_indec(r, s, k)-full(r, s, k))
               for r in range(2, a+1) for s in range(2, b+1))


def direct(a, b):
    points = list(product(range(a), range(b)))
    rows = [[abs(x-i)+abs(y-j) for x, y in points] for i, j in points]
    objects = rows + [[min(u, v) for u, v in zip(rows[i], rows[j])]
                      for i, j in combinations(range(len(points)), 2) if rows[i][j] == 1]
    masks = {sum(1 << i for i, (x, y) in enumerate(zip(row, other)) if x != y)
             for row, other in combinations(objects, 2)}
    minimal = [m for m in masks if not any(z != m and z & m == z for z in masks)]
    out = [0]*(a*b+1)
    for s in range(1 << (a*b)):
        if all(s & m for m in minimal):
            out[s.bit_count()] += 1
    return out


if __name__ == '__main__':
    for a, b in [(2, 2), (2, 3), (3, 3), (3, 4), (3, 5), (4, 4), (2, 8), (4, 5)]:
        n = a*b
        counts = direct(a, b)
        assert counts == [formula(a, b, k) for k in range(n+1)], (a, b, counts)
        mean = sum(Fraction(n, n-k)*(1-Fraction(counts[k], comb(n, k))) for k in range(n))
        print(a, b, 'resolving sets:', sum(counts), 'mean:', mean)
