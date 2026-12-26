"""Construct permutations, then compute their profiles without using the construction."""
from functools import cache
from itertools import combinations
from math import gcd


def divisors(n):
    return [i for i in range(2, n) if not n % i]


def bases(n):
    ds = divisors(n)
    for size in range(3):
        for roots in combinations(ds, size):
            if len(roots) < 2 or roots[1] % roots[0]:
                yield roots


def witness(n, roots):
    if not roots:
        return tuple(reversed(range(n)))
    if len(roots) == 1:
        k, = roots
        return tuple(i * (n//k) + j for i in reversed(range(k)) for j in range(n//k))
    a, b = roots
    g = gcd(a, b)
    k, ell, t = a//g, b//g, n*g//(a*b)
    h, m = k*t, ell*t
    chains = [list(range(i*m, (i+1)*m)) for i in reversed(range(k))]
    for i in range(1, k):
        r = (i*ell % k)*t
        assert 0 < r < h
        start = chains[i][-1] - (h-r) + 1
        chains[i-1][:r] = range(start, start+r)
        chains[i][-(h-r):] = range(start+r, start+h)
    block = sum(chains, [])
    return tuple(i*len(block) + x for i in reversed(range(g)) for x in block)


def decomposable(p, k):
    """Backtrack over all increasing assignments, quotienting color symmetries."""
    length = len(p)//k

    @cache
    def visit(i, boxes):
        if i == len(p):
            return True
        x = p[i]
        for j, (remaining, last) in enumerate(boxes):
            if j and boxes[j-1] == boxes[j]:
                continue
            if remaining and last < x:
                new = (remaining-1, x if remaining > 1 else -1)
                if visit(i+1, tuple(sorted(boxes[:j] + (new,) + boxes[j+1:]))):
                    return True
        return False

    return visit(0, ((length, -1),)*k)


if __name__ == "__main__":
    for n in (6, 10, 12, 18, 20):
        count = 0
        ds = divisors(n)
        assert all(any(b % a == 0 for a, b in combinations(triple, 2))
                   for triple in combinations(ds, 3))
        for roots in bases(n):
            p = witness(n, roots)
            assert sorted(p) == list(range(n))
            profile = [k for k in ds if decomposable(p, k)]
            assert profile == [k for k in ds if any(k % d == 0 for d in roots)]
            count += 1
        print(n, count)
