"""Two independent finite checks. Requires Python 3.10 or later."""
from itertools import combinations
from math import comb, lcm


def witnesses(n):
    all_bits = (1 << n)-1
    values = set()
    for i, j in combinations(range(n), 2):
        pair = (1 << i) | (1 << j)
        fam = {(1 << i), (1 << j), pair}
        fam.update(all_bits ^ (1 << k) for k in range(n) if k not in (i, j))
        values.add(frozenset(fam))
        values.add(frozenset(all_bits ^ s for s in fam))
    return values


def comparable(x, y):
    return (x & y) in (x, y)


def legal(fam):
    # In a forbidden triple exactly one pair is comparable.
    return all(sum((comparable(x, y), comparable(x, z), comparable(y, z))) != 1
               for x, y, z in combinations(fam, 3))


def direct(n):
    """Enumerate all legal families, pruning only upon seeing a forbidden triple."""
    weights = [comb(n, i) for i in range(n+1)]
    scale = lcm(*weights)
    vertices = range(1, (1 << n)-1)
    w = [scale // weights[x.bit_count()] for x in range(1 << n)]
    conflicts = [[0] * (1 << n) for _ in range(1 << n)]
    for x, y, z in combinations(vertices, 3):
        if not legal((x, y, z)):
            conflicts[x][y] |= 1 << z

    best, winners, checked = 0, set(), 0

    def visit(fam, available, val):
        nonlocal best, winners, checked
        checked += 1
        if val > best:
            best, winners = val, set()
        if val == best:
            winners.add(frozenset(fam))
        while available:
            bit = available & -available
            available ^= bit
            y = bit.bit_length()-1
            rest = available
            for x in fam:
                rest &= ~conflicts[x][y]
            visit(fam + (y,), rest, val+w[y])

    visit((), sum(1 << v for v in vertices), 0)
    assert best == scale + scale // comb(n, 2)
    assert winners == witnesses(n)
    print(n, checked, "legal families,", len(winners), "maximizers")


def interval_dp(n):
    """Optimize over all chains of cuts. No layer inequalities assumed."""
    scale = lcm(*(comb(n, i) for i in range(n+1)))
    w = [scale // comb(n, i) for i in range(n+1)]
    values = [0]
    ways = [1]
    for b in range(1, n+1):
        at_b = []
        for a in range(b):
            options = [0] + [comb(b-a, j) * w[a+j] for j in range(1, b-a)]
            layer = max(options)
            total = values[a] + layer + (w[b] if b < n else 0)
            at_b.append((total, ways[a] * options.count(layer)))
        highest = max(v for v, _ in at_b)
        values.append(highest)
        ways.append(sum(c for v, c in at_b if v == highest))
    assert values[n] == scale + w[2]
    assert ways[n] == (1 if n == 4 else 2)


if __name__ == "__main__":
    for n in (4, 5):
        direct(n)
    for n in range(4, 101):
        interval_dp(n)
    print("Exact interval optimization agrees through n=100.")
