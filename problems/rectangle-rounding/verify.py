"""Exact integer weights at p=1/2. Include the two empty-side cases."""
from collections import Counter
from math import comb, log


def count(n, m, x, y):
    return (comb(n, x)*comb(m, y)*(2**x-1)**(m-y)*(2**y-1)**(n-x)
            *2**((n-x)*(m-y)))


def weights(n, m):
    return Counter({(x, y): count(n, m, x, y)
                    for x in range(n+1) for y in range(m+1)})


def direct(n, m):
    hist = Counter()
    for table in range(1 << (m*n)):
        rows = [table >> (n*j) & (2**n-1) for j in range(m)]
        for mask in range(1 << n):
            common = (1 << n)-1
            size = 0
            for row in rows:
                if row & mask == mask:
                    common &= row
                    size += 1
            if common == mask:
                hist[mask.bit_count(), size] += 1
    return hist


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n, m in [(1, 3), (3, 2), (4, 3), (3, 4)]:
        assert direct(n, m) == weights(n, m)
    for n in (4, 8, 16, 24, 32, 48, 64):
        sizes = weights(n, n)
        peak = max(sizes.values())
        best = [xy for xy in sizes if sizes[xy] == peak]
        print(n, best)
        if n == 16:
            assert best == [(3, 4), (4, 3)]
    print('Limiting crossover at p=1/2', log(2*log(2))/log(2))
