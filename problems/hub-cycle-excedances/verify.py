"""Direct supported-permutation checks for cycles meeting at a common hub."""
from collections import Counter
from itertools import permutations, product
from math import prod


def matching_profile(n, edges, deleted):
    available = [(a, b) for a, b in edges if a not in deleted and b not in deleted]
    counts = [0] * (n//2+1)
    for flags in product((False, True), repeat=len(available)):
        ends = [v for pair, ok in zip(available, flags) if ok for v in pair]
        if len(set(ends)) == len(ends):
            counts[len(ends)//2] += 1
    return counts


def distinct(profiles):
    return len({tuple(sum(x*f for x, f in zip(column, flags)) for column in zip(*profiles))
                for flags in product((0, 1), repeat=len(profiles))}) == 2**len(profiles)


def supported(neighbors, selected=()):
    i = len(selected)
    if i == len(neighbors):
        seen = set()
        count = 0
        for v in range(i):
            if v not in seen:
                count += 1
                while v not in seen:
                    seen.add(v)
                    v = selected[v]
        yield count, sum(u == v for u, v in enumerate(selected)), selected
    else:
        for v in neighbors[i]:
            if v not in selected:
                yield from supported(neighbors, selected + (v,))


def representatives(cycles, n):
    for labels in product(*(range(1, len(c)//2 + 1) for c in cycles)):
        order = [0]
        for c, a in zip(cycles, labels):
            order.extend(c[1:a])
            order.extend(c[a:][::-1])
        order.extend(range(len(order), n))
        yield tuple(order.index(i) for i in range(n))


def check(lengths, leaves):
    edges, cycles, n = [], [], 1
    for m in lengths:
        cycle = [0, *range(n, n+m-1)]
        cycles.append(cycle)
        edges.extend(zip(cycle, cycle[1:] + cycle[:1]))
        n += m-1
    for i in leaves:
        edges.append((cycles[i][1], n))
        n += 1
    graph = [{v} for v in range(n)]
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    perms = list(supported(graph))
    orders = permutations(range(n)) if n <= 8 else representatives(cycles, n)
    values = set()
    for rank in orders:
        value = Counter((c, f, sum(rank[u] < rank[v] for u, v in enumerate(p)))
                        for c, f, p in perms)
        values.add(frozenset(value.items()))
    criterion = all(distinct([matching_profile(n, edges, c) for c in cycles if len(c) == m])
                    for m in set(lengths) if m >= 4)
    bound = prod(m//2 for m in lengths)
    assert criterion == (len(values) == bound)
    print(lengths, 'leaf attachments', leaves, f'{len(values)}/{bound} polynomials')


if __name__ == '__main__':
    for params in [((4, 4), ()), ((4, 4), (0,)), ((3, 3, 3), ()),
                   ((4, 5), ()), ((4, 4, 4), (0, 1, 1)), ((6, 6), (0,)),
                   ((4, 4, 5), (2,))]:
        check(*params)
