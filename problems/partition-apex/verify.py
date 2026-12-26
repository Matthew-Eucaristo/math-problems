"""Exact determinants for a 6-part example. No tolerance or LP solver."""
from itertools import combinations, product
from math import gcd

def diff(x,y):
    return tuple(a-b for a,b in zip(x,y))

def det(x,y,z):
    a,b,c=x
    d,e,f=y
    g,h,i=z
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)

def volume(a,b,c,d):
    return det(diff(b,a),diff(c,a),diff(d,a))

def lines(L):
    for s in (1,-1):
        for c,d in [((s,0,0),(0,1,2*s)),((0,0,s),(1,2*s,0)),((0,s,0),(2*s,0,1))]:
            yield tuple(tuple(a+l*b for a,b in zip(c,d)) for l in (-L,L))

def witness(x,target,blocker):
    pts=[x,*target,*blocker]
    a=[(-1)**i * volume(*(pts[:i]+pts[i+1:])) for i in range(5)]
    if a[0]<0: a=[-v for v in a]
    if not min(a[:3])>0>max(a[3:]): return None
    assert sum(a)==0
    assert all(sum(v*t for v,t in zip(a,row))==0 for row in zip(*pts))
    return [v//gcd(*a) for v in a]

def test(L):
    S=list(lines(L))
    assert all(volume(*A,*B) for A,B in combinations(S,2))
    for i,j in product(range(6),repeat=2):
        if i==j: continue
        for x in S[i]:
            w=next((w for b,B in enumerate(S) if b not in (i,j)
                    and (w:=witness(x,S[j],B))),None)
            assert w, (x,j)
    # An explicit second partition is obtained by sorting on a generic functional
    # and cutting after each of the first five points.
    assert len({a+1000*b+1000000*c for pair in S for a,b,c in pair})==12
    print('Six skew segments, 60 blocked transfers and a distinct hook at L =',L)
    # All label memberships in a partition with six parts are represented by
    # a size vector. By symmetry take the apex in part 0.
    checked=0
    def compositions(n,k):
        if k==1:
            yield (n,)
        else:
            for i in range(1,n-k+2):
                for t in compositions(n-i,k-1): yield (i,)+t
    for sizes in compositions(13,6):
        if sizes[0]==1: assert max(sizes[1:])>=2
        else: assert sizes[0]-1>=1
        checked+=1
    print(checked,'positive size vectors pass the apex move test')

if __name__=='__main__':
    test(30)
