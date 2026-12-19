from itertools import combinations, permutations, product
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


def cells_and_boxes(n, smallest, largest):
    cells = [p for p in product(range(-n, n), repeat=3) if sum(p) in (-1, -2)]
    assert len(cells) == 6*n*n
    ranges = list(combinations(range(-n, n+1), 2))
    strips = [[sum(1 << j for j, p in enumerate(cells) if a <= p[i] < b)
               for a, b in ranges] for i in range(3)]
    boxes = {x & y & z for x, y, z in product(*strips)
             if smallest <= (x & y & z).bit_count() <= largest}
    return cells, boxes


def orbit(points):
    def normalized(perm, sign):
        moved = [tuple(sign*p[k] for k in perm) for p in points]
        anchor = min(moved)
        return tuple(sorted(tuple(x-y for x, y in zip(p, anchor)) for p in moved))
    return min(normalized(perm, sign) for perm in permutations(range(3)) for sign in (1, -1))


def shape_test(cells):
    shapes = {}

    def signature(mask):
        if mask not in shapes:
            points = [tuple(3*x-sum(p) for x in p) for j, p in enumerate(cells)
                      if mask & (1 << j)]
            shapes[mask] = orbit(points)
        return shapes[mask]
    return signature


def check_triangles(n):
    goal = defect(n)
    cells, boxes = cells_and_boxes(n, max(1, 2*n*n-goal), 2*n*n+goal)
    full = (1 << len(cells))-1
    signature = shape_test(cells)

    found = 0
    for a in boxes:
        if not a & 1:
            continue
        rest = full ^ a
        first = rest & -rest
        for b in boxes:
            if a & b or not b & first:
                continue
            c = rest ^ b
            if c not in boxes:
                continue
            sizes = [m.bit_count() for m in (a, b, c)]
            spread = max(sizes)-min(sizes)
            if spread <= goal and len({signature(m) for m in (a, b, c)}) == 3:
                assert spread == goal, (n, sizes)
                found += 1
    assert found, n
    print(f"side {n}, minimum {goal}, {found} optimal partitions before symmetry reduction")


def check_four(n):
    cells, boxes = cells_and_boxes(n, max(1, (6*n*n-6+3)//4), (6*n*n+6)//4)
    signature = shape_test(cells)
    first = {}
    for mask in boxes:
        first.setdefault(mask & -mask, []).append(mask)

    def extend(rest, chosen):
        if len(chosen) == 3:
            if rest not in boxes:
                return 0
            pieces = chosen+[rest]
            sizes = [m.bit_count() for m in pieces]
            gap = max(sizes)-min(sizes)
            if gap > 2 or len({signature(m) for m in pieces}) < 4:
                return 0
            assert gap == 2 and n == 12
            assert sorted(sizes) == [215,216,216,217]
            return 1
        count = 0
        for mask in first.get(rest & -rest, []):
            if mask & rest == mask:
                count += extend(rest ^ mask, chosen+[mask])
        return count

    found = extend((1 << len(cells))-1, [])
    assert (found > 0) == (n == 12)
    print(f"side {n}, {found} four-piece tilings of defect at most two before symmetry reduction")


def check_pell():
    x, m = 19, 6
    for i in range(20):
        assert x*x-10*m*m == 1
        n = 2*m
        assert n%4 == 0
        u, w = 2*n-x, n//4
        assert 0 < u < n
        polygons = [
            [(u,-n),(n,-n),(n,0),(u,n-u)],
            [(0,-n),(u,-n),(u,n-u),(0,n)],
            [(-n,w),(0,w),(0,n),(-n,n)],
            [(-n,0),(0,-n),(0,w),(-n,w)]
        ]
        def size(p):
            return abs(sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]+p[:1])))
        a = 3*n*n//2
        assert list(map(size,polygons)) == [a+1,a-1,a,a]
        if i == 0:
            cells = [p for p in product(range(-n,n), repeat=3) if sum(p) in (-1,-2)]
            parts = [[],[],[],[]]
            for p in cells:
                index = 0 if p[0]>=u else 1 if p[0]>=0 else 2 if p[1]>=w else 3
                parts[index].append(tuple(3*z-sum(p) for z in p))
            assert list(map(len,parts)) == [a+1,a-1,a,a]
            assert len(set(map(orbit,parts))) == 4
        x, m = 19*x+60*m, 6*x+19*m
    print("20 Pell constructions checked by integer polygon areas")


if __name__ == '__main__':
    for n in range(2,101):
        assert cuts(n) == defect(n), n
    for n in range(2,21):
        pinwheel(n)
    for n in range(2,7):
        check_triangles(n)
    print("99 cut minima and pinwheel separation through side 20 verified")
    for n in [*range(1,9),12]:
        check_four(n)
    check_pell()
