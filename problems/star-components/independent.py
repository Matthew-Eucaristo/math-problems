"""Brute force over component types, without the balancing argument."""
from math import comb


def partitions(n, lo=1):
    if not n:
        yield ()
    for s in range(lo, n + 1):
        for tail in partitions(n - s, s):
            yield (s,) + tail


def profiles(n):
    # Positive orders denote stars. A separate -3 denotes a triangle.
    for triangles in range(n // 3 + 1):
        for stars in partitions(n - 3*triangles):
            yield (-3,)*triangles + stars


def vector(orders, a):
    result = [1]
    for size in orders:
        if size >= a:
            options = comb(size - 1, a - 1)
            result.append(0)
            for j in range(len(result) - 1, 0, -1):
                result[j] += options * result[j - 1]
    return result


def exhaustive():
    instances = 0
    for n in range(4, 31):
        graphs = list(profiles(n))
        assert len(set(graphs)) == len(graphs)
        # One triangle type in addition to one star type at each size.
        counts = [1] + [0]*n
        for size in [3, *range(1, n + 1)]:
            for i in range(size, n + 1):
                counts[i] += counts[i-size]
        assert len(graphs) == counts[n]
        for a in range(4, min(n, 8)+1):
            optimum = {}
            for g in graphs:
                values = vector(g, a)
                for ell in range(1, len(values)):
                    high, winners = optimum.get(ell, (0, []))
                    if values[ell] > high:
                        high, winners = values[ell], []
                    if values[ell] == high:
                        winners.append(g)
                    optimum[ell] = high, winners
            for ell in range(1, n//a + 1):
                q, h = divmod(n, ell)
                balanced = (q,)*(ell - h) + (q + 1,)*h
                assert optimum[ell][1] == [balanced], (n, a, ell)
                instances += 1
    print(instances, "extrema checked on all component profiles through 30")


def boundary():
    for n in range(4360, 4421):
        def count(m):
            sizes = [(i+1)*n//m - i*n//m for i in range(m)]
            return vector(sizes, 4)[18]
        larger = count(19) - count(18)
        assert larger != 0
        assert (larger > 0) == (n in (4388, 4389) or n >= 4398)
    print("61 boundary checks by repeated multiplication")


if __name__ == "__main__":
    exhaustive()
    boundary()
