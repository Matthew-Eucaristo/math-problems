"""Verify the distance certificates using just graph data and a decision tree.

No use of the insertion order, signal layout, or decomposition in this test.
"""
from pathlib import Path
from math import factorial
import runpy

builder = runpy.run_path(str(Path(__file__).with_name('verify.py')))


def check(g):
    colors = set(range(g.k))
    pair = {}
    graph = g.adj
    for u, (a, b) in enumerate(g.labels):
        assert {a, b} <= colors and a != b
        pair[u] = u ^ 1
        assert pair[u] in graph[u] and g.labels[pair[u]] == (b, a)
        for v in graph[u]:
            c, d = g.labels[v]
            assert u in graph[v] and a != c and b != d
    implies = {u: [pair[v] for v in ns if g.labels[v] == g.labels[u][::-1]]
               for u, ns in enumerate(graph)}
    forced, terminals = set(), set()

    def visit(proof, height=0):
        if len(proof) != 3:
            *path, hub = proof
            assert len(path) == g.k-1 and len(set(proof)) == g.k
            assert set(path) <= forced and hub not in terminals
            terminals.add(hub)
            ring = [hub]+path+[hub]
            for x, y in zip(ring, ring[1:]):
                assert y in graph[x] and g.labels[x][1] == g.labels[y][0]
            # Each position in the path changes once between the two hub moves.
            available = colors.copy()
            for v in set(path) & graph[hub]:
                available.difference_update(g.labels[v])
            assert not available
            return height
        (x, y), l, r = proof
        assert pair[x] == y
        h = []
        for u, branch in ((x, l), (y, r)):
            added, stack = set(), [u]
            while stack:
                v = stack.pop()
                if v not in forced:
                    assert pair[v] not in forced
                    forced.add(v)
                    added.add(v)
                    stack.extend(implies[v])
            h.append(visit(branch, height+1))
            forced.difference_update(added)
        return max(h)

    high = visit(g.proof)
    assert not forced and len(terminals) == factorial(g.k)
    print(len(terminals), 'obstructions, depth', high, 'lower bound', 3*len(graph)//2+1)
    return high


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    assert check(builder['tree_graph'](6)) == 15
    assert check(builder['path_graph'](6)) == 11
