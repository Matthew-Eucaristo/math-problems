"""Compare the compressed enumeration with all permutations, and test longer runs."""
from collections import Counter
from functools import cache
from itertools import permutations, product


def defects(p):
    """Definitions 2.1 to 2.3, with LIS lengths by backward dynamic programming."""
    n = len(p)
    lengths = [1] * n
    inversions = 0
    for s in reversed(range(n)):
        for t in range(s+1, n):
            if p[t] > p[s]:
                lengths[s] = max(lengths[s], 1 + lengths[t])
            else:
                inversions += 1
    major = sum(k for k in range(1, n) if p[k-1] > p[k])
    raj = n*(n+1)//2 - sum(lengths)
    return raj-inversions, raj-major


def append(p, k):
    return tuple(x + (x >= k) for x in p) + (k,)


@cache
def suffix(i, d, n):
    if n == 0:
        return int(i == 0)
    return suffix(i, i, n-1) + sum(
        suffix(i-c, c, n-1) for c in range(min(i, d)+1))


def prefixes(i, j):
    """Return the short counts and a multiset of (base, longRuns, remaining, cap)."""
    B = 2*i + j + 1
    short = Counter()
    branches = Counter()

    def visit(p, run, long):
        a, b = defects(p)
        if a > i or b > j:
            return
        n = len(p)
        if n < B:
            if (a, b) == (i, j):
                short[n] += 1
            for k in range(1, n+2):
                visit(append(p, k), 0, 0)
        elif b == j:
            branches[n, long, i-a, min(i-a, p[-1]-1)] += 1
        else:
            for k in range(1, min(p[-1], i-a+1)+1):
                if k > 1 or run < B:
                    visit(append(p, k), run+1 if k == 1 else 0, long)
            for r in range(1, j-b+1):
                k = n+1-r
                if k > p[-1]:
                    visit(append(p, k), 0, long + (run == B))

    visit((1,), 0, 0)
    return short, branches


def expand(short, branches, N):
    out = [short[n] for n in range(N+1)]
    for (length, h, i, d), copies in branches.items():
        seq = [suffix(i, d, m) for m in range(N-length+1)]
        for _ in range(h):
            for k in range(1, len(seq)):
                seq[k] += seq[k-1]
        for k, x in enumerate(seq):
            out[length+k] += copies*x
    return out


def numerator(seq, i, j):
    for step in [2]*(i+1) + [1]*j:
        seq = [seq[0]] + [v-step*u for u, v in zip(seq, seq[1:])]
    while seq and seq[-1] == 0:
        seq.pop()
    return seq


def run():
    exact = [Counter()] + [
        Counter(map(defects, permutations(range(1, n+1)))) for n in range(1, 10)]
    num = {}
    for i, j in product(range(3), range(4)):
        if i+j > 3:
            continue
        short, branches = prefixes(i, j)
        B = 2*i + j + 1
        bound = B + 2*i + 2*j + B*j
        seq = expand(short, branches, bound+16)
        for n, counter in enumerate(exact):
            assert seq[n] == counter[i, j], (i, j, n)
        if j:
            assert any(h > 0 for _, h, _, _ in branches)
        num[i, j] = numerator(seq, i, j)
        assert len(num[i, j]) <= bound+1
        print((i, j), num[i, j])
    assert num[0, 0] == [0, 1]
    assert num[0, 1] == num[1, 0] == [0, 0, 0, 1]
    assert num[1, 1] == [0, 0, 0, 0, 2, -3]
    assert num[2, 0] == [0, 0, 0, 0, 3, -5]
    assert num[0, 2] == [0, 0, 0, 0, 3, -2]
    print(f"{len(num)} pairs agree with all {sum(map(Counter.total, exact)):,} "
          "nonempty permutations through length 9.")


if __name__ == "__main__":
    run()
