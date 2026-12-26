"""Independent exact replay. Standard Python, unbounded integer masks."""

from functools import lru_cache
from itertools import product
from math import isqrt


def bits(m):
    while m:
        low = m & -m
        yield low.bit_length() - 1
        m -= low


def catalogue(n):
    # Vertex (r,j) is up iff j is even. Number the rows 0,1,... .
    nbr = [[] for _ in range(n * n)]
    up = 0
    for v in range(n * n):
        r = isqrt(v)
        j = v - r * r
        if j % 2 == 0:
            up |= 1 << v
            for w in (
                ([v - 1] if j else [])
                + ([v + 1] if j < 2 * r else [])
                + ([v + 2 * r + 2] if r + 1 < n else [])
            ):
                nbr[v].append(w)
                nbr[w].append(v)

    # Grow from a root by attaching up to three subtrees, each of
    # size at most 4. A child may not contain its parent.
    def trees(v):
        frontier = {1 << v}
        out = set(frontier)
        for _ in range(len(nbr[v])):
            following = set()
            for a in frontier:
                for w in nbr[v]:
                    if a >> w & 1:
                        continue
                    # A branch below the root has at most two children.
                    for b in small[w]:
                        if a & b == 0 and b.bit_count() <= a.bit_count():
                            following.add(a | b)
            frontier = following
            out.update(frontier)
        return out

    # A subtree of size <=4 needs child subtrees of sizes <=2.
    # Generate all of them by trying all legal moves on connected sets.
    def rootable(p):
        cells = list(bits(p))

        @lru_cache(None)
        def endpoints(weights):
            if weights.count(0) == len(weights) - 1:
                return {cells[next(i for i, x in enumerate(weights) if x)]}
            out = set()
            for i, x in enumerate(weights):
                if not x:
                    continue
                for j, y in enumerate(weights):
                    if y >= x and cells[j] in nbr[cells[i]]:
                        a = list(weights)
                        a[i] = 0
                        a[j] += x
                        out.update(endpoints(tuple(a)))
            return out

        return endpoints((1,) * len(cells))

    small = [set() for _ in nbr]
    current = {1 << v for v in range(n * n)}
    for size in range(1, 5):
        for p in current:
            for v in rootable(p):
                small[v].add(p)
        if size < 4:
            current = {
                p | 1 << w
                for p in current
                for v in bits(p)
                for w in nbr[v]
                if not (p >> w & 1)
            }

    tiles = set().union(*(trees(v) for v in range(n * n)))
    cost = {p: 4 - (p & up).bit_count() for p in tiles}
    assert min(cost.values()) == 0
    return cost


def profiles(cost, h, limit):
    # Cover the first h rows, processing each uncovered cell exactly once.
    options = [[] for _ in range(h * h)]
    for p, d in cost.items():
        i = (p & -p).bit_length() - 1
        if i < h * h:
            options[i].append((p, d))
    states = {(0, 0)}
    for v, choices in enumerate(options):
        new = set()
        for p, d in states:
            if p >> v & 1:
                new.add((p, d))
            else:
                for b, w in choices:
                    if d + w <= limit and not p & b:
                        new.add((p | b, d + w))
        states = new
    return states


def tester(cost, fixed, required, exceptions=()):
    """All cells in fixed are blocked. Allow at most one exception."""
    extra = set(exceptions)
    allowed = [
        (p, int(p in extra))
        for p, d in cost.items()
        if not p & fixed and p & required and (not d or p in extra)
    ]
    scope = required
    choices = {}
    for p, d in allowed:
        scope |= p
        for v in bits(p & required):
            choices.setdefault(v, []).append((p, d))
    order = sorted(bits(required & ~fixed), key=lambda v: len(choices.get(v, ())))
    choices = [(1 << v, choices.get(v, ())) for v in order]

    @lru_cache(350000)
    def ok(free, slack):
        if not free & required:
            return True
        best = 100000
        for bit, opts in choices:
            if bit & free:
                take = []
                for p, d in opts:
                    if d <= slack and free & p == p:
                        take.append((p, d))
                        if len(take) == best:
                            break
                if not take:
                    return False
                if len(take) < best:
                    best = len(take)
                    branch = take
                    if best == 1:
                        break
        return any(ok(free ^ p, slack - d) for p, d in branch)

    return lambda used: ok(scope & ~(used | fixed), int(bool(extra)))


def solve(n):
    cost = catalogue(n)
    xyz = []
    for i in range(n):
        for j in range(2 * i + 1):
            xyz.append((n - 1 - i, j // 2, i - (j + 1) // 2))
    number = {x: v for v, x in enumerate(xyz)}

    def rot(mask):
        return sum(
            1 << number[(z, x, y)] for x, y, z in map(xyz.__getitem__, bits(mask))
        )

    def tip(h):
        return (1 << (h * h)) - 1

    def band(h):
        return sum(1 << v for v, (x, y, z) in enumerate(xyz) if z < h)

    assert all(rot(p) in cost and cost[rot(p)] == d for p, d in cost.items())
    print(n, len(cost), "tiles", flush=True)
    if n == 22:
        assert not profiles(cost, 8, 2) and not profiles(cost, 11, 3)
        states = profiles(cost, 9, 3)
        assert len(states) == 8 and all(d == 3 for p, d in states)
        a = [p for p, d in states]
        b = list(map(rot, a))
        positive = {p for p, d in cost.items() if d}
        shared = {p for p in positive if p & tip(11) and p & rot(tip(11))}
        assert [sum(cost[p] == i for p in shared) for i in range(5)] == [0, 16, 3, 0, 0]
        assert all(not p & rot(rot(tip(11))) for p in shared)
        assert all(not p & rot(tip(11)) for p in positive if p & tip(9))
        req = tip(12) | rot(tip(12))
        assert all(not p & rot(rot(tip(8))) for p in positive if p & req)
        test = tester(
            cost, tip(9) | rot(tip(9)), req, [p for p, d in cost.items() if d == 1]
        )
        count = 0
        for x, y, p in product(a, b, shared):
            if x & y or (x | y) & p:
                continue
            assert not test(x | y | p)
            count += 1
        print("22:", len(shared), "shared,", count, "failed triples", flush=True)
        assert count == 1216
        return

    assert n == 17
    states = profiles(cost, 7, 4)
    a = [p for p, d in states if d == 3]
    b = [p for p, d in states if d == 4]
    assert len(a) == 40 and len(b) == 5242 and len(states) == 5282
    fixed = tip(7) | rot(tip(7))
    outside = fixed | rot(rot(tip(7)))
    assert all(not p & rot(tip(7)) for p in cost if p & tip(7))
    assert all(not p & band(3) for p in cost if p & rot(rot(tip(7))))
    extra = {p for p, d in cost.items() if d and p & band(2) and not p & outside}
    assert all(
        not p & (rot(band(3)) | rot(rot(band(3))) | rot(rot(tip(9)))) for p in extra
    )
    pair = tester(cost, fixed, band(2))
    assert not any(pair(x | rot(y)) for x, y in product(a, a))
    pair = tester(cost, fixed, band(3))
    # Store both directions of every mixed pair. Each mask in the
    # dictionaries is in the canonical orientation (tip A).
    right = {p: [] for p in a + b}
    left = {p: [] for p in a + b}
    for xs, ys in [(a, b), (b, a)]:
        for y in ys:
            ry = rot(y)
            for x in xs:
                if pair(x | ry):
                    right[x].append(y)
                    left[y].append(x)
        assert sum(len(right[x]) for x in xs) == 3340
    print("17: mixed pairs per orientation", 3340, flush=True)
    full = tip(17)
    for single, slack in [(b, 1), (a, 0)]:
        test = tester(
            cost, outside, full, [p for p in extra if cost[p] == 1] if slack else ()
        )
        count = 0
        for z in single:
            # Check CA and BC in cyclic order, with z located at C.
            at_c = rot(rot(z))
            for x, y in product(right[z], left[z]):
                # With zero slack the third side AB must also admit a
                # zero extension. The C profile misses that entire band.
                if not slack and not pair(x | rot(y)):
                    continue
                assert not test(at_c | x | rot(y))
                count += 1
        assert count == (1424 if slack else 2938)
        print("17: extra budget", slack, "rejected", count, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    solve(22)
    solve(17)
