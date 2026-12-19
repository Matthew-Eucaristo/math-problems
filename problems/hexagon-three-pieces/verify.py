from itertools import combinations, product
from math import isqrt


def defect(n):
    x = isqrt(3*n*n)
    a = 3*n*n-x*x
    b = 2*x+1-a
    def tee(y, e):
        u = (y-n) % 4
        g = (3*n-y)*min(u,4-u)
        assert (3*e+g) % 2 == 0
        return max(g,(3*e+g)//2)
    if n < 4:
        return tee(x,a)
    return min(tee(x,a),tee(x+1,b),max(a+b,2*a-b,2*b-a))


def cuts(n):
    total = 6*n*n
    def spread(u,v):
        w = total-u-v
        return max(u,v,w)-min(u,v,w)
    best = total
    for a,b in combinations(range(1,n),2):
        best = min(best,spread((n+a)**2-n*n,(n+b)**2-n*n))
    for a in range(1,n):
        for w in range(1-n,n-a):
            u = (2*n-a)**2-n*n
            v = ((2*n-w)**2-n*n if w >= 0 else total-((2*n+w)**2-n*n))
            v -= (n-a-w)**2 - max(0,-w)**2
            best = min(best,spread(u,v))
    return best


def pinwheel(n):
    def area(a,b):
        return 2*(n+a)*(n-b)-max(a,0)**2-max(-b,0)**2
    for a,b,c in product(range(1-n,n), repeat=3):
        if a+b+c >= 0 or a == b == c or max(abs(a+b),abs(b+c),abs(c+a)) >= n:
            continue
        areas = [area(a,b),area(b,c),area(c,a)]
        assert min(areas) <= n*n or 2*(max(areas)-min(areas)) >= n


if __name__ == '__main__':
    for n in range(2,101):
        assert cuts(n) == defect(n), n
    for n in range(2,21):
        pinwheel(n)
    print("99 cut minima and pinwheel separation through side 20 verified")
