"""Two independent finite checks for the fan questions. No plotting libraries needed."""
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import product
from math import gcd


def det(x,y):
    return x[0]*y[1]-x[1]*y[0]


def add(x,y,k=1):
    return x[0]+k*y[0], x[1]+k*y[1]


def angle(x,y):
    def second(v):
        return v[1] < 0 or v[1] == 0 and v[0] < 0
    return int(second(x))-int(second(y)) or -det(x,y)


def fan(h, inside):
    return sorted(((i,j) for i,j in product(range(-h,h+1), repeat=2)
                   if gcd(i,j) == 1 and inside((i,j))), key=cmp_to_key(angle))


def index(v,i):
    x, y, z = v[i-1], v[i], v[(i+1) % len(v)]
    assert det(x,y) == det(y,z) == 1
    return det(x,z)


def pairing(v, inside):
    low, high = {}, {}
    for i,y in enumerate(v):
        k = index(v,i)
        if k == 1:
            c = v[i-1]
            low[c] = y
        if k >= 3:
            c = add(v[i-1],y,-1)
            assert inside(c) and c not in high
            high[c] = y
    assert set(low) == set(high)
    for c,y in low.items():
        d = add(y,c,-1)
        assert not inside(add(c,d,2))
        while not inside(add(c,d,-2)):
            d = add(d,c,-1)
            assert inside(d)
        assert high[c] == d
    return len(low)


def clip(poly, a,b,c):
    """Clip to a*x+b*y+c >= 0. Dropping boundaries does not affect areas."""
    if not poly:
        return []
    out = []
    for x,y in zip(poly,poly[1:]+poly[:1]):
        s,t = (a*p[0]+b*p[1]+c for p in (x,y))
        if s >= 0:
            out.append(x)
        if s*t < 0:
            out.append(tuple(i+s*(j-i)/(s-t) for i,j in zip(x,y)))
    return out


def mass(r, k, cap):
    """Twice the area of the retained cylinders at gap r, max digit cap."""
    def visit(poly, x,y, left):
        area = abs(sum(det(a,b) for a,b in zip(poly,poly[1:]+poly[:1])))
        if not area:
            return 0
        if not left:
            return area if y[1] >= k else 0
        subtotal = 0
        for d in range(1,cap+1):
            z = add((-x[0],-x[1]),y,d)
            part = clip(poly,-z[0],-z[1],1)
            part = clip(part,z[0]+y[0],z[1]+y[1],-1)
            subtotal += visit(part, y,z, left-1)
        return subtotal
    return visit([(Q(0),Q(1)),(Q(1),Q(0)),(Q(1),Q(1))],(1,0),(0,1),r)


def check_runs(v):
    for i, u in enumerate(v):
        prev, cur = 0,1
        for r in range(1, min(9,len(v)//2-1)):
            d = index(v, (i+r)%len(v))
            prev, cur = cur, d*cur-prev
            assert cur == det(u,v[(i+r+1)%len(v)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    tests = total = 0
    for h in range(2,31):
        for norm, unit in [
            (lambda x,y:max(abs(x),abs(y)), h),
            (lambda x,y:x*x+y*y, h*h),
            (lambda x,y:abs(x)+abs(y), h),
            (lambda x,y:2*x*x+2*x*y+3*y*y, h*h),
            (lambda x,y:max(abs(x),abs(y),abs(x-y)), h),
            (lambda x,y:max(abs(2*x-y),abs(y)), h),
        ]:
            inside = lambda v: norm(*v) <= unit
            if not all(inside(p) for p in product((-2,2),repeat=2)):
                continue
            v = fan(h,inside)
            total += pairing(v,inside)
            check_runs(v)
            tests += 1
    print(tests, 'fans,', total, 'matched pairs, determinant recurrences checked')
    for cap in (2,4,8,16):
        assert mass(1,2,cap) == Q(2,3)-Q(4,(cap+1)*(cap+2))
    R,M = 5,16
    q=Q(1,3)
    p=1-q
    lower = sum(p*q**r*mass(r,2,M) for r in range(R+1))
    upper = lower+q**(R+1)+Q(4,(M+1)*(M+2))*q/p
    assert lower < upper <= 1
    print('q=1/3, k=2, R=5, M=16', lower, upper, float(lower), float(upper))
