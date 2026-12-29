"""Check the half-open fundamental parallelepiped and character arithmetic."""
from collections import Counter


def product(f,g):
    h = [0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j]+=a*b
    return h


def box(column):
    h = column[-1]
    counts = Counter()
    for j in range(h):
        # Last-coordinate coefficient j/h. Complete the other coordinates
        # and finally the homogenizing coordinate to integers.
        nums = [(-a*j)%h for a in column[:-1]]+[j]
        nums += [(-sum(nums))%h]
        assert all(0<=v<h for v in nums) and not sum(nums)%h
        assert all((a*j+u)%h==0 for a,u in zip(column[:-1],nums))
        counts[sum(nums)//h] += 1
    return [counts[i] for i in range(max(counts)+1)]


def check():
    H = box([-1,-1,-1,-1,-6,20])
    G = [1,0,5,-1,4,1]
    assert H == [1,1,5,4,3,5,1] == product(G,[1,1])
    h = product(H,[1,1])
    t = product(G,[1,0,1])
    plus = product(G,[1,1,1])
    minus = [0]+G+[0]
    assert [a+b for a,b in zip(plus,minus)]==h
    assert [a-b for a,b in zip(plus,minus)]==t
    assert sum(h)==40 and h[2]==6 and 10+h[1]==12
    assert minus[4]==-1
    print("h*",h,"trace",t,"sign",minus)
    # Endpoints of the projected segment have exactly two required lifts.
    for y in [0,1]:
        orbit = {(x,y) for x in (0,1)}
        assert {(1-x,v) for x,v in orbit}==orbit
        assert {v for v in orbit if v==(1-v[0],v[1])}==set()
    for m in range(2,501):
        r=box([1,1,m])
        assert r==[1,0,m-1]
        assert product(minus,r)[4]==-1 and sum(product(h,r))==40*m
    print("499 extensions")


if __name__=='__main__':
    check()
