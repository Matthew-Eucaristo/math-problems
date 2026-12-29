"""Check path saturation by sets of possible last vertices and a second case generator."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path


def valid(n, edges, length=5):
    edges = {tuple(sorted(p)) for p in edges}
    missing = set(combinations(range(n), 2))-edges

    def increasing(graph):
        d = Counter(v for e in graph for v in e)
        nxt = [0]*n
        for a, b in graph:
            if d[a] <= d[b]:
                nxt[a] |= 1 << b
            if d[b] <= d[a]:
                nxt[b] |= 1 << a
        ends = {1 << i: 1 << i for i in range(n)}
        for _ in range(length-1):
            after = {}
            for mask, last in ends.items():
                possible = 0
                while last:
                    bit = last & -last
                    possible |= nxt[bit.bit_length()-1]
                    last -= bit
                possible &= ~mask
                while possible:
                    bit = possible & -possible
                    after[mask | bit] = after.get(mask | bit, 0) | bit
                    possible -= bit
            ends = after
        return bool(ends)

    return not increasing(edges) and all(increasing(edges | {e}) for e in missing)


def multiset_paths(room, options, how_many):
    if how_many == 0:
        if not any(room):
            yield ()
        return
    for pos, (a, b) in enumerate(options):
        if room[a] == 0 or room[b] <= (a == b):
            continue
        rest = list(room)
        rest[a] -= 1
        rest[b] -= 1
        for tail in multiset_paths(rest, options[pos:], how_many-1):
            yield ((a, b),)+tail


def independent_cases():
    for leaf in range(2):
        for size in range(1, 5+leaf):
            full = list(range(size))
            possible = list(combinations(full, 2))
            for mask in range(1 << len(possible)):
                high = [p for i, p in enumerate(possible) if mask >> i & 1]
                if leaf and len(high) < size-1:
                    continue
                minimum = [max(3, sum(i in z for z in high) + int(leaf and i == 0)) for i in full]
                for ds in product(*(range(d, 8) for d in minimum)):
                    if any(x < y for x, y in zip(ds, ds[1:])):
                        continue
                    if leaf and ds.count(ds[0]) > 1:
                        continue
                    if ds[0] < 4 or sum(ds) > 3*size+2+2*leaf:
                        continue
                    if any(max((ds[v] for z in high if i in z for v in z), default=0) <= ds[i]
                           for i in full if (leaf and i > 0) or ds[i] == 3):
                        continue
                    initial = high + ([(0, size)] if leaf else [])
                    slots = [ds[i]-sum(i in z for z in initial) for i in full]
                    if sum(slots) % 2:
                        continue
                    paths = sum(slots)//2
                    for short in range(paths+1):
                        order = size+leaf+2*paths-short
                        amount = len(initial)+3*paths-short
                        if order < 5 or 6*amount-7*order not in (1, 2, 3, 4):
                            continue
                        for first in combinations_with_replacement(possible, short):
                            free = [slots[i]-sum(i in z for z in first) for i in full]
                            if min(free) < 0:
                                continue
                            options = list(combinations_with_replacement(full, 2))
                            for second in multiset_paths(free, options, paths-short):
                                edges = initial[:]
                                k = size+leaf
                                for i, j in first:
                                    edges.extend([(i, k), (k, j)])
                                    k += 1
                                for i, j in second:
                                    edges.extend([(i, k), (k, k+1), (k+1, j)])
                                    k += 2
                                assert k == order
                                yield order, edges


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    counts, passed = Counter(), []
    for n, edges in independent_cases():
        counts[n] += 1
        if valid(n, edges):
            passed.append((n, len(edges)))
    assert passed == [(9, 11)]
    assert counts == {5: 2, 8: 34, 9: 29, 10: 14, 11: 5, 14: 113}
    print('By multiplicity of paths:', sorted(counts.items()), 'survivor:', passed)
    blocks = {}
    for line in Path(__file__).with_name('blocks.txt').read_text().splitlines():
        name, size, *edges = line.split()
        blocks[name] = int(size), [(int(z[0], 16), int(z[1], 16)) for z in edges]
    for name, (n, edges) in blocks.items():
        assert valid(n, edges)
        m, r = blocks['R']
        assert valid(n+m, edges+[(u+n, v+n) for u, v in r]) == (name != 'X')
    print('All standalone and pair tests agree.')
