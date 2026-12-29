"""Check the labellings against the middle graph of each original star or path."""
from collections import Counter
from itertools import combinations


def middle(stems):
    at={}
    for i,edge in enumerate(stems):
        for x in edge:
            at.setdefault(x,[]).append(i)
    edges=set()
    for x,ids in at.items():
        edges.update(combinations(ids,2))
        edges.update((i,len(stems)+x) for i in ids)
    return edges


def test(stems,labels):
    assert set(labels)==middle(stems)
    assert sorted(labels.values())==list(range(1,len(labels)+1))
    sums=Counter()
    for (u,v),x in labels.items():
        sums[u]+=x
        sums[v]+=x
    assert all(sums[u]!=sums[v] for u,v in labels)
    return len(set(sums.values()))


def star(d):
    m=d*(d+1)//2
    N=m+d
    lab={(i,d):i+1 for i in range(d)}
    lab.update({(i,d+i+1):m+i for i in range(d)})
    lab.update(zip(combinations(range(d),2),list(range(d+1,m))+[N]))
    assert test([(0,i+1) for i in range(d)],lab)==2*d


def path(a,b,c,expect):
    m=len(a)
    labels={(i,m+i):x for i,x in enumerate(a)}
    labels.update({(i,m+i+1):x for i,x in enumerate(b)})
    labels.update({(i,i+1):x for i,x in enumerate(c)})
    assert test([(i,i+1) for i in range(m)],labels)==expect


def five(m):
    a=[2*m-1]+[m+i-1 for i in range(1,m)]
    z=[3*m-1-i//2 if i%2==0 else 2*m+i//2 for i in range(m)]
    b=list(range(m-1,0,-1))+[z[-1]]
    path(a,b,z[:-1],5 if m>=3 else 4)


FOUR=[
    ([5,1],[4,3],[2]),
    ([5,1,2],[4,3,6],[7,8]),
    ([11,3,2,4],[8,9,7,10],[1,6,5]),
    ([14,4,1,2,9],[10,13,12,5,7],[3,6,8,11]),
    ([17,7,14,5,13,11],[10,3,12,4,6,15],[9,8,2,16,1]),
    ([20,12,6,11,1,18,16],[8,14,9,19,2,4,10],[5,15,3,13,17,7])
]


if __name__=='__main__':
    for d in range(2,151):
        star(d)
    for m in range(2,501):
        five(m)
    for a,b,c in FOUR:
        path(a,b,c,4)
    print('Stars from 2 to 150 leaves. Paths from 2 to 500 edges, including 6 four-weight witnesses.')
