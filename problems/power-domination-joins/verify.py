"""Compare the profile join formula with direct observation and sensor deletion."""
from functools import cache
from itertools import combinations


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def observes(g, chosen):
    seen = chosen
    for i in bits(chosen):
        seen |= g[i]
    while True:
        for i in bits(seen):
            unseen = g[i] & ~seen
            if unseen.bit_count() == 1:
                seen |= unseen
                break
        else:
            return seen.bit_count() == len(g)


@cache
def direct(g):
    """Compute cost[t] for t = k+1 by the fewest deletions causing failure."""
    n = len(g)
    assert n
    fail = [0] * (1 << n)
    cost = [0] + [float('inf')] * n
    for s in range(1, 1 << n):
        if observes(g, s):
            fail[s] = 1 + min(fail[s ^ (1 << i)] for i in bits(s))
            for t in range(1, fail[s]+1):
                cost[t] = min(cost[t], s.bit_count())
    return cost


def operand(g, t):
    ids = [i for i, row in enumerate(g) if row]
    core = tuple(sum(1 << j for j, v in enumerate(ids) if g[u] >> v & 1) for u in ids)
    iso = len(g) - len(core)
    profile = direct(core) if core else [0] * (t+1)
    for r in range(t+1):
        base = profile[r] if r < len(profile) else float('inf')
        extra = 0 if iso < 2 or not r else (
            iso-1 if r == 1 else iso if r == 2 else float('inf'))
        yield r, base + extra


def predicted(g, h, t):
    best = float('inf')
    for r, u in operand(g, t):
        for s, v in operand(h, t):
            a, b = max(t-s, u), max(t-r, v)
            if a <= len(g) and b <= len(h):
                best = min(best, max(t, a+b))
    return best


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        g = [0] * n
        for i in bits(mask):
            a, b = pairs[i]
            g[a] |= 1 << b
            g[b] |= 1 << a
        yield tuple(g)


def join(g, h):
    cross = ((1 << len(h))-1) << len(g)
    return tuple(row | cross for row in g) + tuple(
        (row << len(g)) | ((1 << len(g))-1) for row in h)


if __name__ == '__main__':
    operands = [g for n in range(1, 5) for g in graphs(n)]
    checked = 0
    for i, g in enumerate(operands):
        for h in operands[i:]:
            actual = direct(join(g, h))
            for t in range(1, len(actual)):
                assert predicted(g, h, t) == actual[t], (g, h, t)
                checked += 1
    print(f'{checked} checks, all unordered pairs of labeled operands of orders 1–4')
