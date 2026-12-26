"""Compare the four actual Eulerian–Stirling polynomials with the formula."""

from collections import Counter, deque
from itertools import combinations


def supported(neighbors):
    """Backtrack over all bijections supported by the graph."""
    n = len(neighbors)
    image = []
    used = set()

    def visit(i):
        if i == n:
            unseen = set(range(n))
            cycles = 0
            while unseen:
                v = next(iter(unseen))
                cycles += 1
                while v in unseen:
                    unseen.remove(v)
                    v = image[v]
            yield tuple(image), cycles
            return
        for j in (neighbors[i] | {i}) - used:
            image.append(j)
            used.add(j)
            yield from visit(i + 1)
            used.remove(j)
            image.pop()

    yield from visit(0)


def check(n, edges):
    graph = [set() for _ in range(n)]
    for i, j in edges:
        graph[i].add(j)
        graph[j].add(i)
    perms = list(supported(graph))
    tests = 0
    for b in range(n):
        for a, c in combinations(sorted(graph[b]), 2):
            if c in graph[a]:
                continue
            # Shortest path lengths and multiplicities in G - b.
            dist = {c: 0}
            ways = Counter({c: 1})
            queue = deque([c])
            while queue:
                u = queue.popleft()
                for v in graph[u] - {b}:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        queue.append(v)
                    if dist[v] == dist[u] + 1:
                        ways[v] += ways[u]
            if a not in dist:
                continue
            d = dist[a]
            k = n - d - 1
            for flip in (False, True):
                def key(x):
                    level = dist.get(x, 0)
                    if flip and level in (1, 2):
                        level = 3 - level
                    return -level, x

                tail = sorted(set(range(n)) - {a, b, c}, key=key)
                poly = Counter()
                for triple, sign in [((a, b, c), 1), ((b, a, c), -1),
                                     ((c, a, b), -1), ((c, b, a), 1)]:
                    rank = {x: i for i, x in enumerate([*triple, *tail])}
                    for sigma, cycles in perms:
                        exc = sum(rank[i] < rank[j] for i, j in enumerate(sigma))
                        poly[cycles, exc] += sign
                powers = (d - 2, 2) if flip and d >= 3 else (d - 1, 1)
                expected = Counter()
                for exponent in powers:
                    for delta, scale in enumerate((1, -2, 1)):
                        expected[exponent + delta] += ways[a] * scale
                assert all(e <= k or v == 0 for (e, _), v in poly.items())
                assert all(poly[k, j] == expected[j] for j in range(n + 1))
                tests += 1
    return tests


def main():
    graphs = tests = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            tests += check(n, (e for i, e in enumerate(edges) if mask >> i & 1))
            graphs += 1
    for n in range(6, 11):
        cycle = [(i, (i + 1) % n) for i in range(n)]
        for edges in (cycle, cycle + [(0, 3), (1, 4)]):
            tests += check(n, edges)
            graphs += 1
    print(f"{graphs} graphs, {tests} four-order polynomial comparisons")


if __name__ == "__main__":
    main()
