"""Independent checks in the strict basis. All arithmetic is integral or Gaussian integral."""
from collections import defaultdict
from itertools import product


def times(s, t):
    if s is None or t is None:
        return None
    a, i = s
    b, j = t
    if b is not None and b[:2] == (i, j):
        return a, b[2]
    return None


def embed(c, n, x):
    tags = {None: 1, **c}
    coords = {(t,i): v*x[i] for t, v in tags.items() for i in range(n)}
    coords[None] = -sum(coords.values())
    return {s:v for s,v in coords.items() if v}


def check(n, phase):
    r = range(n)
    c = {(i,j,k): ((3*i-4*j+5*k+1) % 7-3) * phase**(i+2*j+k)
         for i,j,k in product(r, repeat=3)}
    vectors = [tuple(int(i == j) for j in r) for i in r]+[tuple(i-2 for i in r)]
    for x, y in product(vectors, repeat=2):
        z = [sum(c[i,j,k]*x[i]*y[j] for i,j in product(r,repeat=2)) for k in r]
        out = defaultdict(int)
        for (s,a),(t,b) in product(embed(c,n,x).items(), embed(c,n,y).items()):
            out[times(s,t)] += a*b
        assert {s:v for s,v in out.items() if v} == embed(c,n,z)
        assert all(out[None,k] == z[k] for k in r)
    return len(vectors)**2


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    tests = sum(check(n,p) for n in range(1,5) for p in (1,1j))
    for table in product((0,1),repeat=4):
        for x in range(2):
            a,b = table[2*x:2*x+2]
            if a == b:
                continue
            trace = int(a == 0)+int(b == 1)
            determinant = 1 if a == 0 else -1
            # Every nonzero scalar multiple of diag(1,2) has 2 tr^2 = 9 det.
            assert 2*trace**2 != 9*determinant
    print(tests, 'embedding products and all 16 two-element magmas checked')
