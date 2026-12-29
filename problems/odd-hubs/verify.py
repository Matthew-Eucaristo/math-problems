"""Check labelled graphs, then exhaust the small arithmetic obstructions."""
from collections import Counter
from itertools import permutations


def tri(x):
    return x*(x+1)//2


def small(n):
    """Variable order: hub counts a,b,c; connector counts u,v,w; three weights."""
    S=tri(3*n)
    for a in range(1,n//2+1):
        for b in range(1,n//2+1):
            c=n-a-b
            if not 1<=c<=n//2:
                continue
            for u in range(1,n-a):
                for v in range(a+1,n-b):
                    w=n-u-v
                    if not 0<=w<n-c:
                        continue
                    for A in range(10,4*n+2):
                        for B in range(A+1,(A+6*n-4)//2+1):
                            C,rem=divmod(2*S-(a+u)*A-(b+v)*B,c+w)
                            if rem or not B<C<=12*n-6 or (w and C>6*n-1):
                                continue
                            if B+C<10*n+4 or a*A+b*B<tri(n+2*(a+b)):
                                continue
                            if A*u+B*v+C*w>S-tri(n):
                                continue
                            yield a,b,c,u,v,w,A,B,C


def ordinary(n,m,p):
    for i,u in enumerate(p):
        yield u,p[(i+1)%n],n-i//2 if i%2 else i//2+1
    T=(2*m+2)*n+1
    for i in range(n):
        for j in range(m):
            x=(j+1)*n+(i+1 if (m-j)%2==0 else n-i)
            v=n+i*m+j
            yield i,v,x
            yield (i+1)%n,v,T-x


def check(n,m,p,edges,number):
    assert p[0]==0 and sorted(p)==list(range(n))
    assert all(i%2==u%2 for i,u in enumerate(p))
    assert sorted(x for u,v,x in edges)==list(range(1,1+(2*m+1)*n))
    wanted={frozenset((u,p[i-1])) for i,u in enumerate(p)}
    for i in range(n):
        for j in range(m):
            for u in (i,(i+1)%n):
                wanted.add(frozenset((u,n+i*m+j)))
    sums=Counter()
    for u,v,x in edges:
        wanted.remove(frozenset((u,v)))
        sums[u]+=x
        sums[v]+=x
    assert not wanted and len(set(sums.values()))==number
    assert all(sums[u]!=sums[v] for u,v,x in edges)
    return [sums[i] for i in range(n*(m+1))]


if __name__=='__main__':
    p=[0,3,4,5,6,1,8,7,2]
    a=[13,26,15,27,10,21,8,23,12]
    b=[19,14,25,5,22,11,24,9,20]
    d=[6,7,18,4,17,3,16,2,1]
    edges=[(u,p[(i+1)%9],d[i]) for i,u in enumerate(p)]
    edges+=[(i,9+i,a[i]) for i in range(9)]
    edges+=[((i+1)%9,9+i,b[i]) for i in range(9)]
    assert check(9,1,p,edges,3)==[40,65,32,65,40,65,40,65,40]+[32,40,40]+[32]*6
    print('All 27 labels and adjacent sums checked.')
    assert list(small(3))==list(small(5))==[]
    assert list(small(7))==[(1,3,3,4,3,0,27,31,47)]
    print('One numerical candidate at seven, excluded in the proof.')
    count=0
    for n in range(3,10,2):
        for a in permutations(range(2,n,2)):
            for b in permutations(range(1,n,2)):
                p=[0]*n
                p[2::2]=a
                p[1::2]=b
                for m in (1,2,3,4,7,10):
                    check(n,m,p,list(ordinary(n,m,p)),4)
                    count+=1
    print(count,'cycle traversals and sizes with a four-weight labelling.')
