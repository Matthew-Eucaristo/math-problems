"""Finite kernel check. A loop consumes two incidences. No external packages."""
from itertools import combinations, permutations, product
from math import comb
from collections import Counter


def partitions(total, cap):
    if not total:
        yield ()
    for i in range(min(total, cap), 0, -1):
        for rest in partitions(total-i, i):
            yield (i,)+rest


def multigraphs(d, i=0):
    if i == len(d):
        yield ()
        return
    for loops in range(d[i]//2+1):
        def finish(j, left, row):
            if j == len(d):
                if not left:
                    new = d[:i]+(0,)+tuple(v-w for v,w in zip(d[i+1:], row))
                    edges = ((i,i),)*loops + tuple((i,s) for s,k in enumerate(row,i+1) for _ in range(k))
                    for tail in multigraphs(new, i+1):
                        yield edges+tail
            else:
                for count in range(min(left,d[j])+1):
                    yield from finish(j+1, left-count, row+(count,))
        yield from finish(i+1, d[i]-2*loops, ())


def connected(n, edges):
    found = {0}
    while True:
        more = found | {u for u,v in edges if v in found} | {v for u,v in edges if u in found}
        if found == more:
            return len(found) == n
        found = more


def kernels(k):
    for parts in partitions(2*k-2, 2*k-2):
        d = tuple(v+2 for v in parts)
        n = len(d)
        seen = set()
        perms = [p for p in permutations(range(n)) if tuple(d[i] for i in p)==d]
        for E in multigraphs(d):
            if E in seen or not connected(n, E):
                continue
            for p in perms:
                seen.add(tuple(sorted((min(p[i],p[j]), max(p[i],p[j])) for i,j in E)))
            # A loop requires two new vertices. At most one direct edge per pair.
            forced = {j for j,(u,v) in enumerate(E) if u==v or (j and E[j-1]==E[j])}
            if forced:
                yield n,E,forced
            else:
                for j in range(len(E)):
                    yield n,E,{j}


def expand(n,E,long):
    edges = []
    for i,(u,v) in enumerate(E):
        if i in long:
            edges.append((u,n))
            u = n
            n += 1
            if v == E[i][0]:
                edges.append((u,n))
                u = n
                n += 1
        edges.append((u,v))
    assert len(set(tuple(sorted(e)) for e in edges)) == len(edges)
    return n,edges


def count(n, E):
    k = len(E)-n+1
    states = {0: [1]}
    degree = [sum(i in e for e in E) for i in range(n)]
    valid = {}
    for u in range(n):
        if degree[u] <= 2:
            continue
        for a,b in combinations([1<<j for j,e in enumerate(E) if u in e],2):
            # Descending deleted set size prevents using a shock twice.
            for old in sorted(states, key=int.bit_count, reverse=True):
                new = old | a | b
                if new.bit_count()>k:
                    continue
                if new not in valid:
                    valid[new] = connected(n,[e for j,e in enumerate(E) if not (new>>j&1)])
                if not valid[new]:
                    continue
                src = states[old][:]
                dst = states.setdefault(new,[])
                dst.extend([0]*(len(src)+1-len(dst)))
                for i,x in enumerate(src):
                    dst[i+1] += x
    coeff = Counter()
    for row in states.values():
        coeff.update(dict(enumerate(row)))
    return tuple(coeff[i] for i in range(max(coeff)+1)), sum(comb(d,2) for d in degree)


def by_deletions(n, E):
    # Inclusion-exclusion by the exact set D of deleted edges.
    # Use component merging, independent of the reachability search above.
    counts = Counter()
    N = sum(bool(set(a)&set(b)) for a,b in combinations(E,2))
    for r in range(len(E)-n+2):
        for D in combinations(E,r):
            labels = list(range(n))
            for a,b in E:
                if (a,b) not in D:
                    left,right = labels[a],labels[b]
                    labels = [left if z==right else z for z in labels]
            if len(set(labels)) != 1:
                continue
            for j in range(r+1):
                for S in combinations(D,j):
                    ways = sum(bool(set(a)&set(b)) for a,b in combinations(S,2))
                    counts[ways] += (-1)**(r-j)
    result = [sum(v*comb(w,j) for w,v in counts.items()) for j in range(max(counts)+1)]
    while not result[-1]:
        result.pop()
    return tuple(result),N


def checked(n, edges):
    assert connected(n,edges) and all(a!=b for a,b in edges)
    assert len(set(tuple(sorted(e)) for e in edges)) == len(edges)
    a,N = count(n,edges)
    assert (a,N) == by_deletions(n,edges)
    assert a[0]==1 and min(a)>=0
    return a,N


def dominates(a,b,extra):
    # a*(1+y)**extra >= b coefficient by coefficient
    assert extra>=0
    return all(sum(x*comb(extra,i-j) for j,x in enumerate(a) if j<=i) >= y
               for i,y in enumerate(b))


def test(k):
    from design import base, wheel, path_replacement, select
    r = 2*k-2
    graph = base(k)
    plain,T = checked(r,graph)
    ref,R = checked(r+1,path_replacement(r+1,r,graph,graph[0]))
    assert T == r+4*k-4 and R == T+1
    if k==3:
        assert plain == (1,12,24,4) and ref == (1,12,20,2)
    else:
        assert plain == (1,18,90,72,9) and ref == (1,18,86,56,5)
        E = wheel()
        raw,N = checked(5,E)
        assert raw == (1,18,106,136,53,8) and N==18
        other,Q = checked(5,[e for e in combinations(range(5),2) if e not in ((0,1),(0,2))])
        assert Q==19 and dominates(raw,other,1)
        rim = next(e for e in E if 0 not in e)
        rival,C = checked(7,path_replacement(7,5,E,rim))
        assert C==20 and rival == (1,18,102,119,44,6)
        assert tuple((ref+(0,))[j]+((0,)+ref)[j]-rival[j]
                     for j in range(6))==(0,1,2,23,17,-1)
        assert dominates(plain,rival,1)
    numbers = Counter()
    exceptions = 0
    simple = set()
    for v,F,S in kernels(k):
        n,edges = expand(v,F,S)
        a,N = checked(n,edges)
        diff = N-(n+4*k-4)
        numbers[v] += 1
        if not dominates(ref,a,diff):
            assert k==4 and diff==1 and a==rival
            exceptions += 1
        if len(set(F))==len(F) and all(u!=w for u,w in F) and F not in simple:
            simple.add(F)
            b,Z = checked(v,F)
            # A nonempty forest attached to a bare simple kernel.
            assert dominates(ref,b,Z-(v+4*k-4)+1)
            if v==r:
                assert dominates(plain,b,Z-T)
    expected = (1,4,5,10) if k==3 else (1,7,20,36,37,33)
    assert [numbers[i] for i in range(1,r+1)] == list(expected)
    assert (len(simple),exceptions) == ((1,0) if k==3 else (3,4))
    from fractions import Fraction
    for n in range(4 if k==3 else 5,10):
        for p in (Fraction(1,20),Fraction(1,10)):
            _,edges,a,N = select(n,k,p)
            assert (a,N)==checked(n,edges) and len(edges)==n+k-1
    print('cycle rank',k, 'by kernel order',expected,
          'total',sum(numbers.values()),'exceptions',exceptions)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    import sys
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from small import small_check
    small_check(checked, dominates)
    for k in (3,4):
        test(k)
