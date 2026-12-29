"""Exact h(n,6) certificates. Run with Python 3.10+ and assertions enabled."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import runpy


DEFECT = (0, 11, 10, 9, 4, 11, 6, 13, 8, 3, 10, 9)
SPECIAL = {6: 26, 7: 17, 15: 5}
START = ((), (13,), (14,), (9, 9, 9), (4,), (8, 9), (9, 9),
         (9, 10), (8,), (9,), (10,), (11,))


def h(n):
    if n < 6:
        return n*(n-1)//2
    total = 5*n+SPECIAL.get(n, DEFECT[n % 12])
    assert total % 4 == 0
    return total//4


def read_blocks():
    out = {}
    for row in Path(__file__).with_name('blocks.txt').read_text().splitlines():
        name, *tokens = row.split()
        n = int(name)
        edges = [(int(a, 16), int(b, 16)) for a, b in tokens]
        assert all(0 <= i < j < n for i, j in edges) and len(set(edges)) == len(edges)
        assert len(edges) == h(n)
        out[n] = edges
    return out


def assemble(data, sizes):
    order, edges = 0, []
    for s in sizes:
        edges.extend((i+order, j+order) for i, j in data[s])
        order += s
    return order, edges


def build(n):
    if n < 6:
        return n, list(combinations(range(n), 2))
    first = (n,) if n in SPECIAL else START[n % 12]
    assert sum(first) <= n and (n-sum(first)) % 12 == 0
    return assemble(read_blocks(), first+(12,)*((n-sum(first))//12))


def passes(degrees, edges, prefix, *, check_insertions=True):
    """Before and after all nonedges on the displayed vertices.

    Each undisplayed prefix is available at its first displayed vertex.
    The routine never needs two prefixes in one increasing path.
    """
    n = len(degrees)
    g = [[] for _ in degrees]
    d = list(degrees)
    for i, j in edges:
        assert i != j and j not in g[i]
        g[i].append(j)
        g[j].append(i)

    def visit(i, seen, order):
        if order >= 6:
            return True
        for j in g[i]:
            if d[j] >= d[i] and not (seen >> j & 1) and visit(j, seen | 1 << j, order+1):
                return True
        return False

    def long():
        return any(visit(i, 1 << i, 1+prefix[i]) for i in range(n))

    if not check_insertions:
        return long()
    if long():
        return False
    for i, j in combinations(range(n), 2):
        if j in g[i]:
            continue
        g[i].append(j)
        g[j].append(i)
        d[i] += 1
        d[j] += 1
        if not long():
            return False
        d[i] -= 1
        d[j] -= 1
        g[i].pop()
        g[j].pop()
    return True


def passes_after_insertion(n, edges):
    return passes([sum(i in e for e in edges) for i in range(n)], edges, [0]*n, check_insertions=False)


def saturated(n, edges):
    degrees = Counter(i for e in edges for i in e)
    return passes([degrees[i] for i in range(n)], edges, [0]*n)


def verify_builds():
    data = read_blocks()
    for k in data:
        assert saturated(k, data[k])
        assert saturated(*assemble(data, (k, 12))) == (k != 15)
    n, bad = assemble(data, (15, 12))
    bad.append((8, 15))
    assert not passes_after_insertion(n, bad)
    for first in START:
        if first:
            assert saturated(*assemble(data, first))
    for n in range(1, 40):
        v, edges = build(n)
        assert v == n and len(edges) == h(n) and saturated(v, edges)
    print('All blocks, all required cross-insertions and orders 1 through 39 passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    verify_builds()
    folder = Path(__file__).resolve().parent
    runpy.run_path(str(folder/'components.py'), run_name='__main__')
    runpy.run_path(str(folder/'residual.py'))['verify_residuals'](passes, saturated, DEFECT, SPECIAL)
