"""Independent small-instance checks for the Roman price threshold."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import inf


def subsets(items):
    items = tuple(sorted(items))
    for i in range(len(items) + 1):
        yield from map(frozenset, combinations(items, i))


def edge(x, y):
    return tuple(sorted((x, y)))


@cache
def roman(n, graph):
    """Compute gamma from all 0/1/2 labelings, without using quotas."""
    best = n
    for labels in product(range(3), repeat=n):
        if sum(labels) >= best:
            continue
        if all(v or any(u == 2 and edge(i, j) in graph
                        for j, u in enumerate(labels))
               for i, v in enumerate(labels)):
            best = sum(labels)
    return best


def brute(n, graph, allowed, gamma):
    family = [f for f in subsets(allowed) if roman(n, graph | f) < gamma]
    r = len(family[0])
    smallest = [f for f in family if len(f) == r]
    minimal = [f for f in family if not any(d < f for d in family)]
    zero = all(len(f) == r for f in minimal)

    # For each possible cheap set P, a bundle F has price
    # |F| + (K - 1) |F - P|. Find the first crossing against a smallest one.
    bound = inf
    for cheap in subsets(allowed):
        slope = min(len(b - cheap) for b in smallest)
        for f in family:
            delta = slope - len(f - cheap)
            if delta > 0:
                bound = min(bound, 1 + Fraction(len(f) - r, delta))

    disjoint = any(len(f) == r + 1 and all(f.isdisjoint(b) for b in smallest)
                   for f in family)
    assert disjoint == (bound == 1 + Fraction(1, r))
    return r, bound, zero


def receiver_test(n, graph, allowed, gamma):
    vertices = set(range(n))
    centers = []
    for s in subsets(vertices):
        if not 1 <= 2 * len(s) <= gamma - 1:
            continue
        outside = {x for x in vertices - s if all(edge(x, y) not in graph for y in s)}
        k = 2 * len(s) + len(outside) - gamma + 1
        links = {x: {edge(x, y) for y in s} & allowed for x in outside}
        links = {x: links[x] for x in links if links[x]}
        if len(links) >= k:
            centers.append((k, links))
    r = min(k for k, _ in centers)
    minimum = [links for k, links in centers if k == r]
    threshold = inf
    for d in range(1, r + 1):
        choices = [list(combinations(links, r - d)) for links in minimum]
        for receivers in product(*choices):
            remaining = set(allowed)
            for links, keep in zip(minimum, receivers):
                for x in links.keys() - set(keep):
                    remaining -= links[x]
            for k, links in centers:
                if sum(bool(group & remaining) for group in links.values()) >= k:
                    assert k > r
                    threshold = min(threshold, 1 + Fraction(k - r, d))
    return r, threshold, threshold == inf


def multipartite(parts):
    graph = set()
    start = 0
    for length in parts:
        graph.update(product(range(start), range(start, start + length)))
        start += length
    return frozenset(graph)


def part_formula(parts, allowed):
    offset = 1 if min(parts) == 2 else 2
    sizes = set()
    start = 0
    for length in parts:
        need = length - offset
        if any(sum(x in e for e in allowed) >= need for x in range(start, start + length)):
            sizes.add(need)
        start += length
    r, *larger = sorted(sizes)
    return r, Fraction(larger[0], r) if larger else inf, not larger


def families():
    for n in range(3, 5):
        for graph in subsets(combinations(range(n), 2)):
            yield "general", n, graph, None
    n = 5
    for edges in combinations(combinations(range(n), 2), n - 1):
        seen = {0}
        for _ in range(n):
            for a, b in edges:
                if a in seen or b in seen:
                    seen.update((a, b))
        if len(seen) == n:
            yield "tree", n, frozenset(edges), None
    for parts in [(2, 2), (2, 3), (2, 4), (3, 3), (3, 4)]:
        yield "multipartite", sum(parts), multipartite(parts), parts


def main():
    counts = Counter()
    finite = Counter()
    for kind, n, graph, parts in families():
        gamma = roman(n, graph)
        if gamma <= 2:
            continue
        missing = set(combinations(range(n), 2)) - graph
        for allowed in subsets(missing):
            if roman(n, graph | allowed) >= gamma:
                continue
            expected = brute(n, graph, allowed, gamma)
            assert receiver_test(n, graph, allowed, gamma) == expected
            if parts:
                assert part_formula(parts, allowed) == expected
            counts[kind] += 1
            finite[expected[1]] += 1
    path = frozenset((x, x+1) for x in range(5))
    broom = frozenset([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6)])
    for n, graph, allowed, threshold in [
        (6, path, set(combinations(range(6), 2)) - path, 2),
        (7, broom, {(0, 4), (1, 4), (0, 2), (2, 5), (2, 6)}, Fraction(3, 2)),
        (9, multipartite((4, 5)), {(0, 1), (0, 2), (4, 5), (4, 6), (4, 7)}, Fraction(3, 2)),
    ]:
        gamma = roman(n, graph)
        expected = (2, threshold, False)
        assert brute(n, graph, allowed, gamma) == expected
        assert receiver_test(n, graph, allowed, gamma) == expected
        if n == 9:
            assert part_formula((4, 5), allowed) == expected
        counts["r=2 examples"] += 1
        finite[threshold] += 1
    print(f"{sum(counts.values())} feasible instances, {dict(counts)}")
    print("Thresholds", {str(k): v for k, v in sorted(finite.items())})


if __name__ == "__main__":
    main()
