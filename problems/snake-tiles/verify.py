"""Replay representative substitutions and the full-scale geometry."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hierarchy as h
import geometry as g
import tracks as t


def stations(rules, d, w):
    nets = rules.signals(d, w)
    shape, u = rules.child_info(d)
    for j, (op, pins) in enumerate(h.GATES):
        label = rules.code(20+10*j, 16, shape, u)
        data = tuple(nets[i] if i is not None else 0 for i in pins)
        assert rules.kind(label) == op
        if not rules.valid(label, data):
            return False
    return True


def representative(rules, op):
    x, y = next(p for p, name in h.TABLE.items() if name == op)
    z = rules.code(0, 0)
    d, w = rules.code(x, y), (0,)*4
    if op in h.WIRING:
        w = tuple(37 if h.WIRING[op] >> i & 1 else 0 for i in range(4))
    if op in h.UNARY:
        w = (rules.unary(op, z), 0, z, 0)
    if op == "head":
        d = rules.code(x, y, *rules.child_info(z))
        w = (0, 0, z, 0)
    if op == "rel":
        w = (z, 0, rules.code(0, 1, *rules.child_info(z)), 0)
    if op == "mask":
        w = (37, 0, 1, 37)
    if op == "cross":
        w = (11, 29, 11, 29)
    return d, w


def expand(rules, d, w):
    block = rules.expand(d, w)
    for p in h.TABLE:
        assert rules.valid(*block(*p)), p
    for i, pair in enumerate(h.PORTS):
        for j in range(2):
            u, v = 2+2*j, 6+2*j
            last = h.SIZE-1
            p = [(last, v), (u, last), (0, v), (u, 0)][i]
            assert block(*p)[1][i] == (rules.side(d, i), w[i])[j]
    for p in [(0, 0), (0, h.SIZE-1), (h.SIZE//2, h.SIZE//2)]:
        assert rules.valid(*block(*p)), p


def check_hierarchy():
    r = h.Rules()
    cases = 0
    for name in h.OPS:
        d, w = representative(r, name)
        assert r.valid(d, w) and stations(r, d, w)
        expand(r, d, w)
        for i, val in product(range(4), (0, 1, 2, 11, r.ordinary, r.limit)):
            trial = w[:i]+(val,)+w[i+1:]
            assert r.valid(d, trial) == stations(r, d, trial)
            cases += 1
    s = h.Rules(stop=True)
    expand(s, s.end, (0,)*4)
    m = h.Rules(t.COUNT, lambda x, y, u: t.update(x, y, u, h.SIZE))
    assert (t.B, t.D) not in h.TABLE
    expand(m, m.code(t.B, t.D, (h.W, h.N), t.ALL), (0,)*4)
    print(len(h.OPS)+2, "expansions,", len(h.TABLE), "circuit sites each,",
          cases, "single-input trials")


def induced(m, path):
    seen = set()
    for k, (x, y) in enumerate(g.cells(path)):
        assert -m <= x <= m and -m <= y <= m
        assert (x, y) not in seen
        if k:
            assert sum((x+u, y+v) in seen for u, v in g.DIR) == 1
        seen.add((x, y))
    assert (0, 0) in seen
    return len(seen)


def check_geometry():
    r = h.Rules()
    labels = {}
    for i, j in h.SHAPES:
        for x, y in product(range(5), repeat=2):
            d = r.code(x, y, (i, j))
            if r.valid(d, (0,)*4):
                labels[r.child_info(d)[0]] = d
    # Search another 5x5 neighborhood if some local shapes were absent.
    if len(labels) < 12:
        for i, j in h.SHAPES:
            for x, y in product(range(2500, 2510), repeat=2):
                d = r.code(x, y, (i, j))
                labels[r.child_info(d)[0]] = d
    assert len(labels) == 12
    total = 0
    for shape, d in labels.items():
        m, p = g.encode(r, d, (0,)*4)
        a, b = shape
        assert p[0] == tuple(m*v for v in g.DIR[a])
        assert p[-1] == tuple(m*v for v in g.DIR[b])
        total += induced(m, p)
        lens = [w for _, w in g.runs(p)]
        assert lens[:12] == [5, 1, 2, 1, 7, 1, 3, 1, 7, 1, 8+a, 1]
    print("All", len(labels), "full-scale shapes,", total, "visited cells")


def check_targets():
    count = 0
    for r in range(1, 10):
        for n in range(r):
            for selected in ({0, 2, 3, 7}, {1, 4, 5, 6, 8}, set()):
                got = t.example_track(n, r, h.SIZE, selected)
                assert got == [int(n in selected)] + [0]*(2**n-1)
                count += 1
    print(count, "output tests with prescribed columns")


if __name__ == "__main__":
    check_hierarchy()
    check_geometry()
    check_targets()
