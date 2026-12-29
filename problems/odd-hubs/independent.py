"""Recover hub-cycle labels from the spoke labels. Check weaker small-size filters too."""
from itertools import product


def pairs(n):
    # One of n incident bundles of connectors is lost for each hub of a
    # given weight, plus at least one more on the boundary of its runs.
    return [(i,j,n-i-j) for i,j in product(range(1,n//2+1),repeat=2)
            if 1<=n-i-j<=n//2]


def weak(n):
    # Compute total hub and connector weights independently of the first program.
    S=sum(range(1,3*n+1))
    for A in range(10,4*n+2):
        for B in range(A+1,6*n):
            if A<2*B-6*n+4:
                continue
            for a,b,c in pairs(n):
                if a*A+b*B<sum(range(1,n+2*(a+b)+1)):
                    continue
                for C in range(max(B+1,10*n+4-B),12*n-5):
                    H=a*A+b*B+c*C
                    if H<n*(5*n+2):
                        continue
                    for u in range(1,n-a):
                        for v in range(a+1,n-b):
                            w=n-u-v
                            if not 0<=w<n-c or (w>0 and C>6*n-1):
                                continue
                            if H+u*A+v*B+w*C==2*S:
                                yield a,b,c,u,v,w,A,B,C


def recover():
    path=[1,4,5,6,7,2,9,8,3]
    spokes=[(13,19),(26,14),(15,25),(27,5),(10,22),(21,11),(8,24),(23,9),(12,20)]
    hub=[40,65,32,65,40,65,40,65,40]
    wanted=[hub[i-1]-spokes[i-1][0]-spokes[i-2][1] for i in path]
    labels=[]
    for i in range(9):
        x=sum((-1)**j*wanted[(i-j)%9] for j in range(9))
        assert x%2==0
        labels.append(x//2)
    assert labels==[6,7,18,4,17,3,16,2,1]
    assert sorted(labels+[x for z in spokes for x in z])==list(range(1,28))
    assert all(hub[i-1]!=hub[path[j-1]-1] for j,i in enumerate(path))
    for i,z in enumerate(spokes):
        assert sum(z) in hub and sum(z) not in (hub[i],hub[(i+1)%9])


if __name__=='__main__':
    recover()
    assert list(weak(3))==list(weak(5))==[]
    assert list(weak(7))==[(1,3,3,4,3,0,27,31,47)]
    for m in range(2,1000):
        assert (m+1)**2*(2*m-1)>2*m*(2*m+1)
    print('All nine cycle labels recovered. Small-order arithmetic independently checked.')
