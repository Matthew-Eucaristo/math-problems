"""Reproduce the counterexamples to Zhang's Conjecture A. Python 3.10+, standard library."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, prod

# A block of order m has 2^(m-1) losing traces. Every product below has
# coefficient sum at most 2^51. Products in this base use exact integer digits.
BITS = 52
X = 1 << BITS


def coeff(poly, degree):
    return (poly >> (degree*BITS)) & (X-1)


def pack(row):
    return sum(x << (j*BITS) for j, x in enumerate(row))


@lru_cache(None)
def losses(m, h):
    return pack(comb(m if j < h else m-1, j) for j in range(m-h+1))


def parameters(total, length, floor=(1, 1)):
    """Nondecreasing (size, threshold) lists. Neither point names nor order affect size."""
    if not length:
        if not total:
            yield ()
        return
    sizes = [total] if length == 1 else range(floor[0], total//length+1)
    for m in sizes:
        for h in range(1, (m+1)//2+1):
            if (m, h) >= floor:
                for tail in parameters(total-m, length-1, (m, h)):
                    yield ((m, h),) + tail


def family_counts(r, k, n, expected, alternative, expected_unused):
    assert n >= 2*k+r and n-r <= 51
    lowest = comb(n, k)+1
    winners = []
    count = 0
    for config in parameters(n, r):
        count += 1
        omitted = coeff(prod(losses(m, h) for m, h in config), k)
        if omitted < lowest:
            lowest, winners = omitted, []
        if omitted == lowest:
            winners.append(config)
    assert lowest == expected
    assert len(alternative) == r and all(m % 2 == 1 for m in alternative)
    assert sum(alternative) == n-1
    # Strict majority on each odd block. The final point is free.
    alt = prod(losses(m, (m+1)//2) for m in alternative)
    assert coeff(alt*(1+X), k) == lowest
    unused = coeff(alt, k-1)
    assert unused == expected_unused

    high = 0
    for config in winners:
        for i, (m, h) in enumerate(config):
            other = prod(losses(a, b) for j, (a, b) in enumerate(config) if j != i)
            # Losing traces containing the distinguished point.
            leader = pack([0]+[comb(m-1, j-1) for j in range(1, h)])
            high = max(high, coeff(other*leader, k))
            if m > 1:
                # Losing traces containing any one fixed ordinary point.
                normal = pack([0]+[comb(m-1 if j < h else m-2, j-1) for j in range(1, m-h+1)])
                high = max(high, coeff(other*normal, k))
    assert high < unused
    print((r, k, n), count, "parameter lists,", lowest, "omitted,", high, "<", unused)
    print("Minimizers", winners)
    if r == 8:
        assert winners == [((3, 2),)*7 + ((4, 2),)]


def direct_eight():
    # Enumerate actual 8-sets for the most economical example. Eight
    # triples occupy points 0,...,23 and the distinguished point is 24.
    histogram = [[0]*25 for _ in range(2)]
    totals = [0, 0]
    for points in combinations(range(25), 8):
        # The first seven triples are the same in both constructions.
        if any(x < 21 and x//3 == y//3 for x, y in zip(points, points[1:])):
            continue
        in_last = sum(x >= 21 for x in points)
        special = points[-1] == 24
        original = in_last >= 3 or (special and in_last >= 2)
        alternative = in_last-int(special) >= 2
        for i, wins in enumerate((original, alternative)):
            if not wins:
                totals[i] += 1
                for x in points:
                    histogram[i][x] += 1
    assert totals == [24057, 24057]
    assert histogram[0] == [7290]*21 + [12393]*3 + [2187]
    assert histogram[1] == [7290]*24 + [17496]
    print("Direct set count", comb(25, 8), "families omit", totals)


def middle_range():
    """A relaxation. Threshold-one blocks become free factors.
    Even majorities separate into one free factor and an odd majority.
    Intermediate blocks are bounded below by sparse lists of coefficients.
    """
    top = 25
    budget = 2*top+1
    parts = []
    for w in range(2, budget+1):
        a, eta = divmod(w, 2)
        if not eta:
            parts.append((w, losses(w+1, a+1)))
        if a >= 2:
            lower = [1, w+1]+[comb(w, j) for j in range(2, a+eta+2)]
            for h in range(2, a+1):
                assert all(c <= coeff(losses(w+1, h), i) for i, c in enumerate(lower))
            parts.append((w, pack(lower)))
        if eta:
            assert losses(w+1, a+1) == (1+X)*losses(w, a+1)

    free = [(1+X)**j for j in range(budget+1)]
    checked = [0]*(top+1)
    hits = [0]*(top+1)

    def visit(start, cost, product, only_triples):
        for r in range(max(9, cost//2), top+1):
            spare = 2*r+1-cost
            omitted = coeff(free[spare]*product, r)
            bound = (r+3)*3**(r-1)
            assert omitted >= bound
            assert (omitted == bound) == (only_triples and spare == 1)
            checked[r] += 1
            hits[r] += int(omitted == bound)
        for j in range(start, len(parts)):
            w, factor = parts[j]
            if cost+w > budget:
                break
            visit(j, cost+w, product*factor, only_triples and w == 2)

    visit(0, 0, 1, True)
    assert hits[9:] == [1]*17
    print("Relaxed profiles at each r from 9 to 25", checked[9:])
    print("Checks", sum(checked))


def main():
    direct_eight()
    family_counts(8, 8, 25, 24057, (3,)*8, 17496)
    family_counts(3, 16, 36, 1164215052, (11, 11, 13), 797945148)
    family_counts(4, 12, 29, 5102125, (7,)*4, 3601500)
    family_counts(5, 10, 26, 350000, (5,)*5, 250000)
    middle_range()
    q = Fraction(10, 9)
    assert Fraction(comb(11, 5), 3**5)*q**16 > Fraction(29, 3)
    assert all(1+Fraction(p, 3) >= q**p for p in range(10))
    print("Exact constants for the large-order proof passed.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    main()
