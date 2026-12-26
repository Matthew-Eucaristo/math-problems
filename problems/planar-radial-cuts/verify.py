"""Independent checks of planar radial cuts with integer coordinates, Python 3.10+.

No floating-point angle comparisons. The first enumeration checks all
partitions by strict diameter separation. The second uses cyclic cuts.
"""
from collections import defaultdict
from functools import cache, cmp_to_key
from itertools import combinations


def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]


def ordered(rays):
    def half(u):
        return (u[1], u[0]) < (0, 0)

    def compare(i, j):
        u, v = rays[i], rays[j]
        if half(u) != half(v):
            return 1 if half(u) else -1
        return -cross(u, v)

    return sorted(range(len(rays)), key=cmp_to_key(compare))


@cache
def partitions(n):
    """Unlabelled partitions as sorted nonempty bit masks."""
    if not n:
        return ((),)
    bit = 1 << (n-1)
    ans = []
    for p in partitions(n-1):
        ans.append(p + (bit,))
        for i, block in enumerate(p):
            ans.append(tuple(sorted(p[:i]+(block | bit,)+p[i+1:])))
    return tuple(ans)


def by_hyperplanes(rays):
    n = len(rays)
    full = (1 << n)-1
    # For a rotating diameter, the pattern changes at a ray or its opposite.
    # Just to either side of that event, the pivot changes side by itself.
    halves = set()
    for i, u in enumerate(rays):
        side = sum(1 << j for j, v in enumerate(rays) if cross(u, v) > 0)
        for h in [side, side | (1 << i)]:
            halves.update([h, full ^ h])

    @cache
    def separable(x, y):
        return any(x & h == x and y & h == 0 for h in halves)

    return {p for p in partitions(n) if all(separable(a, b) for a, b in combinations(p, 2))}


def by_cuts(rays):
    order = ordered(rays)
    n = len(order)
    ans = {((1 << n)-1,)}
    for k in range(2, n+1):
        for cuts in combinations(range(n), k):
            parts = []
            for a, b in zip(cuts, cuts[1:] + (n+cuts[0],)):
                piece = (order+order)[a:b]
                if len(piece) > 1 and cross(rays[piece[0]], rays[piece[-1]]) <= 0:
                    break
                parts.append(sum(1 << i for i in piece))
            if len(parts) == k:
                ans.add(tuple(sorted(parts)))
    return ans


def check(points, center):
    rays = [(x-center[0], y-center[1]) for x, y in points]
    assert all(cross(a, b) for a, b in combinations(rays, 2)), "nongeneric center"
    direct = by_hyperplanes(rays)
    assert direct == by_cuts(rays)
    groups = defaultdict(set)
    for p in direct:
        groups[len(p)].add(p)
    assert len(groups) == len(points)
    for vertices in groups.values():
        # Ordinary moves on unlabelled set partitions, without relying on cut adjacency.
        start = next(iter(vertices))
        seen, todo = {start}, [start]
        while todo:
            p = todo.pop()
            for i, donor in enumerate(p):
                if donor.bit_count() <= 1:
                    continue
                remaining = donor
                while remaining:
                    bit = remaining & -remaining
                    remaining ^= bit
                    for j in range(len(p)):
                        if i == j:
                            continue
                        q = list(p)
                        q[i] ^= bit
                        q[j] |= bit
                        v = tuple(sorted(q))
                        if v in vertices and v not in seen:
                            seen.add(v)
                            todo.append(v)
        assert seen == vertices
    return direct


def main():
    directions = [(9, 1), (6, 5), (3, 8), (-1, 7), (-5, 4),
                  (-8, -1), (-3, -5), (1, -9), (6, -7)]
    tested = 0
    for n in range(2, len(directions)+1):
        for subset in combinations(directions, n):
            check(subset, (0, 0))
            tested += 1
    print(tested, "sets of rays agree with direct separation and pass connectivity")
    # Walls at y=0. Include two opposite piles, a single pile, and a
    # completely collinear input. No other line crosses the test segment.
    for baseline, others in [
        ([-5, -2, -1, 1, 4], [(-2, 3), (5, 4), (6, -7)]),
        ([1, 2, 3, 5], [(-2, 3), (5, 4), (6, -7)]),
        ([-5, -2, -1, 1, 4, 6], []),
    ]:
        points = [(100*x, 100*y) for x, y in [(v, 0) for v in baseline]+others]
        for u, v in combinations(points, 2):
            if u[1] or v[1]:
                assert abs(cross(u, v)) > abs(u[0]-v[0])
        left = check(points, (0, -1))
        right = check(points, (0, 1))
        common = left & right
        assert {len(p) for p in common} == set(range(1, len(points)+1))
        print("Wall with", len(baseline), "collinear points of", len(points),
              "has shared partitions for every k")


if __name__ == "__main__":
    main()
