"""Enumerate all small labellings and test the lower-bound inequalities."""
from itertools import permutations, combinations
from math import factorial


def brute(d,star):
    edges=[(i,d) for i in range(d)] if star else [(i,d+i) for i in range(d)]
    edges+=[(i,d+i+1) for i in range(d)]
    edges+=list(combinations(range(d),2)) if star else [(i,i+1) for i in range(d-1)]
    least=2*d+2
    for p in permutations(edges):
        s=[0]*(2*d+1)
        for i,(a,b) in enumerate(p,1):
            s[a]+=i
            s[b]+=i
        if all(s[a]!=s[b] for a,b in p):
            least=min(least,len(set(s)))
    assert least==(2*d if star else 4)
    return factorial(len(edges))


if __name__=='__main__':
    print(sum(brute(d,kind) for kind in (False,True) for d in (2,3)),'labellings, counting both descriptions at size two.')
    for m in range(2,100001):
        E=3*m-1
        assert 5*m*m-2*m>((m+1)//2)*(2*E-1)+(m//2)*E
        for k in {m//2,(m+1)//2}:
            t=m-1+2*k
            assert t*(t+1)>2*k*E
    print('Both lower-bound steps checked through 100000 edges.')
