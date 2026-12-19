from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import isqrt, lcm


def bounds(n, c):
    return (n + 2*c - 1) // (c+1), n-c-1


def value(n, c, d):
    k = n-d-1
    q, r = divmod(k, c)
    def a(t):
        return t + F(1, t+2) - F(1, 2)
    return (F(3*d*d + 12*d + d%2, 8) + k
            + a(c)*(q*d - (q+1)**2//4) + a(r)*(d - (q+2)//2))


def winners(n, c, ds):
    scores = {d: value(n, c, d) for d in ds}
    best = max(scores.values())
    return {d for d in scores if scores[d] == best}


def shortlist(n, c):
    lo, hi = bounds(n, c)
    step = 2*c
    for start in range(lo, min(lo+step, hi+1)):
        end = (hi-start)//step
        if end < 2:
            yield from range(start, hi+1, step)
            continue
        u, v, w = (value(n, c, start+step*i) for i in range(3))
        second = w-2*v+u
        assert second < 0
        vertex = F(1, 2) - (v-u)/second
        for j in {vertex//1, -((-vertex)//1)}:
            yield start + step*min(end, max(0, j))


def minimum(n, delta):
    def cost(deg, ecc):
        return F(ecc, deg)

    @cache
    def forest(count, room, e):
        if count == 0:
            return {(0, False): F(0)}
        if room == 0:
            return {}
        return combine(forest(count-1, room, e), node(1, room-1, e+1))

    def combine(left, right):
        out = {}
        for (i, f), x in left.items():
            for (j, g), y in right.items():
                if i+j <= n:
                    key = i+j, f or g
                    out[key] = min(out.get(key, x+y), x+y)
        return out

    @cache
    def node(base, room, e):
        out = {}
        for deg in range(base, delta+1):
            for (size, hit), x in forest(deg-base, room, e).items():
                key = size+1, hit or deg == delta
                score = x + cost(deg, e)
                out[key] = min(out.get(key, score), score)
        return out

    results = []
    for d in range(2, n-delta+2):
        table = {(2, False): F(2*d)}
        for i in range(1, d):
            table = combine(table, node(2, min(i, d-i), max(i, d-i)))
        if (n, True) in table:
            results.append(table[n, True])
    return min(results)


def signature(tree):
    def rooted(v, parent):
        return tuple(sorted(rooted(w, v) for w in tree[v] if w != parent))
    return min(rooted(v, None) for v in range(len(tree)))


def extend(trees):
    result = {}
    for tree in trees:
        for v in range(len(tree)):
            new = list(tree) + [(v,)]
            new[v] += (len(tree),)
            result[signature(new)] = new
    return result


def canonical(n, c, d):
    tree = [tuple(w for w in (i-1, i+1) if 0 <= w <= d) for i in range(d+1)]
    for i in sorted(range(1, d), key=lambda i: min(i, d-i)):
        for _ in range(min(c, n-len(tree))):
            tree[i] += (len(tree),)
            tree.append((i,))
    assert len(tree) == n
    return signature(tree)


def measure(tree):
    def height(v, parent):
        return max((1+height(w, v) for w in tree[v] if w != parent), default=0)
    es = [height(v, None) for v in range(len(tree))]
    scale = 10**14
    units = lcm(*range(1, len(tree)))
    exact = sum(F(e, len(row)) for row, e in zip(tree, es))
    lower = sum(isqrt(e*scale**2)*(units//len(row)) for row, e in zip(tree, es))
    return max(es), exact, lower, lower+len(tree)*units


def check_trees():
    trees = {(): [()]}
    total = 0
    for n, count in enumerate([1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551], 2):
        trees = extend(trees.values())
        assert len(trees) == count
        groups = defaultdict(dict)
        for key, tree in trees.items():
            delta = max(map(len, tree))
            if delta >= 3:
                groups[delta][key] = measure(tree)
                total += 1
        for delta, group in groups.items():
            c = delta-2
            lo, hi = bounds(n, c)
            candidates = {canonical(n, c, d) for d in range(lo, hi+1)}
            for key in candidates:
                d, score, _, _ = group[key]
                assert value(n, c, d) == score
            assert minimum(n, delta) == min(x[1] for x in group.values())
            best = max(x[1] for x in group.values())
            assert {k for k, x in group.items() if x[1] == best} == {
                canonical(n, c, d) for d in winners(n, c, shortlist(n, c))}
            lower = max(group[k][2] for k in candidates)
            assert all(x[3] < lower for k, x in group.items() if k not in candidates)
    print(total, "unlabelled non-path trees through n=12 verified")


def check_diameters():
    cases = ties = 0
    for n in [*range(4, 51), 100, 251, 500, 1000]:
        for c in range(1, min(n-2, 26)):
            lo, hi = bounds(n, c)
            ds = set(shortlist(n, c))
            assert len(ds) <= 4*c
            best = winners(n, c, ds)
            assert best == winners(n, c, range(lo, hi+1))
            cases += 1
            ties += len(best) > 1
    print(cases, "diameter comparisons verified including", ties, "ties")


if __name__ == "__main__":
    check_trees()
    check_diameters()
