"""Exact arithmetic test for Zhao, Yan and Lu's rounding exceptions.

Run with no arguments for self-tests, or with t >= 4 to evaluate a specific order.
No floating point or external libraries are used.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import prod
from sys import argv

# Low four bits encode private colors x1,x2,y1,y2. Higher bits contain
# up to two distinguished common colors and two unmarked representatives.
REGULAR = (240 | 5, 240 | 10, 240 | 9, 240 | 6)  # 11,22,12,21
PURE = (240 | 3, 240 | 12)


def exceptional_lists(q):
    """Orbit representatives, as (number of distinguished colors, list masks)."""
    yield 0, ()
    first = 255 ^ 1 ^ 16  # omit x1 and one common color
    yield 1, (first,)
    if q >= 4:
        yield 2, (255 ^ 16 ^ 32,)
    for marked in range(1, min(2, q-2) + 1):
        for missing in (1, 2, 4):
            yield marked, (first, 255 ^ missing ^ (8 << marked))


def noncross_pairs(q, marked):
    """Bit mask of the pair and how often it occurs, excluding private pairs."""
    ordinary = q-2-marked
    for i in range(4, 4+marked):
        for j in range(4, 4+marked):
            yield (1 << i) | (1 << j), 1
        for x in range(4):
            yield (1 << i) | (1 << x), 1
        if ordinary:
            yield (1 << i) | 64, 2*ordinary
    if ordinary:
        yield 64, ordinary
        if ordinary > 1:
            yield 64 | 128, ordinary*(ordinary-1)
        for x in range(4):
            yield 64 | (1 << x), ordinary


def common_count(q, t):
    return q*(q-1)**t + q*(q-1)*(q-2)**t


def minimum_in_test(q, t):
    """Minimum of the bounded family. Exact for deciding a strict deficit."""
    assert q >= 3 and t >= 4
    best = common_count(q, t)
    witness = None

    @lru_cache(None)
    def paired(n, u):
        return (q*(q-2))**u * (q-1)**(2*(n-u))

    @lru_cache(None)
    def contribution(one, two):
        # one lists hit exactly one distinct color and two hit two.
        return (q-1)**one * (q-2)**two * q**(t-one-two)

    for h, specials in exceptional_lists(q):
        for px in range(4):
            for py in range(4-px):
                fixed = specials + (PURE[0],)*px + (PURE[1],)*py
                omitted = sum(2-((c>>4)&3).bit_count() for c in specials)
                diagonal_lower = (q-2)*(q-1)**t + omitted*(q-1)**(t-1)
                m = t - len(fixed)
                if m < 0:
                    continue
                for d, e in product(range(-4, 5), repeat=2):
                    free = m - abs(d) - abs(e)
                    if free < 0 or free % 2:
                        continue
                    n = free//2
                    leftover = (max(d,0), max(-d,0), max(e,0), max(-e,0))
                    tail = fixed + tuple(mask for mask, k in zip(REGULAR, leftover)
                                         for _ in range(k))
                    cross = [prod(q-(mask & z).bit_count() for mask in tail)
                             for z in (5, 10, 9, 6)]
                    # u pairs of opposite types 11,22, and n-u pairs 12,21.
                    gap = abs(d)-abs(e)-2*n
                    low = max(0, (-44-gap+3)//4)
                    high = min(n, (44-gap)//4)
                    score, u = min(((cross[0]+cross[1])*paired(n,u)
                                    + (cross[2]+cross[3])*paired(n,n-u),u)
                                   for u in range(low, high+1))
                    if score + diagonal_lower >= best:
                        continue
                    counts = tuple(v+(u if j<2 else n-u) for j,v in enumerate(leftover))
                    for mask, mult in noncross_pairs(q,h):
                        ones = twos = 0
                        for c, k in zip(REGULAR, counts):
                            num = (mask & c).bit_count()
                            if num == 1:
                                ones += k
                            elif num == 2:
                                twos += k
                        for c in fixed:
                            num = (mask & c).bit_count()
                            ones += num == 1
                            twos += num == 2
                        score += mult*contribution(ones,twos)
                        if score >= best:
                            break
                    if score < best:
                        best, witness = score, (fixed, counts)
    return best, witness


def below_crossing(q, t):
    """True if q < R(t), equivalently T0(q) < t at q >= 3."""
    return 16*(q*(q-2))**t < (q-1)**(2*t)


def threshold(t):
    assert t >= 4
    lo, hi = 2, t+2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if below_crossing(mid,t):
            lo = mid
        else:
            hi = mid
    if lo == 2 or not below_crossing(lo,t) or below_crossing(lo,t-3):
        return hi, False
    score, _ = minimum_in_test(lo,t)
    exception = score == common_count(lo,t)
    return (lo if exception else hi), exception


def literal(q, fixed, counts):
    """Reconstruct actual q-lists to test the compressed arithmetic."""
    shared = set(range(4,q+2))
    left = {0,1} | shared
    right = {2,3} | shared
    masks = fixed + tuple(c for c,n in zip(REGULAR,counts) for _ in range(n))
    lists = [{i for i in range(q+2) if i >= 8 or (mask>>i)&1} for mask in masks]
    assert all(len(s)==q for s in lists)
    return sum(prod(len(s-{a,b}) for s in lists) for a,b in product(left,right))


def brute_three(t):
    # Every 3-list assignment with r=2 after deleting outside colors.
    lists = list(map(set,combinations(range(5),3)))
    pairs = list(product((0,1,4),(2,3,4)))
    weights = [[len(s-{a,b}) for s in lists] for a,b in pairs]
    best = common_count(3,t)
    for ids in combinations_with_replacement(range(len(lists)),t):
        total = 0
        for row in weights:
            total += prod(row[i] for i in ids)
            if total >= best:
                break
        best = min(best,total)
    return best


def check_grouping():
    """Compare representative masks to full lists in every omission pattern."""
    from random import Random
    rng = Random(43124)
    tested = 0
    for q in range(3,19):
        for h, special in exceptional_lists(q):
            for _ in range(5):
                px = rng.randrange(4)
                py = rng.randrange(4-px)
                tail = special+(PURE[0],)*px+(PURE[1],)*py
                counts = tuple(rng.randrange(4) for _ in REGULAR)
                masks = tail+tuple(k for k,n in zip(REGULAR,counts) for _ in range(n))
                score = sum(prod(q-(mask&z).bit_count() for mask in masks)*mul
                            for z,mul in noncross_pairs(q,h))
                score += sum(prod(q-(mask&z).bit_count() for mask in masks)
                             for z in (5,10,9,6))
                assert literal(q,tail,counts)==score
                tested += 1
    assert tested == 700


def check():
    check_grouping()
    assert common_count(3,10)==3078
    assert literal(3,(),(3,3,3,3))==11264 < common_count(3,12)==12294
    expected = {3:[10,11],4:[24,25],5:[43],6:[68,69],7:[99],8:[135],9:[]}
    for q in range(3,10):
        t = 1
        while not below_crossing(q,t):
            t += 1
        results = []
        for n in range(t,t+3):
            score,witness = minimum_in_test(q,n)
            if witness is not None:
                assert literal(q,*witness)==score < common_count(q,n)
            if q == 3:
                assert brute_three(n)==score
            results.append((n, q if witness is None else q+1))
        assert [n for n,value in results if value==q]==expected[q]
        print("q =",q," (t, threshold)", results, flush=True)


if __name__ == "__main__":
    if len(argv)==1:
        check()
    else:
        for t in map(int,argv[1:]):
            print(t,threshold(t))
