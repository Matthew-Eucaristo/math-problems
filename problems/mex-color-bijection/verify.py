from collections import Counter
from functools import cache


@cache
def partitions(n, start=1, strict=False):
    if n == 0:
        return [()]
    return [(x, *rest) for x in range(start, n+1)
            for rest in partitions(n-x, x+strict, strict)]


def mex(p):
    i = 1
    while i in p:
        i += 1
    return i


def route(p, d):
    n = sum(p)
    rest = list(p)
    for k in range(1, d+1):
        rest.remove(k)
    pad = [0]*(n+d+1-len(rest)) + rest
    beads = {j+x for j, x in enumerate(pad)}
    a = tuple(sorted(x-n for x in beads if x > n))
    b = tuple(j for j in range(1, n+1) if n-j not in beads)
    assert sum(a)+sum(b) == n
    assert len(a)-len(b) == d+(n not in beads)
    return a, b


def check(n):
    lanes = {}
    reroutes = 0
    above = {p: mex(p) for p in partitions(n)}
    prev = {}
    for d in reversed(range(n+1)):
        current = {}
        for p, m in above.items():
            if d >= m or (m-d) % 2 == 0:
                continue
            a, b = route(p, d)
            visited = set()
            while len(a)-len(b) > d:
                assert (a, b) not in visited
                visited.add((a, b))
                a, b = route(prev[a, b], d)
                reroutes += 1
            assert (a, b) not in current
            current[a, b] = p
            lanes[d, p] = a, b
        prev = current
    pairs = {(a, b) for i in range(n+1)
             for a in partitions(i, 1, True) for b in partitions(n-i, 1, True)}
    inv = {}
    counts = Counter()
    for p, m in above.items():
        for j in range(m):
            z = 2*j+1-m
            a, b = lanes[abs(z), p]
            if z < 0:
                a, b = b, a
            assert len(a)-len(b) == z and (a, b) not in inv
            inv[a, b] = p, j
            counts[m % 2] += 1
    assert pairs == inv.keys()
    signed = 0
    diagonal = 0
    strict = 0
    for a, b in pairs:
        p, j = inv[a, b]
        assert (len(a)-len(b)+mex(p)-1)//2 == j
        single = set(a) ^ set(b)
        if not single:
            diagonal += 1
        elif min(single) in a:
            strict += 1
            signed += (-1)**len(single)
    assert counts[1] - strict - diagonal == signed
    assert counts[0] - strict == -signed
    if n == 6:
        assert (counts[1], strict+diagonal, signed) == (10, 12, -2)
    return len(pairs), reroutes


if __name__ == "__main__":
    results = [check(n) for n in range(27)]
    print(sum(x for x, _ in results), "marks match independently generated pairs for n = 0..26")
    print(sum(y for _, y in results), "cancellation steps, both signed identities passed")
