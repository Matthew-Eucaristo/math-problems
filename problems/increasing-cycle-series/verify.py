"""Check all finite cells, the algebraic identity and independent initial counts."""

from collections import Counter
from itertools import combinations, product, permutations
from math import comb


def cells(skeleton, allowed, free, exception):
    fixed = [(2 * i + 1, 2 * y + 1) for i, y in enumerate(skeleton)]

    def before(v, w):
        # Distinct intervals are ordered. Two entries in one open interval
        # may have either order but a fixed coordinate cannot repeat.
        return all(a < b or a == b and not a % 2 for a, b in zip(v, w))

    def chain(a, b, c):
        return before(a, b) and before(b, c)

    def safe(v):
        return not any(
            chain(a, b, v) or chain(a, v, b) or chain(v, a, b)
            for a, b in product(fixed, repeat=2)
        )

    gaps = range(0, 2 * len(skeleton) + 1, 2)
    rest = [v for v in product(gaps, repeat=2) if safe(v) and safe(v[::-1])]

    def label(v):
        return "".join(str(i // 2) for i in v)

    assert {label(z) for z in rest} == set(allowed.split())
    assert {
        label(z) for z in rest if not any(before(z, f) or before(f, z) for f in fixed)
    } == set(free.split())
    one = set()
    for triple in product(fixed + rest, repeat=3):
        if not chain(*triple):
            continue
        gaps_used = [label(z) for z in triple if z in rest]
        if len(gaps_used) == 2:
            if gaps_used[0] != gaps_used[1]:
                one.add(tuple(gaps_used))
        elif len(gaps_used) == 3:
            if any(gaps_used.count(z) > 1 and z not in free.split() for z in gaps_used):
                continue
            assert any(set(gaps_used) <= block for block in OUTER)
        else:
            raise AssertionError(triple)
    assert one == exception


def avoid(w):
    lo = mid = max(w, default=0) + 1
    for v in w:
        if v < lo:
            lo = v
        elif v < mid:
            mid = v
        else:
            return False
    return True


def block_table(n):
    for w in permutations(range(n)):
        if not avoid(w):
            continue
        for p in range(n + 1):
            if [v for v in w if v < p] != list(range(p))[::-1]:
                break
            for r in range(n - p + 1):
                tail = w[n - r :]
                if any(v < p for v in tail) or sorted(tail, reverse=True) != list(tail):
                    break
                yield p, r, n - p - r


def cat_power(k, d):
    return k * comb(2 * d + k, d) // (2 * d + k)


def count_triples(n):
    # Insert all cycles by increasing minimum and prune forbidden subsequences.
    w = [None] * n
    counts = Counter()

    def visit(left, t):
        if not left:
            counts[t] += 1
            return
        i, *rest = left
        for k in range(3):
            for extra in combinations(rest, k):
                cycle = (i,) + extra
                for a, b in zip(cycle, cycle[1:] + cycle[:1]):
                    w[a] = b
                if avoid([v for v in w if v is not None]):
                    visit([v for v in rest if v not in extra], t + (k == 2))
                for a in cycle:
                    w[a] = None

    visit(list(range(n)), 0)
    return counts


def series(n):
    # Separate original counts of the two kinds of non-involution.
    one = two = 0
    for p in range(n // 2 + 1):
        for d in range(n // 2 + 1):
            m = n - 3 - 2 * p - 2 * d
            if m >= 0:
                one += (
                    (1 if p == 0 else 2) * cat_power(p + 1, d) * comb(m + p + 1, p + 1)
                )
            # p now denotes the total number of edges in the two inner cells.
            m = n - 6 - 2 * p - 2 * d
            if m >= 0:
                two += 2**p * cat_power(p + 3, d) * (m + 1)
    return Counter({0: comb(n, n // 2), 1: one, 2: two})


# Finite polynomial arithmetic after x=y/(1+y^2).
def mul(*args):
    v = [1]
    for a in args:
        t = [0] * (len(v) + len(a) - 1)
        for i, b in enumerate(a):
            for j, c in enumerate(v):
                t[i + j] += b * c
        v = t
    return v


def plus(*args):
    v = [sum(t) for t in zip(*[a + [0] * (max(map(len, args)) - len(a)) for a in args])]
    while len(v) > 1 and not v[-1]:
        v.pop()
    return v


def algebra():
    # h=1+y², l=h-y, r=1-y². inv=(1+y)*h/r,
    # single=y³*(1-y+2y²)/(l²*(1-y)), double=y⁶/(r*l²).
    h, l, r, y = [1, 0, 1], [1, -1, 1], [1, 0, -1], [0, 1]
    a = [1, 1]
    numerator = plus(mul(a, h, l, l), mul(y, y, y, [1, -1, 2], a), [0] * 6 + [1])

    def homogenize(coeffs):
        return plus(*(mul([b], *[y] * i, *[h] * (3 - i)) for i, b in enumerate(coeffs)))

    # Target numerator h*A - r*B, denominator 2*y*r*l².
    assert plus(mul([2], y, numerator), mul(r, homogenize([1, 1, 2, -3]))) == mul(
        h, homogenize([1, 3, -2, -7])
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    OUTER = [{"02", "03", "13"}, {"20", "30", "31"}]
    cells([1, 2, 0], "02 03 11 13 20 22 30 31", "03 30", {("20", "31")})
    OUTER = [{"05", "06", "16"}, {"50", "60", "61"}]
    cells([3, 2, 5, 4, 0, 1], "05 06 13 16 22 31 35 44 50 53 60 61", "06 60", set())
    algebra()
    for n in range(9):
        table = Counter(block_table(n))
        for p in range(n + 1):
            for r in range(n - p + 1):
                d = n - p - r
                assert table[p, r, d] == cat_power(p + r + 1, d)
    prefix = [
        1,
        1,
        2,
        4,
        8,
        16,
        33,
        65,
        132,
        255,
        511,
        977,
        1947,
        3709,
        7385,
        14064,
        28036,
        53448,
        106745,
        203800,
        407819,
        779798,
        1563279,
        2993406,
        6010755,
        11524248,
        23174095,
        44481642,
        89561989,
        172084496,
        346875183,
        667088545,
        1346011172,
        2590656519,
        5231929831,
    ]
    for n, a in enumerate(prefix):
        c = series(n)
        assert c.total() == a, (n, c, a)
        if n <= 12:
            assert c == count_triples(n), (n, c, count_triples(n))
    print(
        "Both grids, the polynomial identity, restricted permutations through 8, direct counts through 12, 35 OEIS terms passed."
    )
