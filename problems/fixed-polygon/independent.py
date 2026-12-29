"""Segment lemma by residue and by direct point membership, including negative endpoints."""
from itertools import combinations, product
from math import gcd


def test(a,b):
    u,v=b[0]-a[0],b[1]-a[1]
    g=gcd(u,v)
    u,v=u//g,v//g
    # Endpoints are numerator pairs with denominator two.
    hit=(a[0]*v-a[1]*u)%2==0
    def brute(k):
        xs=range((min(a[0],b[0])*k+1)//2,max(a[0],b[0])*k//2+1)
        ys=range((min(a[1],b[1])*k+1)//2,max(a[1],b[1])*k//2+1)
        return sum((2*x-a[0]*k)*v==(2*y-a[1]*k)*u for x,y in product(xs,ys))
    assert bool(brute(1))==hit
    assert brute(2)==g+1
    assert brute(3)-brute(1)==g*int(hit)
    return hit


if __name__=='__main__':
    grid=list(product(range(-5,6),repeat=2))
    hits=[test(a,b) for a,b in combinations(grid,2)]
    print(len(hits),"edges,",sum(hits),"meet the lattice.")
