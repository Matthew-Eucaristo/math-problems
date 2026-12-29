"""Exhaust the two conflict counts in fixed vertex order on all graphs to order 6."""
from itertools import combinations, permutations
from collections import Counter


def check(n):
    edges = tuple(combinations(range(n), 2))
    index = {e: 1 << i for i, e in enumerate(edges)}
    cycles = []
    for four in combinations(range(n), 4):
        a = four[0]
        for b, c, d in permutations(four[1:]):
            if b < d:
                cycle = [index[tuple(sorted(e))] for e in ((a,b),(b,c),(c,d),(d,a))]
                cycles.append((sum(cycle), cycle))
    touch = [sum(bit for e, bit in index.items() if x in e) for x in range(n)]
    assigned = [sum(bit for (u,v), bit in index.items() if v == x) for x in range(n)]
    previous = [sum(assigned[x+1:]) for x in range(n)]
    totals = Counter()
    for graph in range(1 << len(edges)):
        nbr = [0]*n
        conflict = {}
        for (i,j), bit in index.items():
            if bit & graph:
                nbr[i] |= 1 << j
                nbr[j] |= 1 << i
                conflict[bit] = (touch[i] | touch[j]) & graph & ~bit
        for mask, cycle in cycles:
            if mask & graph == mask:
                for e in cycle:
                    conflict[e] |= mask ^ e
                totals['cycles'] += 1
        k = max(1, max((a >> (i+1)).bit_count() for i,a in enumerate(nbr)))
        codeg = max([1] + [(nbr[i] & nbr[j]).bit_count() for i,j in edges])
        for x in range(n):
            rows, old = assigned[x] & graph, previous[x] & graph
            through = touch[x] & old
            assert through.bit_count() <= k
            for e, hits in conflict.items():
                if e & rows:
                    count = (hits & old).bit_count()
                    assert count <= (2*k-1)*codeg
                    totals['rows'] += 1
                    totals['old conflicts'] += count
                if e & (old & ~through):
                    assert (hits & rows).bit_count() <= 2*codeg
                    totals['columns tested'] += 1
        totals['graphs'] += 1
    return totals


if __name__ == "__main__":
    print(dict(sum((check(n) for n in range(1,7)), Counter())))
