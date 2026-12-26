"""Compare the block-orbit algorithm with a definition-level exhaustive search."""
from itertools import combinations, permutations, product, groupby


def compositions(n, r):
    for cuts in combinations(range(1, n), r - 1):
        yield tuple(b - a for a, b in zip((0, *cuts), (*cuts, n)))


def roots(n, r):
    for c in compositions(n, r):
        F = [a for a in range(r) for _ in range(c[a])]
        ends = {sum(c[:j]) - 1 for j in range(1, r + 1)}
        for order in permutations(range(r)):
            base = [0] * r
            s = 0
            for a in order:
                base[a] = s
                s += c[a]
            T = []
            for a in F:
                T.append(base[a])
                base[a] += 1
            orbit = [0]
            while T[orbit[-1]]:
                orbit.append(T[orbit[-1]])
            if len(orbit) != n:
                continue
            d = orbit.index(1)
            if not ends.isdisjoint(orbit[:d]) and not ends.isdisjoint(orbit[d:]):
                yield tuple(F[i] for i in orbit), d


def is_lyndon(w):
    return all(w < w[i:] for i in range(1, len(w)))


def brute(n, r):
    for w in product(range(r), repeat=n):
        if len(set(w)) < r or not is_lyndon(w):
            continue
        rots = sorted(w[i:] + w[:i] for i in range(n))
        if len(list(groupby(x[-1] for x in rots))) != r:
            continue
        d = next(i for i in range(1, n) if is_lyndon(w[i:]))
        u, v = w[:d], w[d:]
        if v[:d] != u and u[-len(v):] != v:
            yield w, d


if __name__ == "__main__":
    for r, bound in ((2, 12), (3, 10), (4, 8)):
        counts = []
        for n in range(r, bound + 1):
            output = sorted(roots(n, r))
            assert output == list(brute(n, r)), (n, r)
            counts.append(len(output))
        print(f"alphabet {r}, lengths {r}..{bound}: {counts}")
