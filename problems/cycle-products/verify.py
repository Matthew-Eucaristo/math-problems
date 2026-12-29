"""Check individual edges of direct products against the complete product definition."""
from collections import Counter
from math import gcd


def picks(g,d):
    """Partition one endpoint of each complementary pair into g equal-sum blocks."""
    T=2*g*d+1
    blocks=[[] for i in range(g)]

    def put(i,j,positive):
        # pair with difference 2j-1
        x=g*d+j
        blocks[i].append(x if positive else T-x)

    k=0
    if d%2:
        assert d>=3
        bylength=[]
        z=g-(g%2)
        for left,width in [(1,z),(1+z,2*g-z)]:
            for j in range(width//2):
                bylength.append((left+j,left+width-1-j))
        bylength.sort(key=lambda p:p[1]-p[0])
        for i,(x,y) in enumerate(bylength):
            s=i+1-(y-x)
            assert s in (0,1)
            put(i,i+1,s==1)
            put(i,g+x,s==1)
            put(i,g+y,s==0)
        k=3*g
    for j in range(k,g*d,2):
        i=((j-k)//2)%g
        put(i,j+1,False)
        put(i,j+2,True)
    assert all(len(b)==d for b in blocks) and len({sum(b) for b in blocks})==1
    return blocks


def test(adj,H,n):
    """A = rows of adj, B = values in the rows, H has oriented edges."""
    d=len(adj[0])
    assert all(len(set(row))==len(row)==d for row in adj)
    degrees=Counter(x for row in adj for x in row)
    f=next(iter(degrees.values()))
    assert all(x==f for x in degrees.values())
    A=len(adj)
    g=A*len(H)
    T=2*g*d+1
    out=[sorted(w for u,w in H if u==i) for i in range(n)]
    inc=[sorted(u for u,w in H if w==i) for i in range(n)]
    assert all(len(inc[i])==len(out[i])==len(H)//n for i in range(n))
    if d!=f:
        groups=picks(g,d)
    else:
        assert H==[(i,(i+1)%n) for i in range(n)]
        order=[i for start in range(gcd(n,2))
               for i in [(start+2*j)%n for j in range(n//gcd(n,2))]]
        groups=[[1+order.index(i)+(a*d+j)*n for j in range(d)] for a in range(A) for i in range(n)]
    edges={}
    for a,row in enumerate(adj):
        for v in range(n):
            for u,w in zip(inc[v],out[v]):
                lab=groups[a*len(H)+H.index((u,v))]
                for b,x in zip(row,lab):
                    edges[(a,u),(A+b,v)]=x
                    edges[(a,w),(A+b,v)]=T-x
    assert sorted(edges.values())==list(range(1,T))
    expected={((a,u),(A+b,v)) for a,row in enumerate(adj) for b in row
              for i,j in H for u,v in [(i,j),(j,i)]}
    assert set(edges)==expected
    sums=Counter()
    for (x,y),z in edges.items():
        sums[x]+=z
        sums[y]+=z
    assert all(sums[x]!=sums[y] for x,y in expected)
    assert len(set(sums.values()))==(2 if d!=f else 3)
    return tuple(sorted(set(sums.values())))


if __name__=='__main__':
    count=0
    for n in range(3,22):
        cycle=[(i,(i+1)%n) for i in range(n)]
        for a in range(1,8):
            for b in range(a,9):
                test([list(range(b)) for _ in range(a)],cycle,n)
                count+=1
        for m in range(3,10):
            test([[i,(i+1)%m] for i in range(m)],cycle,n)
            count+=1
        for half in range(1,(n-1)//2+1):
            H=[(i,(i+j)%n) for i in range(n) for j in range(1,half+1)]
            for adj in [[[0,1,2]],[[0,1,2],[0,1,2]],[[0,1,2],[0,3,4],[1,3,5],[2,4,5]]]:
                test(adj,H,n)
                count+=1
    print(count,'direct products')
    print('Three blocks of three',picks(3,3))
    print(test([[0,1,2]],[(0,1),(1,2),(2,0)],3))
