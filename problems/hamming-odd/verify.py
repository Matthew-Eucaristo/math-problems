"""Check the finite E6 lemma and sample the A arithmetic. Python 3.10+, no packages."""
from fractions import Fraction
from itertools import product, combinations
from math import isqrt


def gram(lengths):
    r = 1 + sum(lengths)
    g = [[2*int(i == j) for j in range(r)] for i in range(r)]
    i = 0
    for length in lengths:
        p = 0
        for _ in range(length):
            i += 1
            g[p][i] = g[i][p] = -1
            p = i
    return g


def inverse(g):
    n = len(g)
    a = [list(map(Fraction, row))+[Fraction(i == j) for j in range(n)]
         for i,row in enumerate(g)]
    det = 1
    for i in range(n):
        p = a[i][i]
        assert p > 0
        det *= p
        a[i] = [x/p for x in a[i]]
        for j in range(n):
            if j != i:
                a[j] = [x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return det, [row[n:] for row in a]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mul(g,x):
    return tuple(dot(row,x) for row in g)


def exceptional():
    det,h = inverse(gram((1,2,4)))
    assert det == 1 and all(h[i][i] % 2 == 0 for i in range(8))
    g = gram((1,2,2))
    det,h = inverse(g)
    assert det == 3
    three = [[3*v for v in row] for row in h]
    assert all(v.denominator == 1 for row in three for v in row)
    residues = set()
    for y in product(range(3), repeat=6):
        z = mul(three,y)
        # Adding 3 to any coordinate preserves 3 times the norm modulo 6.
        r = dot(y,z) % 6
        residues.add(r)
        assert (r == 0) == all(v % 3 == 0 for v in z)
    assert residues == {0,4}
    # A coordinate is an inner product with a dual basis vector.
    bounds = [isqrt(int(2*h[i][i])) for i in range(6)]
    roots = [x for x in product(*(range(-k,k+1) for k in bounds)) if dot(x,mul(g,x)) == 2]
    assert len(roots) == 72
    return g,sorted(x for x in roots if x > tuple(-v for v in x))


def bits(m):
    while m:
        a = m & -m
        yield a.bit_length()-1
        m -= a


def parity(columns, target):
    """Find all subsets whose mod-2 column sum is target."""
    basis, zero = {}, []
    for j,v in enumerate(columns):
        used = 1 << j
        while v:
            i = v.bit_length()-1
            if i not in basis:
                basis[i] = v,used
                break
            b,c = basis[i]
            v ^= b
            used ^= c
        if not v:
            zero.append(used)
    sol = 0
    while target:
        b,c = basis[target.bit_length()-1]
        target ^= b
        sol ^= c
    masks = [sol]
    for v in zero:
        masks += [m ^ v for m in masks]
    assert len(masks) == len(set(masks)) == 32768
    return set(masks)


def representatives(masks, permutations):
    """Partition the parity solutions by the six simple reflections."""
    while masks:
        m = min(masks)
        orbit = [m]
        masks.remove(m)
        for v in orbit:
            for p in permutations:
                w = sum(1 << p[i] for i in bits(v))
                if w in masks:
                    masks.remove(w)
                    orbit.append(w)
        yield m,len(orbit)


def main():
    g,lines = exceptional()
    assert len(lines) == 36
    images = [mul(g,x) for x in lines]
    inner = [[dot(x,y) for y in images] for x in lines]
    index = {tuple(sign*c for c in x):i for i,x in enumerate(lines) for sign in [-1,1]}
    permutations = []
    for k in range(6):
        p = []
        for x,y in zip(lines,images):
            z = list(x)
            z[k] -= y[k]
            p.append(index[tuple(z)])
        assert sorted(p) == list(range(36))
        permutations.append(p)

    # For each line i, record the pairs j,k that complete a triangle with it.
    pairs = [[] for _ in lines]
    for i,j in combinations(range(36),2):
        v = inner[i][j]
        if v:
            k = index[tuple(a-v*b for a,b in zip(lines[i],lines[j]))]
            pairs[k].append((1<<i)|(1<<j))
    assert all(len(row)==10 for row in pairs)
    flip = [sum(1<<j for j,v in enumerate(row) if v == 1) for row in inner]
    def add(groups,m,i):
        # Put the new line i on its positive side. Every completed triangle
        # forces all three pairings to -1. A connected group may flip as a unit.
        touched = 0
        for p in pairs[i]:
            if p & m == p:
                touched |= p
        if not touched:
            return groups
        pos = (1<<i) | (touched & ~flip[i])
        neg = touched & flip[i]
        keep = []
        for a,b in groups:
            same = (pos & a) or (neg & b)
            reverse = (pos & b) or (neg & a)
            if same and reverse:
                return None
            if same:
                pos |= a
                neg |= b
            elif reverse:
                pos |= b
                neg |= a
            else:
                keep.append((a,b))
        return keep+[(pos,neg)]

    def extend(groups,m,free):
        singles = sum((a|b).bit_count() for a,b in groups)
        capacity = 2*m.bit_count()-singles
        if capacity >= 27:
            assert capacity == singles == m.bit_count() == 27
            unused = [i for i in range(36) if not (m>>i)&1]
            # The remaining directions lie in three mutually orthogonal triples.
            parts = {frozenset(j for j in unused if inner[i][j]) for i in unused}
            assert len(parts) == 3 and all(len(t)==3 for t in parts)
            assert len(set().union(*parts)) == 9
            for part in parts:
                a,b,c = sorted(part)
                assert ((1<<a)|(1<<b)) in pairs[c]
            yield m
        while capacity+2*free.bit_count() >= 27 and free:
            one = free & -free
            free -= one
            new = add(groups,m,one.bit_length()-1)
            if new is not None:
                yield from extend(new,m|one,free)

    def pack(a):
        return sum((x%2)<<(6*i+j) for i,row in enumerate(a) for j,x in enumerate(row))

    columns = [pack([[a*b for b in y] for a in y]) for y in images]
    masks = parity(columns,pack(g))
    assert all(m.bit_count()%2 for m in masks)
    good = checked = survivors = 0
    for mask,size in representatives(masks,permutations):
        groups,m = [],0
        for j in bits(mask):
            groups = add(groups,m,j)
            if groups is None:
                break
            m |= 1<<j
        if groups is None:
            continue
        good += 1
        checked += size
        total = sum(1 for _ in extend(groups,m,((1<<36)-1)^m))
        survivors += total
        print(f'{m:11d}  orbit {size:4d}  extensions of capacity at least 27: {total}')
    assert (good,checked,survivors) == (9,9944,22)
    print('E6 check complete. All surviving extensions have a disconnected set of directions.')


def arithmetic():
    # Spot-check the all-q descent against the original norm equation.
    for m in range(2,2001):
        for k in range(1,m//2+1):
            q,r = divmod(m*(m-1),k*(m-k))
            if r or q < 3 or q%2 == 0:
                continue
            if (k*pow(q,m,m)) % m == 0:
                assert (k,m) == (1,q)
    print('A-type arithmetic through m=2000 passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    main()
    arithmetic()
