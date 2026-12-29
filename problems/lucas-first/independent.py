"""Exact comparisons in Q(x) by multiplication and interval bisection."""
from itertools import product


def sign(a,b,c):
    # Return the sign of a+b*x. The sign test uses no root approximation.
    u = 2*a+c*b
    if b<0:
        return -sign(-a,-b,c)
    if not b or u>=0:
        return int(u>0 or b>0)-int(u<0)
    return 1 if b*b*(4+c*c)>u*u else -1


def rows(c,n):
    found = []
    a,b = 1,0
    for i in range(1,n+1):
        a,b = b,a+c*b
        if sign(a-n,b,c)>0 and sign(a-n-1,b,c)>0:
            break
        lo,hi = 0,n
        while hi-lo>1:
            j = (lo+hi)//2
            if sign(j*a-n,j*b,c)>0:
                hi = j
            else:
                lo = j
        if sign(hi*a-n-1,hi*b,c)<0:
            found.append(i)
    return found


def check():
    cases = 0
    for c in [1,2,3,4,5,9,19,32]:
        L = [2,c]
        for _ in range(66):
            L.append(c*L[-1]+L[-2])
        for v in range(2,18):
            m = 4*v-5
            # x**m = L[m]+x**(-m) at odd m.
            assert rows(c,L[m])==list(range(1,2*v-2,2))+[m]
            for step in (1,2,3):
                assert len(rows(c,L[m]-step))<v
            cases += 1
        for n in range(1,5001):
            f = rows(c,n)
            assert all(b>a+1 for a,b in zip(f,f[1:]))
            if len(f)>1:
                assert n>=L[4*len(f)-5]
            # All odd indices up to i exclude the even rows up to 2i.
            i = 1
            while i in f:
                assert set(f).isdisjoint(range(2,2*i+1,2))
                i += 2
        for a,b in product(range(-40,41),repeat=2):
            if b and sign(a+1,b,c)>0 and sign(a-1,b,c)<0:
                assert sign(a+b*c,-b-1,c)>=0 or sign(a+b*c,-b+1,c)<=0
    print(cases, "records and immediate left neighbors plus 40,000 complete row sets.")


if __name__ == '__main__':
    check()
