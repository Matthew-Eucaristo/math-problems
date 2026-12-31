"""Independent finite checks for the degree argument. Vertices start at 0."""
from collections import Counter
from itertools import combinations
from math import comb, ceil

# Each digit pair is one edge. Each claimed pair count is checked twice.
WITNESSES = [
    (6, 10, 51, '01 02 03 04 12 13 14 25 35 45'),
    (6, 11, 35, '01 02 03 04 12 13 14 23 25 35 45'),
    (7, 12, 54, '01 02 03 04 12 13 14 25 26 35 46 56'),
    (7, 13, 38, '01 02 03 04 12 13 14 23 25 36 45 46 56'),
    (8, 14, 56, '01 02 03 04 12 13 14 23 25 36 47 56 57 67'),
    (8, 15, 41, '01 02 03 04 12 13 14 23 25 36 45 47 56 57 67'),
]


def connected(n, E):
    reached = {0}
    while True:
        size = len(reached)
        for u, v in E:
            if u in reached or v in reached:
                reached.update((u, v))
        if size == len(reached):
            return size == n


def cuts(n, E):
    for s in range(1, 1 << (n-1)):
        yield s.bit_count(), frozenset(e for e in E if (s >> e[0] ^ s >> e[1]) & 1)


def verify_witness(n, m, count, encoded):
    E = {tuple(map(int, e)) for e in encoded.split()}
    assert len(E) == m and all(0 <= i < j < n for i, j in E)
    degrees = Counter(v for e in E for v in e)
    assert min(degrees.values()) == 3 and max(degrees.values()) == 4
    shocks = [frozenset((a,b)) for a,b in combinations(E,2) if set(a)&set(b)]
    small = [cut for _,cut in cuts(n,E) if len(cut) <= 4]
    assert all(len(cut) >= 3 for cut in small)
    assert all(connected(n,E-s) for s in shocks)
    loss = 0
    for a,b in combinations(shocks,2):
        bad = not connected(n,E-a-b)
        assert bad == any(cut <= a|b for cut in small)
        loss += bad
    lower = ceil((21*(4*n-2*m)+6*(2*m-3*n)+9)/2)
    assert loss == count < lower
    print((n,m), 'failing pairs', loss, 'unbalanced at least', lower)
    # Check the exponent for every spanning tree in these graphs.
    for T in combinations(E,n-1):
        if connected(n,T):
            x = Counter(v for e in T for v in e)
            h = Counter(v for e in E-set(T) for v in e)
            F = sum(comb(x[v]-1,2)+(x[v]-1)*h[v] for v in range(n))
            assert n-2+2*(m-n+1)+F == sum(bool(set(T)&s) for s in shocks)


def comparison(n,m):
    d = 2*m//n
    h = d//2
    E = {tuple(sorted((v,(v+j)%n))) for v in range(n) for j in range(1,h+1)}
    if len(E) == m:
        return E
    step = n//2
    order = list(range(n)) if n%2==0 else [(i*step)%n for i in range(n)]
    cover = [(i, i+step) for i in range(step)] if n%2==0 else [
        tuple(sorted((order[j], order[(j+1)%n]))) for j in range(0,n,2)]
    E.update(cover[:m-len(E)])
    E.update(sorted(set(combinations(range(n),2))-E)[:m-len(E)])
    return E


def check_orders():
    for n in range(4,13):
        for m in range((3*n+1)//2,comb(n,2)+1):
            d = 2*m//n
            E = comparison(n,m)
            assert len(E) == m
            for a,cut in cuts(n,E):
                assert len(cut) >= d
                if d%2==0 and min(a,n-a)>1:
                    assert len(cut) > d
            if d%2==0:
                assert sum(sum(v in e for e in E)==d for v in range(n)) == (d+1)*n-2*m
    for n in range(4,501):
        for d in range(3,n):
            leaves = n-1-(n-2)//(d-1)
            if (d in (3,4) and n>=9) or (d>=5 and n>=d+4):
                assert comb(leaves,2) >= (n*(d-1)+1)//2
            if d%2 and d>=3 and n>d+2 and comb(leaves,2)<(n*(d-1)+1)//2:
                assert n<=8 or (d==n-3 and (n//2+1)>=5)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    for row in WITNESSES:
        verify_witness(*row)
    # Rewire one spoke of the guide's six-vertex wheel.
    wheel = '01 02 03 04 05 12 23 34 45 15'
    for graph, expected in ((wheel,60),(wheel.replace('05','25'),51)):
        E = {tuple(map(int,e)) for e in graph.split()}
        shocks = [set((a,b)) for a,b in combinations(E,2) if set(a)&set(b)]
        assert all(connected(6,E-s) for s in shocks)
        assert sum(not connected(6,E-s-t) for s,t in combinations(shocks,2))==expected
    check_orders()
    print('All comparison cuts through order 12 and capacities through 500 passed.')
