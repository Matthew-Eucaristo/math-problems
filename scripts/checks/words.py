"""Exact finite tests for word and enumeration questions. Python 3.10+.

References in the printed output are arXiv identifiers. All counts here
are recomputed locally from the definitions. No network or packages needed.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import factorial, prod


def palindrome_witness(n, length):
    @cache
    def cost(w):
        if not w:
            return 0
        return 1 + min(cost(w[:j]) for j in range(len(w)) if w[j:] == w[j:][::-1])

    # Complementation permits a leading zero. Breadth first, keeping only
    # valid prefixes. At the first success a witness factor must be a suffix.
    level = [""]
    for m in range(1, length+1):
        level = [p+c for p in level for c in ("01" if p else "0") if cost(p+c) <= n]
        for p in level:
            for j in range(m):
                if cost(p[j:]) == 2*n-1:
                    return m, p, j
    raise AssertionError("No witness through the proposed minimum")


def check_palindromes():
    for n, word in [(2, "0010011"), (3, "01101011001011")]:
        m, p, j = palindrome_witness(n, len(word))
        assert (m, p) == (len(word), word)
        print("2612.34732 §5 | n =", n, "minimum", m, "word", p, "suffix", p[j:])


def partitions(n, cap):
    if not n:
        yield ()
    for x in range(min(cap, n), 0, -1):
        for tail in partitions(n-x, x):
            yield (x,) + tail


def removable(shape):
    for i, x in enumerate(shape):
        if i+1 == len(shape) or x > shape[i+1]:
            yield i, x, shape[:i] + ((x-1,) if x > 1 else ()) + shape[i+1:]


@cache
def census(shape):
    vals = [census(t) for _, _, t in removable(shape)]
    return (1,) + tuple(map(sum, zip(*vals)))


def check_census():
    def transpose(p):
        return tuple(sum(y >= j for y in p) for j in range(1, p[0]+1))

    classes = [p for p in partitions(25, 25) if p <= transpose(p)]
    assert all(census(p) == census(transpose(p)) for p in classes)
    assert len(classes) == len(set(map(census, classes))) == 985
    print("2612.31679 Remark 10 | n = 25, 985 transpose classes, 985 removal vectors")


@cache
def specht(e, shape):
    if not shape:
        return Counter({0: 1})
    add = [(i, x+1) for i, x in enumerate(shape+(0,)) if i == 0 or x < shape[i-1]]
    rem = list(removable(shape))
    out = Counter()
    for i, x, t in rem:
        def eligible(j, y):
            return j > i and (y-j-x+i) % e == 0
        score = sum(eligible(j, y) for j, y in add) - sum(eligible(j, y) for j, y, _ in rem)
        for k, c in specht(e, t).items():
            out[k+score] += c
    return out


def test_poly(c, e, log_concave):
    step = 2 if e == 2 else 1
    assert all((j-min(c)) % step == 0 for j in c)
    vals = [c[i] for i in range(min(c), max(c)+1, step)]
    i = vals.index(max(vals))
    assert vals == sorted(vals[:i]) + sorted(vals[i:], reverse=True)
    if log_concave:
        assert all(vals) and all(x*z <= y*y for x, y, z in zip(vals, vals[1:], vals[2:]))


def check_specht():
    cases = [0, 0, 0]
    for e in range(2, 9):
        for n in range(1, 17):
            poly = Counter()
            for p in partitions(n, n):
                q = specht(e, p)
                hook = all(x == 1 for x in p[1:])
                special = len(p) == 2 and (p[0]-p[1]+1) % e == 0
                if e == 2 or hook or special:
                    test_poly(q, e, True)
                    cases[1+(e != 2)] += 1
                for i, v in q.items():
                    for j, w in q.items():
                        poly[i+j] += v*w
            assert sum(poly.values()) == factorial(n)
            test_poly(poly, e, e == 2)
            cases[0] += 1
    assert cases == [112, 914, 858]
    print("2612.40405 Conj. 1 | 112 degree distributions, 2 ≤ e ≤ 8, 1 ≤ d ≤ 16")
    print("2612.40405 Conj. 2 | 914 shapes at e = 2, 858 shape-modulus pairs at e ≥ 3")


def erase(p, j):
    # Successor maps on zero-based labels. Skip the deleted entry in its cycle.
    return tuple(k-(k > j) for i, y in enumerate(p) if i != j for k in [p[j] if y == j else y])


def check_cycle_wilf():
    @cache
    def smaller(p):
        if len(p) == 6:
            return {p}
        return set.union(*(smaller(erase(p, j)) for j in range(len(p))))

    def canonical(p):
        inv = tuple(p.index(i) for i in range(len(p)))

        def rev(x):
            return tuple(len(p)-1-i for i in x[::-1])
        return min(p, inv, rev(p), rev(inv))

    candidates = {canonical(p) for p in permutations(range(6))}
    assert len(candidates) == 230
    counts = []
    for n, expected in [(7, 8), (8, 79)]:
        seen = Counter()
        for p in permutations(range(n)):
            seen.update(smaller(p))
        counts.append({p: factorial(n)-seen[p] for p in candidates})
        distinct = len({tuple(v[p] for v in counts) for p in candidates})
        assert distinct == expected
        print("2612.29990 Q7.1 | 230 orbits, host sizes through", n, "distinct counts", distinct)

    top = (1, 0, 3, 2)
    middle = {erase(top, j) for j in range(4)}
    assert len(middle) == 2 and all((0, 1) in {erase(p, j) for j in range(3)} for p in middle)
    print("2612.29990 §7 | μ((1)(2), (1,2)(3,4)) =", -(1-len(middle)))


def check_pivot():
    # At n=5, the two paths at (area,bounce)=(3,4) have the same first
    # two zero-row slots. Enumerate all remaining slot and jump choices.
    rows = []
    for heights in product(range(1, 6), repeat=5):
        if tuple(sorted(heights)) != heights or any(v <= j for j, v in enumerate(heights)):
            continue
        q, y, pts = 5, 0, []
        while q:
            p = sum(v < q for v in heights)
            pts.extend((heights[j]-q+j-p, y) for j in range(p, q))
            q, y = p, y+1
        if tuple(map(sum, zip(*pts))) != (3, 4):
            continue
        assert [y for x, y in pts] == [0, 0, 1, 1, 2] and heights[-2] == 5
        row = set()
        for slots in permutations([2, 3, 4]):
            a, b, c = [s-x-y for s, (x, y) in zip(slots, pts[2:])]
            if min(a, b, c) < 0:
                continue
            for r in range(c+1):
                row ^= {tuple(sorted(filter(bool, [a, b, r, c-r]), reverse=True))}
        rows.append((heights, row))
    assert len(rows) == 2 and rows[1] == ((2, 3, 3, 5, 5), {(3,), (2, 1)})
    assert rows[0][1] ^ rows[1][1] == {(1, 1, 1)}
    print("2612.37690 Q2 | heights (2,3,3,5,5) have row {3,21}, pivot 111")


def check_ratios():
    vals = []
    for n in [1, 2, 4, 5]:
        z = Fraction(factorial(4*n), factorial(2*n)*factorial(n)*prod(n+3*k for k in range(1, n+1)))
        assert z.denominator == 1
        vals.append(z.numerator)
    assert vals == [3, 21, 1485, 13338]
    print("2612.38078 §5 | a_n / 3^n for n = 1,2,4,5", vals)

    def permanent(a):
        return sum(prod(a[i][j] for i, j in enumerate(p)) for p in permutations(range(3)))

    a = [[Fraction(2, 3) if i == j else Fraction(1, 6) for i in range(3)] for j in range(3)]
    # Each distinct base 1-a_ij occurs 3 or 6 times. Combine exponents
    # before exponentiating, so no floating-point root is needed.
    denom = Fraction(1, 3) * Fraction(5, 6)**5
    uniform = permanent([[Fraction(1, 3)]*3]*3) / Fraction(2, 3)**6
    assert permanent(a) == Fraction(13, 36)
    assert permanent(a)/denom > uniform == Fraction(81, 32)
    print("2612.40351 §11 Q3 | permanent", permanent(a), "ratio", permanent(a)/denom,
          "uniform", uniform)


if __name__ == "__main__":
    check_ratios()
    check_pivot()
    check_palindromes()
    check_census()
    check_specht()
    check_cycle_wilf()
