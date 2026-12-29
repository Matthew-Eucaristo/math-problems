"""Build the actual labelled edges and add the labels at both ends."""
from collections import Counter
from itertools import permutations
from random import Random


def labels(n,m,p):
    h=n//2
    assert n==2*h and h>=2 and m>=2 and m%2==0
    assert len(set(p))==len(p)==n and p[0]==0
    assert all(i%2==v%2 and 0<=v<n for i,v in enumerate(p))
    for i,u in enumerate(p):
        yield u,p[(i+1)%n],n-i//2 if i%2 else i//2+1
    blocks=[range(h),range(h,n-1),range(n-1,n)]
    perm=[x for block in blocks for x in reversed(block)]
    by_delta={}
    for j,r in enumerate(perm):
        by_delta.setdefault(j-r,[]).append((j+1,2*n-r))
    T=(2*m+2)*n+1
    for i in range(n):
        delta=-(i//2) if i%2 else h-1-i//2
        pair=by_delta[delta].pop()
        for j in range(m):
            v=n+i*m+j
            x=n+pair[j] if j<2 else (j+1)*n+(i+1 if j%2==0 else n-i)
            yield i,v,x
            yield (i+1)%n,v,T-x
    assert not any(by_delta.values())


def test(n,m,p):
    edges=list(labels(n,m,p))
    assert sorted(x for u,v,x in edges)==list(range(1,(2*m+1)*n+1))
    sums=Counter()
    for u,v,x in edges:
        sums[u]+=x
        sums[v]+=x
    assert all(sums[u]!=sums[v] for u,v,_ in edges)
    T=(2*m+2)*n+1
    assert all(sums[i]==T for i in range(n,n*(m+1)))
    assert all(sums[i]==m*T+n+1+(1 if i%2==0 else -1)*(n//2-1) for i in range(n))
    assert len(set(sums.values()))==3
    return [sums[i] for i in range(n)]


if __name__=='__main__':
    count=0
    for n in (4,6,8,10):
        for a in permutations(range(2,n,2)):
            for b in permutations(range(1,n,2)):
                p=[0]*n
                p[2::2]=a
                p[1::2]=b
                for m in [2,4,6]:
                    test(n,m,p)
                    count+=1
    print(count,'ordered cycles and sizes')
    rng=Random(71165)
    for n in range(12,101,2):
        a,b=list(range(2,n,2)),list(range(1,n,2))
        rng.shuffle(a)
        rng.shuffle(b)
        p=[0]*n
        p[2::2]=a
        p[1::2]=b
        for m in (2,8,16):
            test(n,m,p)
            count+=1
    print(count,'cases in total')
    print('Example',list(labels(4,2,[0,1,2,3])),test(4,2,[0,1,2,3]))
