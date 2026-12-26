"""Check the envelopes by simulating exact synchronous updates."""
from itertools import combinations
from math import ceil
from fractions import Fraction

def run(n, edges, p, q):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    days = [0] * n
    active = {0}
    time = 0
    while len(active) < n:
        nxt = set()
        frontier = False
        for v, neighbors in enumerate(adj):
            if v in active:
                continue
            b = len(neighbors & active)
            if b:
                frontier = True
            if q*b >= len(neighbors)*(q-p*days[v]):
                nxt.add(v)
            else:
                days[v] += b
        if not frontier:
            return -1  # disconnected
        active.update(nxt)
        time += 1
    return time

def bounds(n, p, q):
    B = 1 + ceil(Fraction(q, 2*p))
    K = 1 + ceil(Fraction(2*q, 3*p))
    return (n-2)*B + 1 if n > 1 else 0, (n-3)*B + K if n >= 4 else 0

def check():
    rates = ((1,20), (1,13), (1,11), (1,6), (2,7), (1,2), (2,3), (1,1))
    for p, q in rates:
        for n in range(1,6):
            edges = list(combinations(range(n), 2))
            # Relabel any source as 0.
            best = max(run(n, [e for i, e in enumerate(edges) if mask >> i & 1], p, q)
                       for mask in range(1 << len(edges)))
            assert best == max(bounds(n, p, q))
        for n in range(4,41):
            path = [(u,u+1) for u in range(n-1)]
            triangle = path + [(n-3,n-1)]
            assert (run(n,path,p,q),run(n,triangle,p,q)) == bounds(n,p,q)
    assert run(4,[(0,1),(1,2),(2,3)],1,2) == 5
    print("Sharp maxima through order 5 for eight rates and witnesses through order 40 verified.")

if __name__ == "__main__":
    check()
