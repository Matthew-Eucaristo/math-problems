"""Count Dyck involutions with unrestricted row order. Python 3.10+."""
from bisect import bisect_left
from collections import defaultdict
from functools import cache
from itertools import permutations
from math import comb


def paths(n, e=()):
    """Dyck paths by nondecreasing east-step heights e_j >= j (one-based)."""
    if len(e) == n:
        yield e
    else:
        for v in range(max(e[-1] if e else 0, len(e)+1), n+1):
            yield from paths(n, e + (v,))


def points(e):
    q, y = len(e), 0
    while q:
        p = bisect_left(e, q)
        for i in range(p, q):
            yield (e[i] - q + i - p, y)
        q, y = p, y+1


@cache
def splits(t, y):
    """All ordered lists, preserving multiplicity even when sorted parts coincide."""
    if y == 0:
        return ((),) if t == 0 else ()
    return tuple((i,) + tail for i in range(t+1) for tail in splits(t-i, y-1))


def parity(pts):
    result = set()

    def visit(j, slots, parts):
        if j == len(pts):
            result.symmetric_difference_update([tuple(sorted(filter(bool, parts), reverse=True))])
            return
        x, y = pts[j]
        for s in slots:
            if s >= x+y:
                for v in splits(s-x-y, y):
                    visit(j+1, slots - {s}, parts+v)

    visit(0, set(range(len(pts))), ())
    return frozenset(result)


def classes(n):
    data = defaultdict(list)
    for e in paths(n):
        pts = tuple(points(e))
        area = sum(x for x, _ in pts)
        bounce = sum(y for _, y in pts)
        assert area == sum(x-j for j, x in enumerate(e, 1))
        data[area, bounce].append(parity(pts))
    assert sum(map(len, data.values())) == comb(2*n, n)//(n+1)
    return data


def eliminate(rows):
    """Paper's direct operation in the given path order."""
    saved = {}
    for pos, row in enumerate(rows):
        while row and max(row) in saved:
            row = row ^ saved[max(row)][1]
        if not row:
            return None
        saved[max(row)] = (pos, row)
    return {key: value[0] for key, value in saved.items()}


def encoded(rows, labels):
    """Retain only pivot columns, with the largest partition at bit zero."""
    return tuple(sum(1 << j for j, col in enumerate(labels) if col in row) for row in rows)


def feasible(rows, subset):
    """Invertibility of the minor on this subset and the first |subset| columns."""
    width = (1 << len(subset)) - 1
    seen = {}
    for i in subset:
        x = rows[i] & width
        while x and (b := x.bit_length()) in seen:
            x ^= seen[b]
        if not x:
            return False
        seen[x.bit_length()] = x
    return True


def matching_count(left, right, labels):
    """All possible matchings, stored as a compressed trie of image lists."""
    L, R = encoded(left, labels), encoded(right, labels)
    # Node 0 is the singleton language {empty word}. Nonempty nodes branch
    # on the image of the least remaining source row.
    nodes = [()]

    @cache
    def node(arcs):
        nodes.append(arcs)
        return len(nodes)-1

    @cache
    def union(ids):
        if len(ids) == 1:
            return next(iter(ids))
        children = defaultdict(set)
        for u in ids:
            for target, child in nodes[u]:
                children[target].add(child)
        return node(tuple((v, union(frozenset(c))) for v, c in sorted(children.items())))

    @cache
    def insert(u, pos, v):
        if pos == 0:
            return node(((v, u),))
        return node(tuple((x, insert(y, pos-1, v)) for x, y in nodes[u]))

    @cache
    def predecessors(rows, subset):
        return tuple((pos, i, rest) for pos, i in enumerate(subset)
                     if feasible(rows, rest := subset[:pos] + subset[pos+1:]))

    @cache
    def solve(s, t):
        if not s:
            return 0
        choices = {insert(solve(ss, tt), pos, j)
                   for pos, _, ss in predecessors(L, s)
                   for _, j, tt in predecessors(R, t)}
        assert choices
        return union(frozenset(choices))

    @cache
    def size(u):
        return sum(size(y) for _, y in nodes[u]) if u else 1

    indices = tuple(range(len(labels)))
    return size(solve(indices, indices))


def direct(left, right):
    """Independent check over literal orders, without any minor tests."""
    def outcomes(rows):
        orders = set()
        for perm in permutations(range(len(rows))):
            ans = eliminate([rows[i] for i in perm])
            orders.add(tuple(perm[ans[k]] for k in sorted(ans)))
        return orders

    left_orders, right_orders = outcomes(left), outcomes(right)
    return len({tuple(sorted(zip(u, v))) for u in left_orders for v in right_orders})


def count(n, compare=False):
    data = classes(n)
    pivots = {ab: eliminate(rows) for ab, rows in data.items()}
    product = 1
    for (a, b), left in data.items():
        if (b, a) not in data or pivots[a, b] is None or pivots[b, a] is None:
            return 0
        if pivots[a, b].keys() != pivots[b, a].keys():
            return 0
        if a >= b:
            continue
        right = data[b, a]
        labels = sorted(pivots[a, b], reverse=True)
        factor = matching_count(left, right, labels)
        if compare:
            assert factor == direct(left, right)
        product *= factor
    return product


def check():
    cases = [(4, 6, 7, 7, 7, 7, 7), (5, 5, 7, 7, 7, 7, 7),
             (2, 2, 4, 4, 5, 6, 7), (1, 2, 4, 5, 5, 6, 7)]
    p, q, u, v = [parity(tuple(points(e))) for e in cases]
    assert p == v == {(2,)} and q == u == {(2,), (1, 1)}
    assert matching_count([p, q], [u, v], [(2,), (1, 1)]) == 2
    for n in range(8):
        print(n, count(n, compare=True))


if __name__ == "__main__":
    check()
