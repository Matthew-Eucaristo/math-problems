"""Recover the two polynomials from actual lattice counts for invariant boxes."""
from itertools import product
from math import comb,prod


def multiply(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j]+=a*b
    return h


def factor(f,m,step=1,sign=1):
    g=[0]*(1+m*step)
    for j in range(m+1):
        g[step*j]=comb(m,j)*sign**j
    return multiply(f,g)


def check(lengths,flip,pairs):
    n=len(lengths)
    q=flip+pairs
    p=n+1-q
    assert q>0
    stop=2*(n+1)+4
    fixed=[]
    ordinary=[]
    for k in range(stop):
        dims=[k*a+1 for a in lengths]
        ordinary.append(prod(dims))
        fixed.append(int(all(m%2 for m in dims[:flip]))*
                     prod(dims[flip:flip+2*pairs:2])*prod(dims[flip+2*pairs:]))
    h=factor(ordinary,n+1,sign=-1)[:stop]
    H=factor(fixed,p,step=2,sign=-1)[:stop]
    assert not any(h[n+1:]) and not any(H[2*p:])
    f=factor(h,max(0,p-q))[:stop]
    g=factor(H,max(0,q-p))[:stop]
    assert all(a>=b>=0 and (a-b)%2==0 for a,b in zip(f,g))
    return f,g


if __name__=='__main__':
    cases=[0,0,0]
    for n in range(1,9):
        for q0 in range(n+1):
            for pairs in range((n-q0)//2+1):
                q=q0+pairs
                if not q:
                    continue
                for lens in product((1,2),repeat=n-pairs):
                    lengths=list(lens[:q0])
                    for a in lens[q0:q0+pairs]:
                        lengths.extend((a,a))
                    lengths.extend(lens[q0+pairs:])
                    check(lengths,q0,pairs)
                    cases[0 if 2*q<n+1 else 1 if 2*q==n+1 else 2]+=1
    f,g=check([1,1],1,0)
    assert f[:3]==[1,2,1] and g[:3]==[1,0,1]
    print(sum(cases),"boxes. Counts by p>q, p=q, p<q:",cases)
