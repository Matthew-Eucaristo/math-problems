"""Check both chain conventions and certify small gaps using integer pivots."""
from itertools import combinations, product
from math import comb
from collections import Counter


def paths(n):
    for ups in combinations(range(2*n), n):
        # The j-th up-step must occur by position 2j-1 (one-based).
        if all(i <= 2*j for j, i in enumerate(ups)):
            yield sum(1 << i for i in ups)


def transition(x, i, j, n):
    # Use actual prefix heights here, independently of the enumeration.
    if (x >> i ^ x >> j) & 1:
        y = x ^ (1 << i) ^ (1 << j)
        level = 0
        for k in range(2*n):
            level += 1 if y >> k & 1 else -1
            if level < 0:
                return x
        return y
    return x


def psd_nullity(matrix):
    """Fraction-free symmetric elimination with a zero-row check."""
    a = [row[:] for row in matrix]
    size, last, zeros = len(a), 1, 0
    for k in range(size):
        pivot = a[k][k]
        assert pivot >= 0
        if pivot == 0:
            assert not any(a[k][k:])
            zeros += 1
            continue
        for i in range(k+1, size):
            for j in range(i, size):
                q, r = divmod(pivot*a[i][j] - a[k][i]*a[k][j], last)
                assert r == 0
                a[i][j] = q
        last = pivot
    return zeros


def check(n):
    words = list(paths(n))
    N = len(words)
    assert N == comb(2*n, n)//(n+1)
    indices = range(2*n)
    lap = []
    for x in words:
        undirected = Counter(transition(x, i, j, n) for i, j in combinations(indices, 2))
        ordered = Counter(transition(x, i, j, n) for i, j in product(indices, repeat=2))
        assert set(undirected) <= set(words) and set(ordered) <= set(words)
        degree = sum((x ^ y).bit_count() == 2 for y in words)
        row = [degree if x == y else -int((x ^ y).bit_count() == 2) for y in words]
        for y, ell in zip(words, row):
            assert comb(2*n, 2)*(x == y) - undirected[y] == ell
            assert (2*n)**2*(x == y) - ordered[y] == 2*ell
        lap.append(row)
    left = [((x >> 1) & 1) - ((x >> 2) & 1) for x in words]
    right = [((x >> (2*n-3)) & 1) - ((x >> (2*n-2)) & 1) for x in words]
    for f in (left, right):
        assert any(f) and not sum(f)
        for row, v in zip(lap, f):
            assert sum(a*b for a,b in zip(row, f)) == n*v
    assert (left == right or left == [-v for v in right]) == (n == 2)
    if n <= 6:
        centered = [[N*(x-n*(i == j))+n for j,x in enumerate(row)]
                    for i,row in enumerate(lap)]
        nullity = psd_nullity(centered)
        assert nullity == 2 + (n >= 3)
        result = f'exact gap {n}, multiplicity {nullity-1}'
    else:
        result = 'normalizations and eigenvectors only'
    print(f'n={n}, {N} paths, {sum(lap[i][i] for i in range(N))//2} edges, {result}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n in range(2, 8):
        check(n)
