"""Finite-key determinant identities. Python 3.10+, standard library."""
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import factorial


def graph(n,mask):
    return [(u,v) for i,(u,v) in enumerate(combinations(range(n),2)) if mask>>i&1]


def skew(n,edges,keys):
    B = [[0]*n for _ in range(n)]
    for u,v in edges:
        B[u][v] = (keys[u]<keys[v])-(keys[u]>keys[v])
        B[v][u] = -B[u][v]
    return B


def principal(B):
    # For an even set S, det B[S] is the square of its Pfaffian.
    @cache
    def pf(S):
        if not S:
            return 1
        i = S[0]
        return sum((-1)**(j+1)*B[i][v]*pf(S[1:j]+S[j+1:])
                   for j,v in enumerate(S[1:],1) if B[i][v])
    n = len(B)
    for k in range(0,n+1,2):
        for S in combinations(range(n),k):
            yield S,pf(S)**2
    pf.cache_clear()


def labelled(B):
    # Coefficients in w2, indexed by covered vertices (as a bit mask).
    f = [0]*(1<<len(B))
    for S,p in principal(B):
        f[sum(1<<j for j in S)] = p
    return f


def average(n,edges,m=None):
    f = [0]*(1<<n)
    words = permutations(range(n)) if m is None else product(range(m),repeat=n)
    count = factorial(n) if m is None else m**n
    for w in words:
        a = labelled(skew(n,edges,w))
        for i,v in enumerate(a):
            f[i] += v
    return [Fraction(v,count) for v in f]


def differentiate(n,edges,m):
    # First collect *all* the monomials of the large block determinant,
    # grouped only by the exponents of the diagonal variables.
    E = [(m*u+a,m*v+b) for u,v in edges for a in range(m) for b in range(m)]
    B = skew(n*m,E,list(range(m))*n)
    det = {}
    for S,p in principal(B):
        powers = [m]*n
        for j in S:
            powers[j//m] -= 1
        t = tuple(powers)
        det[t] = det.get(t,0)+p
    # Differentiate m-1 times in each variable and divide by (m!)^n.
    for j in range(n):
        for _ in range(m-1):
            det = {t[:j]+(t[j]-1,)+t[j+1:]:v*t[j] for t,v in det.items() if t[j]}
    f = [Fraction(0)]*(1<<n)
    for t,p in det.items():
        assert all(x in (0,1) for x in t)
        f[sum(1<<i for i,x in enumerate(t) if x==0)] += Fraction(p,factorial(m)**n)
    return f


def coefficients(f,n):
    result = [Fraction(0)]*(n//2+1)
    for mask,v in enumerate(f):
        if mask.bit_count()%2:
            assert v==0
        result[mask.bit_count()//2] += v
    return result


def check():
    block_checks = perm_checks = 0
    for n in range(1,6):
        for mask in range(1<<(n*(n-1)//2)):
            E = graph(n,mask)
            if n<=4:
                for m in (2,3):
                    assert average(n,E,m)==differentiate(n,E,m)
                    block_checks += 1
            vals = coefficients(average(n,E),n)
            assert vals[0]==1 and all(x>=0 for x in vals)
            if n>=2:
                assert vals[1]==len(E)
            if n>=4:
                # Dropping a possible factor of x leaves a quadratic in x^2.
                assert vals[1]**2>=4*vals[2]
            perm_checks += 1
    print(block_checks,'block identities and',perm_checks,'order averages passed')
    cycle = [(0,1),(1,2),(2,3),(3,0)]
    for m in [1,2,3,4,5,10,None]:
        vals = coefficients(average(4,cycle,m),4)
        print('keys',m or 'distinct',*[str(x) for x in vals])
        if m:
            assert vals[1]==Fraction(4*(m-1),m)
        else:
            assert vals==[1,4,Fraction(4,3)]


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
