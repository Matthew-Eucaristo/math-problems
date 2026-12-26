"""Enumerate compatible partitions of the forced fibers, with exact gap sums."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, factorial
from functools import cache

def partitions(n):
    if n==1:
        yield (0,)
    else:
        for x in partitions(n-1):
            for i in range(max(x)+2):
                yield x+(i,)

@cache
def positive_weight(p,m,k):
    # Coefficients of the falling factorial (X)_k.
    c=[1]
    for i in range(k):
        c=[a-i*b for a,b in zip([0]+c,c+[0])]
    return sum(F(v,p**(m-j)-1) for j,v in enumerate(c))

def check(primes):
    m=prod(primes)
    D=[m-m//p**primes[i:].count(p) for i,p in enumerate(primes)]
    t=[F(1,p**d-1) for p,d in zip(primes,D)]
    labels=list(product(*(range(p) for p in primes)))
    pairs=list(combinations(range(m),2))
    full=(1<<len(pairs))-1
    beginning=[primes.index(p) for p in primes]
    conflict=[]
    choices=[]
    for i,p in enumerate(primes):
        # A pair must agree on gap words through the first differing selected digit.
        begin=beginning[i]
        conflict.append(sum(1<<k for k,(a,b) in enumerate(pairs)
          if labels[a][begin:i]==labels[b][begin:i] and labels[a][i]!=labels[b][i]))
        values=[tuple(v for j,v in enumerate(x) if j<i or primes[j]!=p) for x in labels]
        index={v:j for j,v in enumerate(sorted(set(values)))}
        assert len(index)==m-D[i]
        options=[]
        for partition in partitions(len(index)):
            val=[partition[index[v]] for v in values]
            mask=sum(1<<k for k,(a,b) in enumerate(pairs) if val[a]==val[b])
            options.append((mask,positive_weight(p,m,max(partition)+1)))
        choices.append(options)
    W={}
    for case in product(*choices):
        union=0
        for i,(mask,_) in enumerate(case):
            if i==beginning[i]: prefix=full
            prefix &= mask
            union |= prefix & conflict[i]
        if union!=full: continue
        partial={0:F(1)}
        for i,(mask,w) in enumerate(case):
            nxt={}
            for support,mass in partial.items():
                if mask==full: nxt[support]=mass
                nxt[support|(1<<i)]=mass*w
            partial=nxt
        for A,mass in partial.items(): W[A]=W.get(A,0)+mass
    L=sum(t)
    levels=[sum(x for A,x in W.items() if A.bit_count()==j) for j in range(len(t)+1)]
    assert levels[0]==1 and levels[1]==L<=1
    for A,w in W.items():
        for i,a in enumerate(t):
            if A&(1<<i):
                z=W[A^(1<<i)]
                assert z*F(1,primes[i]**(m-1)-1)<=w<=z*a
    for r in range(len(t)):
        assert (r+2-L)*sum(levels[r+2:])<=L*levels[r+1]
    density=sum(levels)*F(factorial(m),m**m)
    if m==6: assert density==F(937,52514)
    if len(set(primes))==1: assert sum(levels)==prod(1+x for x in t)
    print(m,'levels',*[str(x) for x in levels], 'density',density)

if __name__=='__main__':
    for ps in [(2,),(2,2),(2,3),(2,2,2),(3,3),(2,5),(2,2,3)]: check(ps)
