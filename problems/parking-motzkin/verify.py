"""Motzkin shifts, direct histories and a separate reverse calculation. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb
import sys


def triangle(k, h):
    return (h+1)*comb(2*k-h,k)//(k+1)


def motzkin(n):
    values = [1]
    for i in range(1, n+1):
        values.append(values[i-1]+sum(values[j]*values[i-j-2] for j in range(i-1)))
    return values


def shifts(k):
    """M^a = U_a(z) M(z) + V_a(z) with Laurent polynomials U,V.
    V has strictly negative powers for a>=1 (or it is zero)."""
    if k == 0:
        return {0: 1}
    prev, curr = Counter(), Counter({0: 1})
    ans = Counter()
    for a in range(2, k+2):
        nxt = Counter()
        for j, c in curr.items():
            nxt[j-2] += c
            nxt[j-1] -= c
        for j, c in prev.items():
            nxt[j-2] -= c
        for j, c in nxt.items():
            ans[-k-j] += triangle(k-1,a-2)*c
        prev, curr = curr, nxt
    return {s: c for s,c in sorted(ans.items()) if c}


def target(n, k):
    return tuple(range(1,k+1))+tuple(range(n,k,-1))


def direct(n):
    answers = Counter()
    for p in product(range(n), repeat=n):
        street = [0]*n
        for i, spot in enumerate(p, 1):
            if street[spot]:
                street[street.index(0)] = street[spot]
            street[spot] = i
        answers[tuple(street)] += 1
    return answers


@lru_cache(None)
def reverse(n, active):
    # Duplicate no preferences. Each branch reopens a different occupied spot.
    if not active:
        return 1
    at = active.index(n) if n in active else len(active)
    total = reverse(n-1,active) if at == len(active) else 0
    for j in range(len(active)):
        before = list(active[:j])
        if at < j:
            before[at] = active[j]
        total += reverse(n-1,tuple(before))
    return total


def fixed_counts(n, k, M):
    return sum(c*M[n+s] for s,c in shifts(k).items())


def check():
    M = motzkin(100)
    assert shifts(1) == {0: -1, 1: 1}
    assert shifts(2) == {-1: -1, 0: 1, 1: -2, 2: 1}
    for n in range(1, 18):
        forward = direct(n) if n <= 7 else None
        for k in range(n+1):
            count = fixed_counts(n,k,M)
            assert count == reverse(n,target(n,k))
            if forward is not None:
                assert count == forward[target(n,k)]
        reverse.cache_clear()
    print('Forward through 7, reverse through 17, every initial run including the empty one.')
    for k in range(1,6):
        print('k',k,shifts(k),'count at n=12',fixed_counts(12,k,M))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    if len(sys.argv) == 1:
        check()
    else:
        n, k = map(int,sys.argv[1:])
        if not 0 <= k <= n:
            raise SystemExit('Use n >= k >= 0.')
        print(fixed_counts(n,k,motzkin(n+k)))
