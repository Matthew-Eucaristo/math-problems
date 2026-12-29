"""Integer checks for the diameter templates and arrangement constructions."""
from collections import Counter, deque
from itertools import combinations, product
from math import comb, prod


# Extra two bases r=4,5 only needed when the plane recipe skips r=2.
# Each tuple has three cycle half-lengths, two line counts and a loss.
BASES = {
    8: ((1,1,1,10,14,0),(1,1,8,10,14,0)),
    10:((1,1,5,24,4,6),(1,2,5,9,27,6)),
    12:((1,1,2,16,23,13),(1,2,9,9,33,4)),
    14:((1,1,7,34,8,0),(1,7,7,33,16,12)),
    16:((1,1,4,29,24,2),(1,4,16,29,24,2)),
    18:((1,1,9,42,14,7),(1,6,9,18,50,7)),
    22:((1,1,11,48,22,27),(1,11,11,36,45,30)),
    26:((1,1,13,52,32,48),(1,13,13,27,70,9)),
    36:((1,1,16,41,80,1),(1,16,36,41,80,1)),
    40:((1,1,20,43,90,9),(1,16,50,16,111,9)),
}


def plane(parallel,slopes,loss):
    assert min(parallel,slopes) >= 1
    assert 0 <= loss <= min(parallel,comb(slopes,2))
    t = parallel+slopes+1
    R = t+parallel*slopes+comb(slopes,2)-loss
    return t,2*R


def two(q):
    t = 2*(q-1)
    for b in range(1,t-1):
        a = t-1-b
        loss = t+a*b+comb(b,2)-q*q//2
        if loss >= 0:
            if loss > min(a,comb(b,2)):
                return False
            assert plane(a,b,loss) == (t,q*q)
            return True
    raise AssertionError(q)


def three(q):
    if q == 6:
        t,N = plane(9,4,2)
        assert t+1 == 15 and 2*N == 216
        return
    total = 3*(q-1)
    # q slopes/parallel lines altogether in the uniform construction.
    # At the small sizes try all possible totals, with q first.
    choices = [q] if q>=100 else sorted(range(2,total-2),key=lambda b:abs(b-q))
    for b in choices:
        a = total-2-b
        v = (a*(b+1)-q**3//2)%(a+2)
        if v > a:
            continue
        R = (q**3//2+v-a*(b+1))//(a+2)
        for h in range(1,b):
            f = b-h
            u = b+1+f*h+comb(h,2)-R
            if u<0:
                continue
            if u > min(f,comb(h,2)) or v > f*h+comb(h,2)-3*u:
                continue
            assert plane(f,h,u)==(b+1,2*R)
            assert 2*((a+2)*R+a*(b+1)-v)==q**3
            return a,b,f,h,u,v
    raise AssertionError(q)


def parameters():
    for q in range(6,2001,2):
        assert two(q)==(q not in BASES)
        p = three(q)
        if q in [8,10,34,100]:
            print('r=3',q,'(a,b,f,h,u,v)',p)
    for q,rows in BASES.items():
        for r,row in enumerate(rows,4):
            t,N = plane(*row[3:])
            assert t+sum(row[:3]) == (q-1)*r
            assert N*prod(2*x for x in row[:3]) == q**r
    print('Two- and three-unit bases through 2000 and all 20 exceptional products passed.')


def e8():
    roots = {tuple(2*(s*(k==i)+t*(k==j)) for k in range(8))
             for i,j in combinations(range(8),2) for s,t in product((-1,1),repeat=2)}
    roots.update(v for v in product((-1,1),repeat=8) if prod(v)==1)
    # Coordinates doubled. Check the basis Gram matrix and unit differences.
    basis = [(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
    basis.extend(tuple(2*((i==j+1)-(i==j)) for i in range(8)) for j in range(6))
    edges = {(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)}
    assert len(roots) == 240 and set(basis) <= roots
    for i,x in enumerate(basis):
        for j,y in enumerate(basis):
            assert sum(a*b for a,b in zip(x,y)) == 8*(i==j)-4*((min(i,j),max(i,j)) in edges)
    for x,y in combinations(roots,2):
        diff = tuple(a-b for a,b in zip(x,y))
        norm = sum(z*z for z in diff)
        assert norm%8==0 and (norm==8)==(diff in roots)
    print('All 240 exceptional vectors and unit differences checked.')


def half_example():
    # Hayat and Khan, Proposition 5.3. These words test the template at d=5.
    patterns = {'0000','1000','1100','1110','1111','0111','0011','0001'}
    words = []
    for x in range(1<<15):
        y = x
        bits = ''
        for a,b in ((2,2),(1,2),(2,2),(1,3)):
            u = (y%2**a).bit_count()%2
            v = ((y>>a)%2**b).bit_count()%2
            if u!=v:
                break
            bits += str(u)
            y >>= a+b
        if bits in patterns:
            words.append(x)
    assert len(words)==4**5
    assert all(v.bit_count()%2==0 for v in words)
    for i in range(15):
        assert sum(v>>i&1 for v in words)==512
        for j in range(i):
            assert sum((v>>i)&(v>>j)&1 for v in words)==256
    adj = {x:[y for y in words if (x^y).bit_count()==2] for x in words}
    assert Counter(map(len,adj.values())) == {14:512,15:512}
    for x in words:
        dist = {x:0}
        queue = deque([x])
        while queue:
            v = queue.popleft()
            for y in adj[v]:
                if y not in dist:
                    dist[y] = 1+dist[v]
                    queue.append(y)
        assert all(2*dist[y] == (x^y).bit_count() for y in words)
    assert max((x^y).bit_count() for x in words for y in words)==14
    print('1,024-vertex example passed, diameter 7 and degrees 14 and 15.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    parameters()
    e8()
    half_example()
