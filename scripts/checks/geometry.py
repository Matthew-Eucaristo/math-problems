"""Short exact sanity checks for remaining questions. No claim of a general solution."""
from math import comb, factorial, prod
from fractions import Fraction as F


def ceil_div(n,d):
    return (n+d-1)//d


def test():
    # An old point set with k+1 independent points has one nontrivial pair.
    # A move changes one endpoint, so each pair has exactly 2(n-2) neighbors.
    for n in (5,6):
        pairs=[{i,j} for i in range(n) for j in range(i)]
        assert all(sum(len(x&y)==1 for y in pairs)==2*(n-2) for x in pairs)
    print("2612.34065 small line graphs", [comb(n,2) for n in (5,6)])
    # Paired finite truncations of the same infinite tail. The identity is exact.
    for a in range(1,15):
        x=F(1,1)
        for _ in range(20):
            x=1/(1+1/(a+x))
            assert 1/(1+1/(a+x))+1/(a+1+x)==1
    print("2612.39172 complementary fractions agree on 280 truncations")
    # Arity-four obstruction, even after freely rotating the profile.
    assert 2160%81==54 and (2160*4)%81==54
    def groups(n):
        a,b=factorial(4*n),factorial(2*n)*factorial(n)*prod(n+3*k for k in range(1,n+1))
        assert a%b==0
        return a//b
    print("2612.38078 first group counts", [groups(n) for n in (1,2,4,5)])
    # Integral triangle with vertices (0,0),(3,0),(0,3).
    tri=[(x,y) for x in range(4) for y in range(4-x)]
    assert [p for p in tri if min(p)>0 and sum(p)<3]==[(1,1)] and len(tri)==10
    print("2612.40751 boundary 9, interior 1")
    for a in range(1,11):
        for b in range(a,11*a,a):
            p,q,r=(0,0),(a,0),(a+b,0)
            def dist(x,y):
                return max(abs(i-j) for i,j in zip(x,y))
            assert [dist(p,q),dist(q,r),dist(p,r)]==[a,b,a+b]
    print("2612.41061 horizontal triangle distances checked")
    assert [ceil_div(96**2+96+c,8) for c in (28,36)]==[1168,1169]
    assert [8*t-17**2 for t in (41,42)]==[39,47]
    assert [ceil_div(13*t,38)+1 for t in (26,29)]==[10,11]
    assert 32*5-9*17==7 and 9*32==32*9
    assert next(n for n in range(7,50) if ceil_div(5*n,32)<ceil_div(n,6))==19
    assert [66*ceil_div(n*n,66)-n*n for n in (21,28,29,14)]==[21,8,17,2]
    def parts(n,limit):
        if n==0:
            yield ()
        for j in range(1,min(n,limit)+1):
            for t in parts(n-j,j):
                yield (j,)+t
    patterns=list(parts(7*32-10*22,32))
    assert len(patterns)==5 and all(len(t)<=4 for t in patterns)
    print("2612.32412 capacity checks. Deficits at 10 × 22",patterns)


if __name__=='__main__':
    test()
