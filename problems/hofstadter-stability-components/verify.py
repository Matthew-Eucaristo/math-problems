"""Construct the original parent graph and test every seed of length at most 16."""
from itertools import combinations


def prefix(p):
    m = len(p)//2
    # The prefix through H only needs the first three output bits of T0.
    tape = (iter(p + [1]), iter(p[:-1]))
    word = []
    bit = 0
    for _ in range(3):
        bit = next(tape[bit])
        word.append(bit)
    F = [i//2 for i in range(4*m+3)]
    G = F[:]
    for i in range(2*m, 4*m+1):
        F[i] = m + sum(p[:i-2*m])
        G[i] = i - F[i]
    for i in (1, 2):
        F[4*m+i] = 2*m+i-sum(word[:i])
        G[4*m+i] = 2*m+sum(word[:i+1])
    Q = [None, 1]
    for n in range(2, 24*m+6):
        j, r = divmod(n, 6)
        Q.append((6*G[j]+1, 6*F[j+2]-1, 6*G[j+1]+1,
                  6*F[j+1]+3, 6*G[j+2]-3, 6*F[j+2]-1)[r])
    return Q


def check(p):
    Q = prefix(p)
    H = len(Q)-1
    edges = [set() for _ in range(H+1)]
    n, stop = H, 0
    while stop < 6:
        n += 1
        a, b = n-Q[n-3], n-Q[n-6]
        assert 0 < a < n and 0 < b < n
        Q.append(Q[a]+Q[b]-(-1)**n)
        assert Q[n]-Q[n-6] in (0, 6)
        a, b = a if a <= H else 0, b if b <= H else 0
        edges[a].add(b)
        edges[b].add(a)
        stop = stop+1 if a == b == 0 else 0
    pins = {0, *range(H-5, H+1)}
    seen = set()
    isolated = 0
    for i in range(H+1):
        if i in seen:
            continue
        colors = {i: 1}
        queue = [i]
        bipartite = True
        while queue:
            x = queue.pop()
            for y in edges[x]:
                if y in colors:
                    if colors[y] == colors[x]:
                        bipartite = False
                else:
                    colors[y] = -colors[x]
                    queue.append(y)
        seen.update(colors)
        if bipartite and pins.isdisjoint(colors):
            assert not edges[i] and len(colors) == 1
            isolated += 1
    assert isolated == 6*len(p)-3


if __name__ == "__main__":
    for m in range(1, 9):
        count = 0
        for ones in combinations(range(1, 2*m-1), m-1):
            p = [int(x in ones) for x in range(2*m-1)] + [1]
            check(p)
            count += 1
        print(f"length {2*m} checked {count} seeds")
