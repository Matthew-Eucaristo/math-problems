"""Check nonconstant Perron profiles for H(2,q), q=3,4,5. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import isqrt


def tables(q):
    n, c, rho = q*q, q, 2*q*(q-1)
    norm = rho*(rho+c)
    for a in range(1,n-2*c+1):
        if norm%a or any(a%(d*d)==0 for d in range(2,isqrt(a)+1)):
            continue
        gap = isqrt((n-2*c)//a)
        small = isqrt((n-2)//a)+1
        def extend(row, left, total):
            size = n-len(row)
            if not size:
                if not left and row[0] != row[-1]:
                    yield a,gap,row
                return
            low = row[-1] if row else small
            high = isqrt(left//size)
            if row:
                high = min(high,low+gap)
            for x in range(low,high+1):
                # All later labels lie between x and x+(size-1)*gap.
                if size*(x+(size-1)*gap)**2 < left:
                    continue
                if row and total+size*x > (rho+1)*row[0]:
                    break
                yield from extend(row+(x,),left-x*x,total+x)
        yield from extend((),norm//a,0)


def ranges(q,a,gap,row):
    rho = 2*q*(q-1)
    s = sum(row)
    mult = Counter(row)
    if rho*(row[-1]+row[-2]) < 3*s:
        return
    bounds = {}
    for x in mult:
        lower = 0
        for y in mult:
            k = mult[y]-(y==x)
            if not k:
                continue
            lo = max(1,(abs(x-y)+gap-1)//gap)
            hi = min(2*a*x*y//(rho+q),rho*(x+y)//s)
            if lo>hi:
                return
            lower += k*lo*y
            bounds[x,y] = (lo,hi)
        if lower > rho*x:
            return
    return bounds


def transmissions(q,a,row,x,bounds):
    # For one row, keep (sum of squares, weighted sum) and all possible
    # ordinary sums encoded as set bits. Translate each distance by its minimum.
    entries = list(row)
    entries.remove(x)
    terms = sorted((bounds[x,y],y) for y in entries)
    norm = a*x*x-sum(lo*lo for (lo,hi),y in terms)
    weight = 2*q*(q-1)*x-sum(y*lo for (lo,hi),y in terms)
    if min(norm,weight)<0:
        return []
    vals = {(0,0):1}
    for (lo,hi),y in terms:
        if lo==hi:
            continue
        new = defaultdict(int)
        for d in range(lo,hi+1):
            dw,ds = (d-lo)*y,d*d-lo*lo
            for (u,v),mask in vals.items():
                if u+ds<=norm and v+dw<=weight:
                    new[u+ds,v+dw] |= mask << (d-lo)
        vals = new
    mask = vals.get((norm,weight),0)
    base = sum(lo for (lo,hi),y in terms)
    return [base+i for i in range(mask.bit_length()) if mask>>i&1]


def joint(q,a,row,T):
    s = sum(row)
    totals = {(0,0)}
    for x in row:
        totals = {(u+t*x,v+t*(t+q)) for u,v in totals for t in T[x]}
    return (2*q*(q-1)*s,a*s*s) in totals


def search(q):
    stages = [0,0,0]
    kept = []
    for a,gap,row in tables(q):
        bounds = ranges(q,a,gap,row)
        if not bounds:
            continue
        stages[0] += 1
        T = {}
        for x in sorted(set(row)):
            T[x] = transmissions(q,a,row,x,bounds)
            if not T[x]:
                break
        else:
            stages[1] += 1
            if joint(q,a,row,T):
                stages[2] += 1
                kept.append((a,dict(Counter(row)),T))
    print(q,stages,kept)
    return stages,kept


def pairs(q,a,hist,x):
    # All surviving profiles have labels 4 and 6. List distances in order
    # within each class, without assuming anything about the order of vertices.
    small,big = 4,6
    assert set(hist) == {small,big}
    rho = 2*q*(q-1)
    def lists(y):
        lim = 2*a*x*y//(rho+q)
        return combinations_with_replacement(range(1,lim+1),hist[y]-(x==y))
    for L in lists(small):
        for H in lists(big):
            if 4*sum(L)+6*sum(H)!=rho*x:
                continue
            if sum(d*d for d in L+H)!=a*x*x:
                continue
            yield L,H


def final_checks(q,a,hist,T):
    low = list(pairs(q,a,hist,4))
    high = list(pairs(q,a,hist,6))
    assert low and high
    assert all(set(T[x]) <= {sum(L)+sum(H) for L,H in choices}
               for x,choices in [(4,low),(6,high)])
    if q == 4:
        assert all(H.count(1)==1 for L,H in low)
        assert all(L.count(1)<=1 for L,H in high)
        assert hist[4] > hist[6]
    if q == 5:
        assert all(H.count(1)==4 for L,H in low)
        assert max(L.count(1) for L,H in high)==6
        assert 4*hist[4] == 6*hist[6]
        assert all(H.count(2)==3 for L,H in high if L.count(1)==6)
        assert hist[6]%4 != 0
    print('label 4 and 6 row options',len(low),len(high))


def main():
    assert search(3)==([1,0,0],[])
    for q,expected in [(4,([7,1,1],[(2,{4:12,6:4},{4:[20],6:[32]})])),
                       (5,([248,28,1],[(3,{4:15,6:10},{4:[32],6:[48,50]})]))]:
        stages,kept = search(q)
        assert (stages,kept)==expected
        final_checks(q,*kept[0])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    main()
