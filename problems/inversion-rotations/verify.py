"""Independent inversion enumeration, rotation checks and exact Laurent arithmetic."""
from collections import Counter
from itertools import combinations, product, accumulate
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def paper(n, m, t=None):
    if n == 0:
        return int(m == 0 and t in (None, 0))
    r = n-m
    if not 0 <= r <= m or t is not None and not 0 <= t <= r:
        return 0
    total = 0
    for j in range((r-(t or 0))//2+1):
        if t is None:
            a, b = n+m-j, 2*m+j
            term = choose(a, b)-choose(a, b+1)
        else:
            a, b = n+m-t-j-1, r-t-2*j
            term = (t+1)*choose(a, b)-2*choose(a, b-1)
        total += choose(r+1, j)*term
    value, rem = divmod(choose(m+1, r+1)*total, m+1)
    assert not rem
    return value


def direct(n):
    # All inversion sequences, without path assumptions.
    if not n:
        return Counter({(0, 0): 1})
    out = Counter()
    for e in product(*(range(i+1) for i in range(n))):
        if any(c > 2 for c in Counter(e).values()):
            continue
        if any(b < a < c for a, b, c in combinations(e, 3)):
            continue
        descent = next(i+1 for i in range(n) if i == n-1 or e[i] > e[i+1])
        out[len(set(e)), descent-max(e)-1] += 1
    return out


def weak(total, k):
    if k == 1:
        yield (total,)
    else:
        for i in range(total+1):
            for rest in weak(total-i, k-1):
                yield (i,)+rest


def check_rotations(n, m):
    # Each block contains its vertical height, then the two UD drops.
    M, s = m+1, n-m+1
    counts = Counter()
    for vert in combinations(range(M), s):
        for j in range((s-1)//2+1):
            for south in combinations(vert, j):
                for d in range(s-2*j):
                    q = s-2*j-d
                    for drops in weak(d, 2*M+j):
                        w = [int(i in vert) for i in range(M)]
                        for p, i in enumerate(south):
                            w[i] = -1-drops[2*M+p]
                        word = tuple((v, drops[2*i], drops[2*i+1]) for i, v in enumerate(w))
                        h = [0]+list(accumulate(v-a-b for v, a, b in word))
                        assert h[-1] == q
                        levels = range(min(h), min(h)+q)
                        cuts = {max(i for i, x in enumerate(h) if x == u) for u in levels}
                        good = set()
                        for i in range(M):
                            rot = word[i:]+word[:i]
                            if min(accumulate(v-a-b for v, a, b in rot)) <= 0:
                                continue
                            good.add(i)
                            assert rot[0] == (1, 0, 0)
                            if rot[-1][1:] != (0, 0):
                                continue
                            # Invert the augmentation. Reconstruct the intermediate heights.
                            steps = [(1, 1)]
                            for k, (v, a, b) in enumerate(rot[1:], 1):
                                if v:
                                    steps.append((0, v))
                                if k < M-1:
                                    steps.append((1+a, 1-b))
                            assert len(steps) == n and sum(a > 0 for a, b in steps) == m
                            heights = list(accumulate(b-a for a, b in steps))
                            assert min(heights) >= 0 and heights[-1] == q-1
                            counts[q-1] += 1
                        assert good == cuts
    for t in range(s):
        assert counts[t] == M*paper(n, m, t)


def trace(N):
    # R_N(y) from the two-term power recurrence. Keep all degrees, including negatives.
    a, b = {0: 2}, {0: 1, 1: 1}
    for _ in range(2, N+1):
        c = Counter()
        for i, v in b.items():
            c[i] += v
            c[i+1] += v
        for i, v in a.items():
            for j in (-1, 0, 1):
                c[i+j] += v
        a, b = b, c
    return b


def root_sum(n, t, polynomial):
    # Root averaging = constant term since all exponents lie strictly between -2N and 2N.
    N = n+2
    if t is None:
        k, offset, a, b = N-3, 1, 1, -1
    else:
        k, offset, a, b = N-t-4, t+1, t+1, -2
    assert k >= 0 and min(polynomial)+offset > -2*N and max(polynomial)+offset+k+1 < 2*N
    total = sum(comb(k, j)*(a*polynomial[-offset-j]+b*polynomial[-offset-j-1])
                for j in range(k+1))
    v, rem = divmod(total, N)
    assert rem == 0
    return v


if __name__ == '__main__':
    for n in range(10):
        tally = direct(n)
        for m in range(n+1):
            for t in range(n+1):
                assert tally[m, t] == paper(n, m, t), (n, m, t)
            if 0 < n <= 7 and 0 <= n-m <= m:
                check_rotations(n, m)
        print(n, tally.total(), flush=True)
    for n in range(3, 61):
        poly = trace(n+2)
        total = 0
        for t in [*range(n//2+1), None]:
            v = root_sum(n, t, poly)
            assert v == sum(paper(n, m, t) for m in range(n+1)), (n, t)
            if t is None:
                assert total == v
            else:
                total += v
    print('Direct counts through 9, indexed rotations through 7, both power sums through 60 passed.')
