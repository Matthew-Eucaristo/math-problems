"""Check saturation by brute testing all individual one-cell additions."""
from itertools import combinations
from math import comb


def maxima(n, k):
    patterns = [sum(1 << (n*i+j) for i, j in zip(rows, cols))
                for rows in combinations(range(n), k)
                for cols in combinations(range(n), k)]
    avoiding = {mask for mask in range(1 << (n*n))
                if all(mask & p != p for p in patterns)}
    maximal = [mask for mask in avoiding if all(
        mask & (1 << j) or mask | (1 << j) not in avoiding for j in range(n*n))]
    r = k-1
    limit = r*(2*n-r)
    assert all(mask.bit_count() == limit for mask in maximal)
    for deficit in range(limit+1):
        actual = sum(mask.bit_count() >= limit-deficit for mask in avoiding)
        assert actual <= len(maximal)*sum(comb(limit, j) for j in range(deficit+1))
    return len(maximal)


if __name__ == "__main__":
    for n in range(2, 5):
        for k in range(2, n+1):
            count = maxima(n, k)
            if k == 2:
                assert count == comb(2*n-2, n-1)
            print(n, k, count)
