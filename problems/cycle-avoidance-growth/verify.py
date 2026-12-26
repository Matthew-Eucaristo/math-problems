"""Independent finite checks for the cycle-avoidance growth estimates."""
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import comb, factorial


def cycles(p):
    left = set(range(len(p)))
    while left:
        i = min(left)
        c = []
        while i in left:
            left.remove(i)
            c.append(i)
            i = p[i]
        yield tuple(c)


def standardized(c):
    order = sorted(c)
    return tuple(order.index(x) for x in c)


def erase(p, j):
    # Bypass the deleted letter in the successor map.
    return tuple(k-(k > j) for i, x in enumerate(p) if i != j
                 for k in [p[j] if x == j else x])


@cache
def restrictions(p, m):
    if len(p) == m:
        return frozenset([p])
    return frozenset().union(*(restrictions(erase(p, j), m) for j in range(len(p))))


def cyclic_perm(c):
    p = [0]*len(c)
    for u, v in zip(c, c[1:] + c[:1]):
        p[u] = v
    return tuple(p)


def components(p):
    return tuple(cyclic_perm(standardized(c)) for c in cycles(p))


def direct():
    # Verify the sufficient condition for avoidance on every pattern
    # of order 2..4, including every choice of interlacing of its cycles.
    patterns = [(p, components(p)) for m in range(2, 5) for p in permutations(range(m))]
    pair = (1, 0, 3, 2)
    for n in range(8):
        avoided = lower = 0
        for p in permutations(range(n)):
            cs = components(p)
            by_size = {m: restrictions(p, m) for m in range(2, 5)}
            for s, parts in patterns:
                hit = sum(any(t in restrictions(c, len(t)) for t in parts) for c in cs)
                if hit < len(parts):
                    assert s not in by_size[len(s)]
                if s == pair:
                    lower += hit < 2
                    avoided += s not in by_size[4]
        assert lower == 1 + sum(comb(n, j)*factorial(j-1) for j in range(2, n+1))
        print("n =", n, "two transpositions, lower bound", lower, "actual", avoided)


def check_tail():
    for r in range(1, 9):
        @cache
        def prob(h, n):
            if h < 0:
                return Fraction(0)
            if not n:
                return Fraction(1)
            return sum(prob(h-(j > r), n-j) for j in range(1, n+1)) / n

        for n in range(1, 51):
            harmonic = sum(Fraction(1, j) for j in range(1, n+1))
            assert sum(prob(0, j) for j in range(n)) <= 4*r
            for h in range(1, 6):
                assert n*prob(h, n) <= 5*r*(2 + harmonic)**(h-1)


if __name__ == "__main__":
    direct()
    check_tail()
    for n in (20, 100, 1000):
        # Terms with j>=2 use s=n-j isolated fixed points.
        ratio = Fraction(1, factorial(n-1)) + sum(
            Fraction(n, factorial(s)*(n-s)) for s in range(n-1))
        print(n, "lower bound divided by (n-1)!", float(ratio))
