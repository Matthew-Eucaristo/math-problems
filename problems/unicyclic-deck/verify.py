"""Exact reconstruction for unicyclic graphs. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import factorial


@cache
def weight(g):
    """Twice the coefficient of x^(g-1) in tanh(x), via y'=1-y^2."""
    if g==2:
        return F(2)
    return -sum(weight(j)*weight(g-j) for j in range(2,g,2))/(2*(g-1))


def reconstruct(deck):
    # Each card lists coefficients in ascending powers of w2.
    n = len(deck)
    assert all(len(c)==(n-1)//2+1 for c in deck)
    result = [sum(items)/F(n-2*j) for j,items in enumerate(zip(*deck))]
    if n%2:
        return tuple(result)
    m = min(c[-1] for c in deck)
    if m<=1:
        assert m in (0,1)
        result.append(m)
    else:
        g = min((2*j for c in deck for j,x in enumerate(c) if x.denominator>1),default=n)
        result.append(2+weight(g))
    return tuple(result)


@cache
def cycle_term(g):
    """Independent computation via descents in an order around a cycle."""
    if g%2:
        return F(0)
    # Rotate to place the smallest label first. The final edge descends.
    counts = [1]
    for m in range(2,g):
        nxt = [0]*m
        for d,v in enumerate(counts):
            nxt[d] += (d+1)*v
            nxt[d+1] += (m-1-d)*v
        counts = nxt
    value = F(2*sum((-1)**i*x for i,x in enumerate(counts)),factorial(g-1))
    if g<=8:
        direct = 0
        for order in permutations(range(g)):
            direct -= 2*(-1)**sum(order[i]>order[(i+1)%g] for i in range(g))
        assert value==F(direct,factorial(g))
    assert value==weight(g)
    return value


def polynomials(n,edges,g):
    adj = [0]*n
    for v,w in edges:
        adj[v] |= 1<<w
        adj[w] |= 1<<v
    cycle = (1<<g)-1

    @cache
    def match(mask):
        if not mask:
            return (1,)
        i = mask.bit_length()-1
        rest = mask^(1<<i)
        count = list(match(rest))
        if mask.bit_count()%2==0:
            count.append(0)
        nb = adj[i]&rest
        while nb:
            x = nb&-nb
            for j,v in enumerate(match(rest^x),1):
                count[j] += v
            nb ^= x
        return tuple(count)

    def full(mask):
        coeff = list(match(mask))
        if g%2==0 and mask&cycle==cycle:
            for j,v in enumerate(match(mask^cycle),g//2):
                coeff[j] += v*cycle_term(g)
        return tuple(coeff)
    all_v = (1<<n)-1
    answer = full(all_v)
    deck = [full(all_v^(1<<v)) for v in range(n)]
    match.cache_clear()
    return answer,deck


def trees(N):
    # A tree at a cycle vertex is specified by the multiset of rooted
    # subtrees hanging off it. Children can be empty.
    types = []
    def forest(size,start):
        if size==0:
            yield ()
            return
        for i in range(start,len(types)):
            n,t = types[i]
            if n>size:
                break
            for more in forest(size-n,i):
                yield (t,)+more
    for n in range(1,N+1):
        extra = [(n,t) for t in forest(n-1,0)]
        types.extend(extra)
    return types


def graphs(n):
    shapes = trees(n-2)
    def sets(size,places):
        if places==0:
            if size==0:
                yield ()
            return
        for i,(k,t) in enumerate(shapes):
            if k>size-places+1:
                break
            for tail in sets(size-k,places-1):
                yield (i,)+tail
    def attach(t,i):
        nonlocal next_v
        for child in t:
            j = next_v
            next_v += 1
            edges.append((i,j))
            attach(child,j)
    for g in range(3,n+1):
        for row in sets(n,g):
            if any(row>r[j:]+r[:j] for r in (row,row[::-1]) for j in range(g)):
                continue
            next_v = g
            edges = [(i,(i+1)%g) for i in range(g)]
            for i,a in enumerate(row):
                attach(shapes[a][1],i)
            assert len(edges)==n==next_v
            yield edges,g


def check():
    counts = []
    for n in range(3,13):
        endings = Counter()
        for edges,g in graphs(n):
            poly,deck = polynomials(n,edges,g)
            assert reconstruct(deck)==poly
            endings[poly[-1] if n%2==0 else 'odd'] += 1
        counts.append(sum(endings.values()))
        print('n',n,counts[-1],dict(endings),flush=True)
    assert counts==[1,2,5,13,33,89,240,657,1806,5026]
    print(sum(counts),'unicyclic graphs passed')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
