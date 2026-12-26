"""Exhaustively compare direct P4 closure with the conflicting-pair test."""
from collections import Counter
from itertools import combinations


def check(n):
    vertices = range(1 << n)
    nbrs = [[v ^ (1 << i) for i in range(n)] for v in vertices]
    edges = [(v, w) for v in vertices for w in nbrs[v] if v < w]
    bit = {e: 1 << i for i, e in enumerate(edges)}
    bit.update({(b, a): bit[a, b] for a, b in edges})
    paths = set()
    for a in vertices:
        for b in nbrs[a]:
            for c in nbrs[b]:
                for d in nbrs[c]:
                    if len({a, b, c, d}) == 4:
                        paths.add(bit[a, b] | bit[b, c] | bit[c, d])
    conflict = [bit[e] | bit[f] for e, f in combinations(edges, 2)
                if any((u ^ v).bit_count() <= 1 for u in e for v in f)]
    N = len(edges)
    assert N == n * 2**(n-1)
    assert 2 * len(conflict) == N * (n-1) * (2*n-1)

    def percolates(active):
        previous = -1
        while active != previous:
            previous = active
            for path in paths:
                if (path & active).bit_count() == 2:
                    active |= path
        return active == (1 << N)-1

    samples = range(1 << N) if n <= 3 else (
        bit[e] | bit[f] for e, f in combinations(edges, 2))
    counts = Counter()
    for sample in samples:
        success = percolates(sample)
        assert success == any(sample & pair == pair for pair in conflict)
        if success:
            counts[sample.bit_count()] += 1
    print(f'Q{n}: {N} edges, {len(conflict)} conflicting pairs')
    if n <= 3:
        print('  percolating subset counts by size:', [counts[i] for i in range(N+1)])


if __name__ == '__main__':
    for dim in (2, 3, 4):
        check(dim)
