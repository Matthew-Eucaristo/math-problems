"""Check the strict inequality symbolically and small spectra by exact matrix tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plan import assignment, enclosure


def below(m,n,D,x):
    # Test lambda_max(Q(D)) < x by positive definiteness of xI-Q(D).
    # Integer fraction-free elimination. A nonpositive leading pivot is conclusive.
    t = m+n
    a = [[x.numerator*int(i==j) for j in range(t)] for i in range(t)]
    for i,v in D:
        j = v+m
        for u in (i,j):
            for w in (i,j):
                a[u][w] -= x.denominator
    old = 1
    for i in range(t):
        pivot = a[i][i]
        if pivot <= 0:
            return False
        for j in range(i+1,t):
            for k in range(i+1,t):
                num = pivot*a[j][k]-a[j][i]*a[i][k]
                assert num%old==0
                a[j][k] = num//old
        old = pivot
    return True


def check(m,n,r):
    D = assignment(m,n,r)
    assert len(D)==r and all(0<=i<m and 0<=j<n for i,j in D)
    b,t = divmod(r,n)
    c = Counter(j for i,j in D)
    assert [c[j] for j in range(n)] == [b+1]*t+[b]*(n-t)
    rows = Counter(i for i,j in D)
    high = Counter(i for i,j in D if j<t)
    h = (b+1)*t
    for i in range(m):
        d,w = rows[i],high[i]
        assert d in (r//m,(r+m-1)//m)
        assert w in (h//m,(h+m-1)//m)
        # z+1 > Z(d,w) iff (A+2-d)z > A-h/m+w, after z^2 elimination.
        a = r+2*m-d*m
        v = 2*m*(r-h+m*w)-a*(r+m)
        assert a>0 and (v<0 or a*a*((r-m)**2+4*m*h)>v*v)
    return D


def small(m,n):
    total = 0
    for r in range(m+n,m*n+1):
        D = check(m,n,r)
        lo,hi = enclosure(m,n,r,D)
        assert 0 <= lo <= hi < lo+1 and hi <= m+n
        assert below(m,n,D,m+n-lo+Q(1,10**8))
        for F in combinations(product(range(m),range(n)),r):
            assert not below(m,n,F,m+n-hi)
            total += 1
    return total


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    cnt=0
    for n in range(2,23):
        for m in range(2,n+1):
            for r in range(m+n,m*n+1):
                check(m,n,r)
                cnt+=1
    print(cnt, 'placements and strict inequalities')
    shapes = [(2,n) for n in range(2,8)] + [(3,3),(3,4),(3,5),(4,4)]
    print(sum(small(*s) for s in shapes), 'exact spectral comparisons over',len(shapes),'shapes')
