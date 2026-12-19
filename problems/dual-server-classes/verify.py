from itertools import combinations


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            break
        t = (t - 1) & s


def bits(s):
    while s:
        yield s & -s
        s &= s - 1


def count(blocks, rows):
    if not rows:
        return 1 << len(blocks)
    row, *rest = rows
    united = sum(b for b in blocks if row & b)
    new = [b for b in blocks if not row & b] + [united]
    return count(blocks, rest) - count(new, rest)


def good(g, w):
    for d in subsets(w):
        rows = [g[x] & d for x in bits(w ^ d)]
        if any(r.bit_count() < 2 for r in rows):
            continue
        if not rows:
            assert d.bit_count() >= 2
            continue
        direct = sum(all(0 < (r & a) < r for r in rows) for a in subsets(d))
        assert count(list(g), rows) == direct * (1 << (len(g) - d.bit_count()))
        if not direct:
            return False
    return True


def passes(g, w):
    for d in subsets(w):
        adj = {a: set() for a in bits(d)}
        for x in bits(w ^ d):
            row = g[x] & d
            if row.bit_count() == 2:
                a, b = bits(row)
                adj[a].add(b)
                adj[b].add(a)
        color = {}
        for a in adj:
            if a not in color:
                todo = [(a, 0)]
                while todo:
                    v, c = todo.pop()
                    if v in color:
                        if color[v] != c:
                            return False
                        continue
                    color[v] = c
                    todo.extend((u, c ^ 1) for u in adj[v])
    return True


def check(n, edges):
    w = (1 << n) - 1
    g = dict.fromkeys(bits(w), 0)
    for i, j in edges:
        g[1 << i] |= 1 << j
        g[1 << j] |= 1 << i
    this = good(g, w)
    hereditary = this and all(good(g, u) for u in subsets(w) if u != w and u.bit_count() >= 2)
    assert hereditary == passes(g, w)
    return this, hereditary


if __name__ == "__main__":
    total = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            check(n, (edge for j, edge in enumerate(pairs) if mask >> j & 1))
            total += 1
    c6 = [(i, (i+1) % 6) for i in range(6)]
    assert check(6, c6) == (False, False)
    assert check(8, [(i, (i+1) % 8) for i in range(8)]) == (True, True)
    assert check(7, c6 + [(6, 0), (6, 1)]) == (True, False)
    assert check(8, c6 + [(6, i) for i in range(6)] + [(6, 7)]) == (False, False)
    print(total, "labelled graphs + C6, C8 and two extensions of C6 passed")
