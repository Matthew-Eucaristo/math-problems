"""Row-allowable and threshold submatrices. Standard library, exact arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

EXAMPLE = ((2, 0, 1, 0), (0, 1, 1, 1), (1, 1, 0, 0))


def histogram(matrix, threshold=None):
    """Number of nonempty column sets by the number of eligible rows."""
    n = len(matrix[0])
    assert all(len(row) == n and min(row) >= 0 for row in matrix)
    assert threshold is None or threshold > 0
    out = [0]*(len(matrix)+1)
    sums = [0]*len(matrix)
    last = 0
    for k in range(1, 1 << n):
        v = k ^ (k >> 1)
        j = (v ^ last).bit_length()-1
        sign = 1 if v & (1 << j) else -1
        for i, row in enumerate(matrix):
            sums[i] += sign*row[j]
        r = sum(t > 0 for t in sums) if threshold is None else sum(t >= threshold for t in sums)
        out[r] += 1
        last = v
    return out


def total(distribution):
    return sum(((1 << r)-1)*v for r, v in enumerate(distribution))


def row_transform(matrix):
    """Count via the supports of columns and a subset transform on rows."""
    m = len(matrix)
    counts = [0]*(1 << m)
    for col in zip(*matrix):
        counts[sum(1 << i for i, a in enumerate(col) if a > 0)] += 1
    for i in range(m):
        for v in range(1 << m):
            if v & (1 << i):
                counts[v] += counts[v ^ (1 << i)]
    all_pairs = sum((-1)**(m-s.bit_count()) * (1 << (s.bit_count()+counts[s]))
                    for s in range(1 << m))
    return all_pairs-(1 << len(matrix[0]))


def capped(matrix, a):
    """Threshold DP for nonnegative integers."""
    assert isinstance(a, int) and a > 0
    assert all(isinstance(p, int) and p >= 0 for row in matrix for p in row)
    vectors = Counter({(0,)*len(matrix): 1})
    for col in zip(*matrix):
        new = vectors.copy()
        for state, ways in vectors.items():
            new[tuple(min(a, s+x) for s, x in zip(state, col))] += ways
        vectors = new
    out = [0]*(len(matrix)+1)
    for state, ways in vectors.items():
        out[state.count(a)] += ways
    out[0] -= 1
    return out


def brute(matrix, a=None):
    m, n = len(matrix), len(matrix[0])
    distribution = [0]*(m+1)
    for u in range(1, 1 << m):
        for v in range(1, 1 << n):
            sums = [sum(row[j] for j in range(n) if v & (1 << j))
                    for i, row in enumerate(matrix) if u & (1 << i)]
            passes = min(sums) > 0 if a is None else min(sums) >= a
            if passes:
                distribution[u.bit_count()] += 1
    return distribution


def check(p, a):
    dist = histogram(p, a)
    by_size = brute(p, a)
    assert total(dist) == sum(by_size)
    assert all(sum(comb(r, k)*v for r, v in enumerate(dist)) == by_size[k]
               for k in range(1, len(p)+1))
    if a is None:
        assert total(dist) == row_transform(p)
    elif isinstance(a, int):
        assert dist == capped(p, a)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for a in (None, 1, 2, 3, 4):
        freq = histogram(EXAMPLE, a)
        print(a, freq, total(freq))
        check(EXAMPLE, a)
    count = 0
    for m, n, alphabet in [(1, 1, 3), (2, 3, 3), (3, 2, 3), (3, 3, 2)]:
        for values in product(range(alphabet), repeat=m*n):
            p = [values[i*n:(i+1)*n] for i in range(m)]
            for a in (None, 1, 2, 3):
                check(p, a)
                count += 1
    for a in (Fraction(1, 3), Fraction(2, 3), Fraction(7, 6)):
        check([[Fraction(x, 3) for x in row] for row in EXAMPLE], a)
    print(count, 'matrix and predicate pairs, plus three rational thresholds.')
