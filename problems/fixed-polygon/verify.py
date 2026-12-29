"""Test half-grid convex polygons via direct lattice-point counts."""
from itertools import combinations, product
from math import gcd


def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def hull(points):
    def half(xs):
        stack=[]
        for x in xs:
            while len(stack)>1 and cross(stack[-2],stack[-1],x)<=0:
                stack.pop()
            stack.append(x)
        return stack[:-1]
    return half(points)+half(reversed(points))


def test(poly):
    edges=list(zip(poly,poly[1:]+poly[:1]))
    twice_length=0
    miss=0
    for a,b in edges:
        g=gcd(a[0]-b[0],a[1]-b[1])
        twice_length+=g
        if cross((0,0),a,b)%(2*g):
            miss+=g
    vals=[1]
    for k in range(1,6):
        dilated=[(k*x,k*y) for x,y in poly]
        sides=list(zip(dilated,dilated[1:]+dilated[:1]))
        vals.append(sum(all(cross(a,b,z)>=0 for a,b in sides)
                        for z in product(range(0,4*k+1,2),repeat=2)))
    a,b,c,d,e,f=vals
    # Linear coefficient times eight for even and odd quadratic interpolants.
    even=2*(4*c-e-3*a)
    odd=4*(d-b)-4*(f-2*d+b)
    assert even==2*twice_length and odd==2*(twice_length-miss)
    return bool(miss)


if __name__=='__main__':
    total=lost=0
    grid=list(product(range(5),repeat=2))
    for r in (3,4):
        for pts in combinations(grid,r):
            poly=hull(pts)
            if len(poly)==r:
                total+=1
                lost+=test(poly)
    print(total,"polygons,",lost,"with a missing line and a linear coefficient gap.")
