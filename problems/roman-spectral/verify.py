"""Exact checks for the spectral bounds. Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def make(vertices, adjacent):
    return [sum(1<<j for j,y in enumerate(vertices) if x==y or adjacent(x,y))
            for x in vertices]


def rook(shrikhande=False):
    pts = list(product(range(4),repeat=2))
    def linked(p,q):
        a,b = [(x-y)%4 for x,y in zip(p,q)]
        return ((a,b) in {(0,1),(0,3),(1,0),(3,0),(1,1),(3,3)}
                if shrikhande else a*b==0)
    return make(pts,linked)


def petersen():
    return make(list(combinations(range(5),2)),lambda x,y:not set(x)&set(y))


def pair_data(g):
    n,D = len(g), g[0].bit_count()
    assert all(v.bit_count()==D and v>>i & 1 for i,v in enumerate(g))
    counts = [[],[]]
    for i,j in combinations(range(n),2):
        adjacent = g[i] >> j & 1
        assert adjacent == (g[j] >> i & 1)
        counts[adjacent].append((g[i]&g[j]).bit_count())
    return counts


def check(g, secants=None):
    # Each secant is given by integer root sum and product.
    n,D = len(g),g[0].bit_count()
    d = D-1
    far,near = pair_data(g)
    delta = min(F(sum(row),len(row)) for row in (far,near))
    srg = len(set(far))==len(set(near))==1
    if srg:
        mu,lam = far[0],near[0]-2
        assert mu>0 and mu*(n-D)==d*(d-1-lam)
        secants = [(lam-mu,mu-d)]
    else:
        assert secants
    M = [0]*(n+1)
    witnesses = [False]*(n+1)
    all_mask = (1<<n)-1
    for mask in range(1,1<<n):
        size = mask.bit_count()
        center_mask, union = mask,0
        common = all_mask
        while center_mask:
            bit = center_mask & -center_mask
            v = g[bit.bit_length()-1]
            union |= v
            common &= v
            center_mask -= bit
        M[size] = max(M[size],union.bit_count())
        if srg and size>=2:
            # Test the common core description separately from union size.
            if size>D:
                witnesses[size] = size==n and mu==lam+2
            elif common.bit_count()==delta:
                centers = [g[i] for i in range(n) if mask>>i&1]
                if all(a&b==common for a,b in combinations(centers,2)):
                    witnesses[size] = True
    for s in range(2,n+1):
        eta = s*D-M[s]
        low = F(0)
        for total,prod in secants:
            a,b = -prod-d,2+total
            v = F((d*D-a-b*d)*s*s,n)+a*s+min(0,b)*s*(s-1)
            low = max(low,v/min(s,D))
        uncovered = n-2*D+delta
        rem = 0 if n-D<2 else F(comb(n-D-2,s-2),comb(n-2,s-2))
        upper = s*D-n+uncovered*rem
        assert low <= eta <= upper, (n,s,eta,low,upper)
        if srg:
            assert low == F(delta*s*(s-1),min(s,D))
            assert (eta==low) == witnesses[s]
            assert (eta==upper) == (s==2 or s>n-D or uncovered==0)
    gamma = min(2*s+n-M[s] for s in range(n+1))
    r = min(2*s+n-M[s] for s in range(1,(gamma-1)//2+1))-gamma+1
    return M,gamma,r


def direct_petersen():
    # Enumerate labelings of weight at most six independently of M_s.
    vertices = list(combinations(range(5),2))
    pairs = list(combinations(range(10),2))
    edges = {p for p in pairs if len(set(vertices[p[0]]+vertices[p[1]]))==4}
    missing = set(pairs)-edges
    labelings = [[] for _ in range(7)]
    for labels in product(range(3),repeat=10):
        if sum(labels)<=6:
            labelings[sum(labels)].append(labels)

    def accepts(cost, extra):
        neighbors = [set() for _ in vertices]
        for i,j in edges|set(extra):
            neighbors[i].add(j)
            neighbors[j].add(i)
        return any(all(v or any(t[j]==2 for j in neighbors[i]) for i,v in enumerate(t))
                   for m in range(cost+1) for t in labelings[m])
    assert accepts(6,[]) and not accepts(5,[])
    assert len(missing)==30 and all(not accepts(5,[e]) for e in missing)
    assert any(accepts(5,list(p)) for p in combinations(missing,2))


def main():
    gs = [petersen(),rook(),rook(True)]
    for l in [5,13]:
        squares = {x*x%l for x in range(1,l)}
        gs.append(make(range(l),lambda a,b:(a-b)%l in squares))
    for m in range(4,7):
        gs.append(make(list(combinations(range(m),2)),lambda a,b:bool(set(a)&set(b))))
    for size in range(2,6):
        for parts in range(2,1+16//size):
            gs.append(make(range(size*parts),lambda a,b:a//size!=b//size))
    results = [check(g) for g in gs]
    assert results[0][:] == ([0,4,7]+[10]*8,6,2)
    assert [(m[3],g,r) for m,g,r in results[1:3]] == [(15,7,1),(16,6,3)]
    assert pair_data(gs[1]) == pair_data(gs[2])
    for g,centers,want in [(gs[1],(0,5,10),15),(gs[2],(0,6,9),16)]:
        a,b,c = centers
        assert (g[a]|g[b]|g[c]).bit_count()==want
    tests = sum(len(g)-1 for g in gs)
    print(len(gs),'strongly regular graphs,',tests,'nontrivial sizes with both equality tests')
    # The m-cube has restricted eigenvalues m-2, m-4, ..., -m.
    for m in (3,4):
        cube = make(range(2**m),lambda x,y:(x^y).bit_count()==1)
        roots = list(range(m-2,-m-1,-2))
        check(cube,[(x+y,x*y) for x,y in zip(roots,roots[1:])])
    direct_petersen()
    print('Both cubes, two cospectral triples and direct Petersen labeling checks passed.')


if __name__=='__main__':
    main()
