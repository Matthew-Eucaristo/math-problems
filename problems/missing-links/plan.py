"""Missing-link placement and a rational enclosure of optimal connectivity."""
import argparse
from fractions import Fraction as Q
from math import isqrt


def assignment(m,n,r):
    if not (2 <= m <= n and m+n <= r <= m*n):
        raise ValueError('Require 2 <= m <= n and m+n <= r <= mn')
    b,t = divmod(r,n)
    q,extra = divmod(r,m)
    high,up = divmod(t*(b+1),m)
    first = q-high in (0,n-t)
    D = set()
    j = k = 0
    for i in range(m):
        d = q+(i < extra)
        w = high+((i < up) if first else (i >= m-up))
        assert 0 <= w <= t and 0 <= d-w <= n-t
        for _ in range(w):
            D.add((i,j%t))
            j += 1
        for _ in range(d-w):
            D.add((i,t+k%(n-t)))
            k += 1
    return D


def two_ok(n,r,x):
    if x <= 2:
        return False
    s = r-n
    a = (2*n-r)//2
    common = s/(x-2)
    u,v = [x-s-common-x*j/(x-1) for j in (a,2*n-r-a)]
    return u >= 0 and v >= 0 and u*v >= common**2


def enclosure(m,n,r,D,precision=10**9):
    # Enclose square roots with integer floor and ceiling on a fixed grid.
    def interval(size,total,high):
        a = ((total-size)**2+4*size*high)*precision**2
        y = isqrt(a)
        return tuple(Q((total+size)*precision+j,2*size*precision) for j in (y,y+(y*y<a)))
    b,t = divmod(r,n)
    low = b+interval(m,r,t*(b+1))[0]
    d = [0]*m
    w = [0]*m
    for i,j in D:
        d[i] += 1
        w[i] += j<t
    high = b+max(interval(1,x,h)[1] for x,h in zip(d,w))
    if m==2:
        while (high-low)*precision>1:
            mid = (high+low)/2
            if two_ok(n,r,mid):
                high = mid
            else:
                low = mid
    return max(Q(0),m+n-high),m+n-low


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('m',type=int)
    p.add_argument('n',type=int)
    p.add_argument('missing',type=int)
    args = p.parse_args()
    m,n,r = args.m,args.n,args.missing
    try:
        D = assignment(m,n,r)
    except ValueError as exc:
        p.error(str(exc))
    low,high = enclosure(m,n,r,D)
    print('Approximate interval [{:.9f}, {:.9f}]'.format(float(low),float(high)))
    print('Guaranteed connectivity at least',low)
    print('Optimal connectivity at most',high)
    if m==2 or r%m==0 and (r%n)*(r//n+1)%m==0:
        print('Optimal placement by the theorem.')
    print('Cross-links to KEEP (zero-based indices on each side)')
    for i in range(m):
        print(i,'->',*[j for j in range(n) if (i,j) not in D])


if __name__=='__main__':
    main()
