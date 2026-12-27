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


def check_bands(n):
    """Rebuild the profiles, then test three consecutive side relations."""
    cost = catalogue(n)
    assert len(cost) == {23: 28874, 24: 31743}[n]
    frontier = profiles(cost, 11, 4)
    assert len(frontier) == 70372 and all(d == 4 for _, d in frontier)
    # The first coordinate singles out the top corner. Rotation takes
    # that corner to the next one. Keep the order of every side cyclic.
    row = [isqrt(i) for i in range(n * n)]
    offset = [i - r * r for i, r in enumerate(row)]
    c = [r - (j + 1) // 2 for r, j in zip(row, offset)]
    turn = [
        1 << ((n - 1 - z) ** 2 + 2 * (n - 1 - r) + j % 2)
        for r, j, z in zip(row, offset, c)
    ]

    def rotate(p):
        return sum(turn[i] for i in bits(p))

    a = (1 << 121) - 1
    b = rotate(a)
    opposite = rotate(b)
    core = a | b | opposite
    assert all(not (p & a and p & b) for p in cost)
    assert all(not (p & opposite and any(c[i] < 6 for i in bits(p))) for p in cost)
    zero = [p for p, d in cost.items() if d == 0 and not p & core]
    live = [(p, rotate(p)) for p, _ in frontier]
    counts = {23: [59156, 7327, 984, 0], 24: [43858, 10967, 1205, 653, 0]}

    for width, expected in enumerate(counts[n], 2):
        live = side_pass(live, width, core, c, zero)
        print(n, "width", width, "profiles", len(live), flush=True)
        assert len(live) == expected
    assert not live


def side_pass(live, width, core, c, zero):
    # Only keep cells in a side band outside the tips, plus any cell
    # a zero footprint touching that band could occupy.
    target = sum(1 << i for i, z in enumerate(c) if z < width) & ~core
    tiles = [p for p in zero if p & target]
    view = target
    for p in tiles:
        view |= p
    cover, compact, universe = make_cover(target, tiles, view, c)
    # At a tip the same full profile must supply both its traces.
    # A path alternates side completions and turns through a tip.
    traces = [(compact(p), compact(q)) for p, q in live]
    turns = {}
    for x, y in traces:
        turns.setdefault(y, set()).add(x)
    incoming = {y: 1 << i for i, y in enumerate(turns)}
    relation = {}
    for x, _ in traces:
        if x in relation:
            continue
        relation[x] = sum(
            bit
            for y, bit in incoming.items()
            if not (x & y) and cover(universe ^ (x | y))
        )
    cover.cache_clear()
    # Compose one side with a turn and another side, twice. Each
    # relation maps an outgoing trace to a bit set of incoming traces.
    paths = relation
    for _ in range(2):
        after_turn = []
        for possible in turns.values():
            reach = 0
            for x in possible:
                reach |= paths[x]
            after_turn.append(reach)
        paths = {}
        for x, ends in relation.items():
            reach = 0
            for j in bits(ends):
                reach |= after_turn[j]
            paths[x] = reach
    return [pair for pair, (x, y) in zip(live, traces) if paths[x] & incoming[y]]


def make_cover(target, tiles, view, c):
    # Number the required cells from the side inwards. Then the
    # least significant missing bit chooses a fixed branching cell.
    ordered = sorted(bits(target), key=c.__getitem__) + list(bits(view ^ target))
    move = {v: 1 << j for j, v in enumerate(ordered)}

    def compact(p):
        return sum(move[i] for i in bits(p & view))

    needed = (1 << target.bit_count()) - 1
    universe = (1 << len(ordered)) - 1
    choices = [[] for _ in range(target.bit_count())]
    for p in map(compact, tiles):
        for i in bits(p & needed):
            choices[i].append(p)

    @lru_cache(1200000)
    def cover(free):
        if not free & needed:
            return True
        for p in choices[(free & -free).bit_length() - 1]:
            if free & p == p and cover(free ^ p):
                return True
        return False

    return cover, compact, universe


def check_pair(n, h, last):
    # A loss of 13 forces at least one side with two 4-tips
    # and no extra loss on the intervening band.
    cost = catalogue(n)
    frontier = profiles(cost, 11, 4)
    assert len(frontier) == 70372 and all(d == 4 for _, d in frontier)
    # Extending the scan cannot spend any more loss. Sweep a row in
    # reverse order within each row to avoid repeating the C++ split.
    states = {m for m, _ in frontier}
    del frontier
    zero = [p for p, d in cost.items() if not d]
    for r in range(11, h):
        for i in range((r + 1) ** 2 - 1, r * r - 1, -1):
            cell = 1 << i
            earlier_rows = (1 << (r * r)) - 1
            later_columns = ((1 << ((r + 1) ** 2)) - 1) ^ ((1 << (i + 1)) - 1)
            placed = earlier_rows | later_columns
            options = [p for p in zero if p & cell and not p & placed]
            new = set()
            add = new.add
            for m in states:
                if cell & m:
                    add(m)
                else:
                    for p in options:
                        if not m & p:
                            add(m | p)
            states = new
        print(n, "rows", r + 1, "count", len(states), flush=True)
    coords = []
    for r in range(n):
        for j in range(2 * r + 1):
            coords.append((n - r - 1, j // 2, r - (j + 1) // 2))
    number = {v: i for i, v in enumerate(coords)}
    rotate = [1 << number[z, x, y] for x, y, z in coords]
    tips = [
        sum(1 << i for i, v in enumerate(coords) if v[a] >= n - h) for a in range(3)
    ]
    core = tips[0] | tips[1] | tips[2]
    bands = [sum(1 << i for i, v in enumerate(coords) if v[a] < last) for a in range(3)]
    for p, d in cost.items():
        assert sum(bool(p & t) for t in tips) <= 1
        assert not (p & tips[2] and p & bands[2])
        if d and not p & core:
            assert not all(p & s for s in bands)
    # Only the occupied cells outside the first h rows can affect
    # a side. Project them onto the widest test first.
    col = [v[2] for v in coords]
    zero = [p for p in zero if not p & core]
    widest = bands[2] & ~core
    for p in zero:
        if p & bands[2]:
            widest |= p
    left = {p & widest for p in states}
    right = {sum(rotate[i] for i in bits(p & ~core)) & widest for p in states}
    assert len(states) == 871760
    print(n, "traces", len(left), len(right), flush=True)
    del states
    prev = 0
    possible = [(0, 0)]
    for width in range(3, last + 1):
        target = sum(1 << i for i, z in enumerate(col) if z < width) & ~core
        tiles = [p for p in zero if p & target]
        view = target
        for p in tiles:
            view |= p
        assert not prev & ~view and not view & ~widest

        def group(items, prev=prev, view=view):
            groups = {}
            for p in items:
                groups.setdefault(p & prev, set()).add(p & view)
            return groups

        x, y = group(left), group(right)
        cover, compact, universe = make_cover(target, tiles, view, col)
        out = []
        for a, b in possible:
            for u, v in product(x[a], y[b]):
                if not u & v and cover(universe ^ compact(u | v)):
                    out.append((u, v))
        cover.cache_clear()
        possible = out
        prev = view
        print(n, "width", width, "pairs", len(possible), flush=True)
        if width >= 4:
            assert len(possible) == [1252, 1876, 1008, 0][width - 4]
    assert not possible


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    import sys

    for size in map(int, sys.argv[1:] or [22, 17, 23, 24, 29]):
        if size in (17, 22):
            solve(size)
        elif size in (23, 24):
            check_bands(size)
        elif size == 29:
            check_pair(29, 14, 7)
        else:
            raise SystemExit("Expected a board size in 17, 22, 23, 24, 29")
