"""Two inverse formulas for partial or full streets. Python 3.10+, standard library."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial, perm


def monopoly(P):
    record, total = 0, 1
    for i in P:
        if i > record:
            record = i
            total *= i
    return total


@lru_cache(None)
def backgammon(n, P):
    if not P:
        return 1
    total = 0
    for j, v in enumerate(P):
        before = tuple(v if x == n else x for x in P[:j])
        total += backgammon(n-1, before)
    if n not in P:
        total += backgammon(n-1, P)
    return total


def forward(n, m):
    M, B, dx, dy = (Counter() for _ in range(4))
    for pref in product(range(m), repeat=n):
        a = [0]*m
        b = [0]*m
        for car, spot in enumerate(pref, 1):
            j = a.index(0) if a[spot] else spot
            a[j] = car
            if b[spot]:
                b[b.index(0)] = b[spot]
            b[spot] = car
        M[tuple(a)] += 1
        B[tuple(b)] += 1
        dx[sum(a[v] != u for u, v in enumerate(pref, 1))] += 1
        dy[sum(b[v] != u for u, v in enumerate(pref, 1))] += 1
    return M, B, dx, dy


@lru_cache(None)
def partitions(n, r):
    if n == 0 or r == 0:
        return int(n == r)
    return partitions(n-1, r-1)+r*partitions(n-1, r)


def check(n, m):
    M, B, dx, dy = forward(n, m)
    assert len(M) == perm(m, n) and M.keys() == B.keys()
    C = comb(2*n, n)//(n+1)
    for outcome in M:
        h = outcome.index(0) if 0 in outcome else n
        P = outcome[:h]
        assert M[outcome] == monopoly(P)
        assert B[outcome] == backgammon(n, P)
        if m > n and n >= 2:
            assert (M[outcome] == 1) == (h == 0 or P == (1,))
            assert (B[outcome] == 1) == (h == 0 or P == (n,))
            assert (M[outcome] == factorial(n)) == (
                tuple(i for i in P if i != 1) == tuple(range(2, n+1)))
            assert (B[outcome] == C) == (
                P == tuple(range(1, n)) or (h == n and
                P.index(n) >= n-3 and tuple(i for i in P if i < n) == tuple(range(1, n))))
    if m > n:
        low = comb(m-1, n)*factorial(n)+comb(m-2, n-1)*factorial(n-1)
        assert min(M.values()) == min(B.values()) == 1
        assert list(M.values()).count(1) == list(B.values()).count(1) == low
        assert list(M.values()).count(factorial(n)) == m
        assert list(B.values()).count(C) == m-n+min(3, n)
    assert max(M.values()) == factorial(n) and max(B.values()) == C
    coeff = [1]
    for t in range(n):
        coeff = [x*(m-t)+y*t for x, y in zip(coeff+[0], [0]+coeff)]
    assert dx == Counter(dict(enumerate(coeff)))
    assert dy == Counter({n-r: perm(m,r)*partitions(n,r) for r in range(1,n+1)})
    return len(M)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    pairs = [(n,m) for m in range(1,8) for n in range(1,m+1)]
    print(len(pairs), 'sizes,', sum(m**n for n,m in pairs), 'lists,',
          sum(check(n,m) for n,m in pairs), 'outcomes checked under each scheme.')
