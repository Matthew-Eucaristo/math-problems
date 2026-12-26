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

from fractions import Fraction as F

def dot(c, M):
    return tuple(sum(a*b for a,b in zip(c,row)) for row in zip(*M))

def basis(i,m):
    h=m//2
    A=[tuple(int(u==a)+i*int(u==h+a) for u in range(m)) for a in range(h)]
    if m%2 and i: A.append((0,)*(m-1)+(1,))
    return A

def simplex(i,m):
    B=basis(i,m)
    return B+[dot([-1]*len(B),B) if B else (0,)*m]

def weights(u,total):
    last=F(total-sum(u),len(u)+1)
    return [last+x for x in u]+[last]

def test(d,L=10000):
    m=d-3
    h=m//2
    S=list(lines(L))
    assert all(volume(*A,*B) for A,B in combinations(S,2))
    blocks=[[a+(0,)*m]+[b+y for y in simplex(i,m)] for i,(a,b) in enumerate(S)]
    count=sum(map(len,blocks))
    assert count==2+h+5*(2+(m+1)//2)
    checked=0
    for i,j in product(range(6),repeat=2):
        if i==j: continue
        for x in blocks[i]:
            k,(alpha,a,b,c,e)=next((k,w) for k,B in enumerate(S) if k not in (i,j)
                                    and (w:=witness(x[:3],S[j],B)))
            # j*A + k*B = tail2, A+B = tail1. B is the signed blocker correction.
            tail=[-alpha*v for v in x[3:]]
            u=[F(k*p-q,k-j) for p,q in zip(tail[:h],tail[h:2*h])]
            v=[p-y for p,y in zip(tail[:h],u)]
            if m%2:
                if j: u.append(tail[-1])
                if k: v.append(0 if j else tail[-1])
            left=[alpha,a]+weights(u,b)
            right=[-c]+weights([-y for y in v],-e)
            assert min(left+right)>0 and sum(left)==sum(right)
            assert len(left)==1+len(blocks[j]) and len(right)==len(blocks[k])
            assert dot(left,[x]+blocks[j])==dot(right,blocks[k])
            # Distinct slopes span the two h-blocks; one contributes the odd axis.
            assert j!=k and (m%2==0 or j or k)
            checked+=1
    print(f'd={d}, n={count}, {checked} positive, full-span witnesses')
    assert checked==5*count and count<6*2**(d-2)
    if d>=5: assert count<3*2**(d-2)-1

if __name__=='__main__':
    for d in range(4,13): test(d)
