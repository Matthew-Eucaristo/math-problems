"""Exact counts, with an independent definition-based test. Python 3.10+."""
from collections import Counter
from itertools import permutations
from math import factorial


def direct(p):
    """Compute raj, inv, maj directly, without profile updates."""
    n = len(p)
    lengths = [1] * n
    inv = maj = 0
    for i in reversed(range(n)):
        if i + 1 < n and p[i] > p[i + 1]:
            maj += i + 1
        for j in range(i + 1, n):
            if p[i] > p[j]:
                inv += 1
            else:
                lengths[i] = max(lengths[i], 1 + lengths[j])
    raj = n * (n + 1) // 2 - sum(lengths)
    return raj - inv, raj - maj


def joint(n):
    states = Counter({((0,), -1, 0, 0, 0): 1})
    for m in range(n):
        nxt = Counter()
        for (f, first, asc, i, j), count in states.items():
            for r, value in enumerate(f):
                a = asc + (r <= first)
                g = tuple(max(x, value + 1) for x in f[:r+1]) + f[r:]
                nxt[g, r, a, i + m - r - value, j + a - value] += count
        states = nxt
    ans = Counter()
    for (_, _, _, i, j), count in states.items():
        ans[i, j] += count
    return ans


def bounded_i(n, k):
    """Counts at all I values through k, forgetting the first rank and ascents."""
    cap = k + 1
    states = Counter({((0,), 0): 1})
    for _ in range(n):
        nxt = Counter()
        for (e, i), count in states.items():
            for r, cost in enumerate(e):
                if i + cost <= k:
                    g = tuple(min(cap, x+1, r-t+cost) for t, x in enumerate(e[:r+1]))
                    nxt[g + e[r:], i + cost] += count
        states = nxt
    ans = Counter()
    for (_, i), count in states.items():
        ans[i] += count
    return ans


def bounded_j(n, k):
    """Counts at all J values through k, forgetting the total number of ascents."""
    cap = k + 2
    states = Counter({((1,), -1, 0): 1})
    for _ in range(n):
        nxt = Counter()
        for (d, first, j), count in states.items():
            for r, value in enumerate(d):
                a = int(r <= first)
                cost = value + a - 1
                if j + cost <= k:
                    g = tuple(min(x + a, cost) for x in d[:r+1])
                    g += tuple(min(cap, x + a) for x in d[r:])
                    nxt[g, r, j + cost] += count
        states = nxt
    ans = Counter()
    for (_, _, j), count in states.items():
        ans[j] += count
    return ans


def check():
    for n in range(9):
        ref = Counter(map(direct, permutations(range(n))))
        assert joint(n) == ref and sum(ref.values()) == factorial(n)
        for k in (0, 1, 2, 3, n * n):
            x, y = Counter(), Counter()
            for (i, j), count in ref.items():
                if i <= k:
                    x[i] += count
                if j <= k:
                    y[j] += count
            assert (x, y) == (bounded_i(n, k), bounded_j(n, k))
    print("All 46,234 permutations of sizes 0..8 agree, including both clipped transfers.")
    for n in (8, 12, 16):
        print(n, "I:", dict(sorted(bounded_i(n, 2).items())),
              "J:", dict(sorted(bounded_j(n, 2).items())))


if __name__ == "__main__":
    check()
