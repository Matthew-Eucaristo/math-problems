"""Check the matching coefficient, the four-cycle obstruction and the
strictly supported example. Python 3.10+, standard library."""
from fractions import Fraction
from itertools import combinations, permutations, product


def matching(vertices,edges):
    if not vertices:
        return ()
    i = vertices[0]
    best = matching(vertices[1:],edges)
    for k,j in enumerate(vertices[1:],1):
        if (i,j) in edges:
            cand = ((i,j),)+matching(vertices[1:k]+vertices[k+1:],edges)
            if len(cand)>len(best):
                best = cand
    return best


def pf(V,entry):
    if not V:
        return 1
    return sum((-1)**(j+1)*entry(V[0],v)*pf(V[1:j]+V[j+1:],entry)
               for j,v in enumerate(V[1:],1))


def witness(edges,M):
    V = tuple(x for pair in M for x in pair)
    total = 0
    for signs in product((-1,1),repeat=len(M)):
        order = [v for pair,s in zip(M,signs) for v in pair[::s]]
        def entry(u,v):
            if (min(u,v),max(u,v)) not in edges:
                return 0
            return 1 if order.index(u)<order.index(v) else -1
        total += (-1)**signs.count(-1)*pf(V,entry)
    return total


def main():
    checked = 0
    for n in range(1,7):
        vertices = tuple(range(n))
        pairs = list(combinations(vertices,2))
        for mask in range(1<<len(pairs)):
            edges = {e for j,e in enumerate(pairs) if mask>>j&1}
            M = matching(vertices,edges)
            assert witness(edges,M)==2**len(M)
            checked += 1
    print(checked,'graphs passed the full matching coefficient test')

    V = (0,1,2,3)
    edges = ((0,1),(1,2),(2,3),(0,3))
    def value(signs):
        data = dict(zip(edges,signs))
        return pf(V,lambda i,j:data.get((i,j),0))**2
    weights = [value([1 if w[i]<w[j] else -1 for i,j in edges]) for w in permutations(V)]
    assert sum(weights)==32 and len(weights)==24
    assert {value(signs) for signs in product((-1,1),repeat=4)}=={0,4}
    # On the cycle, let X01=X23=sqrt(a), X12=X03=sqrt(b) with X03
    # negated, a=1+1/sqrt(3), b=1-1/sqrt(3). Use pairs u+v/sqrt(3).
    a,b = (1,1),(1,-1)
    assert (2*(a[0]+b[0]),2*(a[1]+b[1]))==(4,0)
    d = a[0]-b[0],a[1]-b[1]
    assert (d[0]**2+Fraction(d[1]**2,3),2*d[0]*d[1])==(Fraction(4,3),0)
    print('C4 average',Fraction(sum(weights),len(weights)),'and full support example passed')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    main()
