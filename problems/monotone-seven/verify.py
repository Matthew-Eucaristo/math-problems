"""The 23-vertex block for h(n,7), plus the finite arithmetic in the lower bound.

The separate subcubic component lemma is proved and checked in Q380.
Python 3.10+, standard library only.
"""
from collections import Counter
from itertools import combinations
import sys

RING = 'ABA..ACA..BBC..BCC..'


def block():
    edges = [(i, (i+1) % 20) for i in range(20)]
    edges += [(i, 20+'ABC'.index(x)) for i, x in enumerate(RING) if x != '.']
    return 23, edges


def increasing(n, edges, target, raised=None, end=None):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        assert 0 <= i < n and 0 <= j < n and i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
    d = [len(s)+(v == raised) for v, s in enumerate(adj)]

    def extend(path):
        v = path[-1]
        if len(path) == target:
            return path if end is None or v == end else None
        for j in sorted(adj[v]):
            if d[j] >= d[v] and j not in path:
                witness = extend(path+[j])
                if witness is not None:
                    return witness
        return None

    for i in range(n):
        ans = extend([i])
        if ans is not None:
            return ans
    return None


def check_block(show=False):
    n, edges = block()
    degrees = Counter(i for e in edges for i in e)
    assert n == len(degrees) == 23 and len(edges) == 32
    assert Counter(degrees.values()) == {2: 8, 3: 12, 4: 3}
    assert not increasing(n, edges, 7)
    for i in range(n):
        path = increasing(n, edges, 6, raised=i, end=i)
        assert path
        if show:
            print('Raised', i, 'ending path', path)
    total = 0
    for i, j in combinations(range(n), 2):
        if (i, j) in edges or (j, i) in edges:
            continue
        path = increasing(n, edges+[(i, j)], 7)
        assert path
        total += 1
        if show:
            print('Added', i, j, 'witness', path)
    assert total == 221
    print('23 vertices, 32 edges. All 221 insertions and 23 endpoint tests pass.')


def check_arithmetic():
    # Double all charges to avoid fractions.
    for d in range(5, 25):
        for t in range(d+1):  # contacts with other vertices of degree >= 5
            budget = 16*(d-4)+7*t
            for lower in range(d-t+1):  # contacts with vertices of degree four
                remaining = d-t-lower
                assert budget >= lower+(5*remaining if t else 0)
                for reserved, allowed in ((0, 9), (1, 4), (2, 0)):
                    if remaining >= reserved:
                        assert budget+allowed >= lower+5*(remaining-reserved)
    # If an unexceptional degree-four component is a tree with b>=2
    # upward edges, the slack is at least m-13+4b, plus three
    # when there is an internal vertex incident to an upward edge.
    for m in range(2, 14):
        for b in range(2, 14):
            if (m, b) == (2, 2):
                assert max(2*12+5+12, 3*6+12) <= 2*7*3
            else:
                assert m-13+4*b+3*(m >= 3) >= 0
    assert all(9*(m-1) <= 7*m for m in range(2, 5))
    for free in range(4):
        assert 5*min(3-free, 2*free) <= 10
    # Check integrality and comparisons with Q380 for the short interval.
    defect = [0, 11, 10, 9, 4, 11, 6, 13, 8, 3, 10, 9]
    for n in range(20, 31):
        assert (5*n+defect[n % 12])//4 <= 32*n//23
    assert 13*30 >= 13*23+88
    assert 32*23//23 == 32
    print('Charge comparisons and the short monotonicity interval passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check_block('--paths' in sys.argv)
    check_arithmetic()
