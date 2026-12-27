"""Replay the spread examples, without libraries or network access."""
from itertools import combinations, permutations, product
from collections import Counter


def graph(n, edges):
    closed = [1 << i for i in range(n)]
    for x, y in edges:
        assert x != y and not closed[x] & (1 << y)
        closed[x] |= 1 << y
        closed[y] |= 1 << x
    return closed


def augment(g, edges):
    h = g.copy()
    for x, y in edges:
        h[x] |= 1 << y
        h[y] |= 1 << x
    return h


def connected(g):
    reached = 1
    for _ in g:
        for i, row in enumerate(g):
            if reached >> i & 1:
                reached |= row
    return reached == (1 << len(g)) - 1


def can_pay(g, cost):
    # For these checks the budget never exceeds five.
    n = len(g)
    assert 2 <= cost <= 5
    if n <= cost or any(n-row.bit_count()+2 <= cost for row in g):
        return True
    return cost >= 4 and any(n-(a|b).bit_count()+4 <= cost for a,b in combinations(g,2))


def degree(g):
    return max(v.bit_count() for v in g)-1


def construction(n, d):
    assert 3 <= d and d+4 <= n <= 2*d+3 and (n,d) != (7,3)
    # 0,1 are x,y. The branch at z=2 runs through c=3, u=5, w=6.
    edges = [(0,2),(1,2),(2,3),(3,4),(3,5),(5,6)]
    edges += [(2,v) for v in range(7,d+4)]
    edges += [(6,v) for v in range(d+4,n)]
    g = graph(n,edges)
    assert connected(g) and degree(g)==d
    assert can_pay(g,5) and not can_pay(g,4)
    assert can_pay(augment(g,[(2,4)]),4)
    added = [(0 if v in (4,5) else 1,v) for v in range(3,n)]
    h = augment(g,added)
    assert degree(h) <= n-4
    assert [(i,j) for i,j in combinations(range(n),2)
            if (h[i]|h[j]).bit_count()==n] == [(0,1)]
    assert can_pay(h,4)
    for i in range(len(added)):
        assert not can_pay(augment(g,added[:i]+added[i+1:]),4)


def graphs(n, d):
    # Generate every labeled connected graph whose degrees are in decreasing
    # (weak) order. The first vertex has degree d. Sorting loses no class.
    def visit(g, i, limit):
        if i == n:
            if connected(g):
                yield g
            return
        k = g[i].bit_count()-1
        for val in ([d] if not i else range(max(1,k),limit+1)):
            for choices in combinations(range(i+1,n),val-k):
                h = augment(g,[(i,j) for j in choices])
                if all(h[j].bit_count()-1 <= val for j in range(i+1,n)):
                    yield from visit(h,i+1,val)
    yield from visit(graph(n,[]),0,d)


def encodings(g):
    # Encode the upper triangle after a degree-preserving permutation.
    groups = [[i for i,x in enumerate(g) if x.bit_count()==k]
              for k in sorted({x.bit_count() for x in g},reverse=True)]
    pairs = list(combinations(range(len(g)),2))
    def code(order):
        p = sum(order,())
        return sum(((g[p[i]] >> p[j]) & 1) << b for b,(i,j) in enumerate(pairs))
    return {code(order) for order in product(*(permutations(group) for group in groups))}


def atlas(n, d):
    seen = set()
    pairs = list(combinations(range(n),2))
    for g in graphs(n,d):
        raw = sum(((g[i] >> j) & 1) << b for b,(i,j) in enumerate(pairs))
        if raw in seen:
            continue
        orbit = encodings(g)
        assert raw in orbit and seen.isdisjoint(orbit)
        seen.update(orbit)
        key = min(orbit)
        yield key,graph(n,[e for i,e in enumerate(pairs) if key >> i & 1])


def direct(g):
    # Start at the original graph. Extend every unsuccessful purchase by
    # one new edge. A successful purchase can be minimal only if *all*
    # immediate subsets failed. This needs no structural bound on its size.
    gamma = next(k for k in range(2,6) if can_pay(g,k))
    missing = [(x,y) for x,y in combinations(range(len(g)),2) if not g[x] >> y & 1]
    small, large = None,None
    fail = {()}
    while fail:
        next_level = set()
        for f in fail:
            for i in range(f[-1]+1 if f else 0,len(missing)):
                t = f+(i,)
                if not all(t[:j]+t[j+1:] in fail for j in range(len(f))):
                    continue
                if can_pay(augment(g,[missing[j] for j in t]),gamma-1):
                    if small is None:
                        small = len(t)
                    large = len(t)
                else:
                    next_level.add(t)
        fail = next_level
    return gamma, small, large


if __name__ == '__main__':
    count = 0
    for d in range(3,25):
        for n in range(d+4,2*d+4):
            if (n,d) != (7,3):
                construction(n,d)
                count += 1
    print(count,'trees checked, including every single-edge deletion')
    for n,d in [(5,2),(6,2),(7,2),(6,3),(7,3),(7,4)]:
        stats = Counter()
        winners = []
        for key,g in atlas(n,d):
            gamma,r,u = direct(g)
            stats[gamma,u-r] += 1
            if d==n-3:
                valid = [v.bit_count()-1 for v in g
                         if v.bit_count()==d+1 or sum(x.bit_count()==d+1 and not (v & (1<<i))
                                for i,x in enumerate(g)) <= 1]
                assert gamma==4 and r==1 and u==n-2-min(valid)
            if d==2 and n>=6:
                assert u-r == (n-5 if min(v.bit_count() for v in g)==2 else n-6)
            if (n,d)==(7,3) and u-r==2:
                winners.append((key,gamma))
        if (n,d)==(7,3):
            assert sum(stats.values()) == 62
            assert len(winners)==29 and max(b for a,b in stats)==2
            assert sorted(k for k,v in winners if v==5)==[2417,4774,7708]
        if (n,d)==(6,2) or (n,d)==(7,2):
            assert sorted(b for a,b in stats)==[n-6,n-5]
        if (n,d)==(5,2):
            assert stats == Counter({(4,0):2})
        if d==n-3 and n>=6:
            assert max(b for a,b in stats)==n-4
        print((n,d),sum(stats.values()),sorted(stats.items()))
