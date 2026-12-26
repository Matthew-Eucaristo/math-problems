"""Check the second difference exactly before evaluating a sample Fourier mode."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import sin, pi, isclose
from cmath import exp

def factors(m):
    p=2
    while p*p<=m:
        while m%p==0:
            yield p
            m//=p
        p+=1
    if m>1: yield m

def bound(m):
    a=Counter(factors(m))
    p=max(a)
    D=m-m//p
    R=F(1,p**D-1)
    dim=F()
    for q,r in a.items():
        dim+=F(1,m-m//q-2)
        for i in range(1,r+1):
            if (q,i)==(p,r): continue
            delta=m-m//q**(r-i+1)-(D if q==p else 0)
            R*=F(q**delta,q**delta-1)
    if m>=7: assert dim<1
    return (m-1)*R

def check(m,n,orders,power):
    # Divisibility by the cyclotomic product for the selected levels.
    phi={2:[1,1],3:[1,1,1],4:[1,0,1],8:[1]+[0]*3+[1],9:[1,0,0,1,0,0,1],
         12:[1,0,-1,0,1],16:[1]+[0]*7+[1],18:[1,0,0,-1,0,0,1],25:[1,0,0,0,0]*4+[1]}
    def ok(C):
        f=[int(i in C) for i in range(n)]
        for j in orders:
            g=phi[j]
            tmp=[0]*(len(f)-len(g)+1)
            for t in reversed(range(len(tmp))):
                x=tmp[t]=f.pop()
                for i,c in enumerate(g[:-1]): f[t+i]-=x*c
            if any(f): return False
            f=tmp
        return True
    sets=[C for C in combinations(range(n),m) if ok(C)]
    assert len(sets)==(n//m)**(m//max(factors(m)))
    def e2(C,r):
        h=[n*int(a<r)-r for a in C]
        return (sum(h)**2-sum(x*x for x in h))//2
    profile=[sum(e2(C,r) for C in sets) for r in range(n)]
    pairs=Counter((x-y)%n for C in sets for x in C for y in C if x!=y)
    for r in range(n):
        assert profile[(r+1)%n]-2*profile[r]+profile[r-1]==n*pairs[r]-len(sets)*m*(m-1)
    z=exp(-2j*pi/power)
    got=sum(v*z**r for r,v in enumerate(profile))/n
    expect=m*len(sets)/(4*sin(pi/power)**2)
    assert isclose(got.real,expect,rel_tol=1e-10) and abs(got.imag)<1e-8
    print('m =',m,'n =',n,'canonical sets =',len(sets),'tested order',power)

if __name__=='__main__':
    for test in [(5,25,[25],25),(6,18,[2,9,18],9),(8,16,[2,4,16],16)]:
        check(*test)
    worst=max((bound(m),m) for m in range(5,1001))
    assert worst[0]<1
    print('Worst unwanted / leading bound through m = 1000:',str(worst[0]),'at',worst[1])
