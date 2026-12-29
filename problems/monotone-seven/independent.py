"""Replay the upper bound by reachable sets, without using an endpoint lemma."""
from collections import Counter
from itertools import combinations


def ring():
    # Cubic paths on a 20-cycle. The next three vertices are the hubs.
    a = [(i, i+1) for i in range(19)]+[(0, 19)]
    for hub, contacts in enumerate(((0, 2, 5, 7), (1, 10, 11, 15), (6, 12, 16, 17)), 20):
        a.extend((i, hub) for i in contacts)
    return 23, a


def pad(n):
    return n, [(i, j) for i, j in combinations(range(n), 2) if i < 5]


def union(g, h):
    v, e = g
    w, f = h
    return v+w, e+[(i+v, j+v) for i, j in f]


def has_seven(n, edges):
    count = Counter(x for pair in edges for x in pair)
    after = [0]*n
    for i, j in edges:
        if count[i] <= count[j]:
            after[i] |= 1 << j
        if count[j] <= count[i]:
            after[j] |= 1 << i
    layer = {(1 << i, i) for i in range(n)}
    for _ in range(6):
        following = set()
        for used, v in layer:
            candidates = after[v] & ~used
            while candidates:
                x = candidates & -candidates
                following.add((used | x, x.bit_length()-1))
                candidates -= x
        layer = following
    return bool(layer)


def check(n, edges):
    assert all(0 <= i < j < n for i, j in edges)
    assert len(edges) == len(set(edges))
    assert not has_seven(n, edges)
    missing = set(combinations(range(n), 2))-set(edges)
    for pair in missing:
        assert has_seven(n, edges+[pair]), (n, pair)
    return len(missing)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    f = ring()
    total = check(*f)+check(*union(f, f))
    for j in range(6, 29):
        h = pad(j)
        assert len(h[1]) == 5*j-15
        total += check(*h)+check(*union(f, h))
    print('Checked two blocks and every remainder, including cross edges:', total)
