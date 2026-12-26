"""Exhaustive game and chromatic sum checks, plus a component-based strategy."""
from functools import cache
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def independent(adj, mask):
    return all(not (adj[i] & mask) for i in bits(mask))


def free(adj):
    for hood in adj:
        for x, y, z in combinations(bits(hood), 3):
            if not ((adj[x] >> y | adj[x] >> z | adj[y] >> z) & 1):
                return False
    return True


def partitions(n):
    """Enumerate set partitions, ordering their classes optimally by size."""
    if n == 0:
        yield ()
        return
    v = 1 << (n-1)
    for parts in partitions(n-1):
        yield (*parts, v)
        for i, group in enumerate(parts):
            yield (*parts[:i], group | v, *parts[i+1:])


def price(plan):
    return sum(t*x.bit_count() for t, x in enumerate(plan, 1))


@cache
def candidates(n):
    plans = [tuple(sorted(p, key=int.bit_count, reverse=True)) for p in partitions(n)]
    return sorted(plans, key=price)


def best_plan(adj):
    return next(p for p in candidates(len(adj)) if all(independent(adj, c) for c in p))


def restrict(adj, keep):
    names = tuple(bits(keep))
    return tuple(sum(1 << j for j, v in enumerate(names) if adj[u] >> v & 1)
                 for u in names)


@cache
def game(adj):
    """Independently evaluate every marking, including nonmaximal replies."""
    if not adj:
        return 0
    all_vertices = (1 << len(adj)) - 1
    cost = [10**6] * (1 << len(adj))
    for take in range(1, all_vertices+1):
        if independent(adj, take):
            cost[take] = game(restrict(adj, all_vertices ^ take))
    # Subset minima: after bit i we may drop that bit from the marked set.
    for i in range(len(adj)):
        b = 1 << i
        for mask in range(b, all_vertices+1):
            if mask & b:
                cost[mask] = min(cost[mask], cost[mask ^ b])
    return max(t.bit_count()+cost[t] for t in range(1, all_vertices+1))


def sweep(adj, slots, marks):
    """Return the current reply, revised slots, and each intermediate reply."""
    out = list(slots)
    carry = 0
    history = []
    for i in range(len(slots)-1, -1, -1):
        current = slots[i]
        pending = current | carry
        early = 0
        while pending:
            front = pending & -pending
            seen = 0
            while front:
                seen |= front
                hood = 0
                for v in bits(front):
                    hood |= adj[v]
                front = hood & pending & ~seen
            pending ^= seen
            a, b = current & seen, carry & seen
            assert abs(a.bit_count()-b.bit_count()) <= 1
            early |= a if a.bit_count() > b.bit_count() and not a & ~marks else b
        out[i] = (current | carry) ^ early
        assert early.bit_count() >= (current & marks).bit_count()
        assert not early & ~marks
        assert independent(adj, early) and independent(adj, out[i])
        history.append(early)
        carry = early
    assert carry and price(slots)-price(out) == sum(x.bit_count() for x in history)
    assert price(slots) >= price(out)+marks.bit_count()
    left = sum(slots)
    for group in [carry, *out]:
        assert group & ~left == 0
        left ^= group
    assert not left
    return carry, out, history


def graph(n, mask):
    adj = [0]*n
    for i, (a, b) in enumerate(combinations(range(n), 2)):
        if mask >> i & 1:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
    return tuple(adj)


def exhaustive():
    total = cf = sweeps = 0
    for n in range(7):
        for data in range(1 << (n*(n-1)//2)):
            adj = graph(n, data)
            schedule = best_plan(adj)
            v, optimum = game(adj), price(schedule)
            total += 1
            assert v >= optimum
            if free(adj):
                cf += 1
                assert v == optimum
                # At least one labeling of every graph has nondecreasing degrees.
                deg = list(map(int.bit_count, adj))
                if deg == sorted(deg):
                    for a in range(1, 1 << n):
                        take, _, _ = sweep(adj, schedule, a)
                        assert a.bit_count() + game(restrict(adj, ((1 << n)-1) ^ take)) <= v
                        sweeps += 1
    claw = (14, 1, 1, 1)
    assert not free(claw) and (game(claw), price(best_plan(claw))) == (6, 5)
    print(f'{total} labeled graphs, {cf} claw-free, {sweeps} one-round sweeps.')


def rectangles():
    rng = Random(32287)
    played = steps = 0
    for m, n in [(1, 5), (2, 3), (4, 5), (6, 6), (6, 9), (12, 17)]:
        adj = tuple(sum(1 << j for j in range(m*n) if i != j and
                        (i//n == j//n or i % n == j % n)) for i in range(m*n))
        for _ in range(12):
            slots = [sum(1 << (r*n+(r+t) % n) for r in range(m)) for t in range(n)]
            live = (1 << (m*n))-1
            cost = 0
            while live:
                marks = rng.getrandbits(m*n) & live or (live & -live)
                take, slots, _ = sweep(adj, slots, marks)
                assert not take & ~live
                live ^= take
                left = live
                for group in slots:
                    assert group & ~left == 0
                    left ^= group
                assert not left
                cost += marks.bit_count()
                steps += 1
            assert cost <= m*n*(n+1)//2
            played += 1
    print(f'{played} seeded rectangle games, {steps} rounds.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    exhaustive()
    rectangles()
