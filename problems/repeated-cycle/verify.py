"""Count cycles and compare actual weighted truncations at sample points."""
from collections import Counter
from random import Random


def decorate(d, e, step):
    labels = (2, 3, *range(5, d+e+1))
    B, C = labels[:d-1], labels[d-1:]
    assert len(C) == e-1
    g = [set() for _ in range(3)]

    def new():
        g.append(set())
        return len(g)-1

    def edge(x, y):
        g[x].add(y)
        g[y].add(x)

    for types, direction in [(B, 1), (C, step)]:
        for hub in range(3):
            last = hub
            for degree in types:
                v = new()
                edge(last, v)
                for _ in range(degree-2):
                    edge(v, new())
                last = v
            edge(last, (hub+direction) % 3)
    return g, (4, *B, 4, *C)


def pattern(word):
    return min(part[i:]+part[:i] for part in (word, word[::-1]) for i in range(len(word)))


def cycles(g, length):
    counts = Counter()

    def extend(path):
        u = path[-1]
        if len(path) == length:
            if path[0] in g[u] and path[1] < u:
                counts[pattern(tuple(len(g[i]) for i in path))] += 1
            return
        for v in g[u]:
            if v > path[0] and v not in path and len(g[v]) >= 2:
                extend(path + (v,))

    for s in range(len(g)):
        if len(g[s]) >= 2:
            extend((s,))
    return counts


def truncation(g):
    ports = [(i, j) for i in range(len(g)) for j in g[i]]
    pos = {edge: i for i, edge in enumerate(ports)}
    return [[pos[v, u]] + [pos[u, w] for w in g[u] if w != v] for u, v in ports]


def evaluate(graph, weight, t, prime):
    rows = []
    for i, adj in enumerate(graph):
        row = [0]*len(graph)
        row[i] = t
        for j in adj:
            row[j] = -weight[tuple(sorted((len(adj), len(graph[j]))))]
        rows.append(row)
    det = 1
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i] % prime), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[pivot], rows[i] = rows[i], rows[pivot]
            det = -det
        a = rows[i]
        det = det*a[i] % prime
        inv = pow(a[i], -1, prime)
        rest = [(j, a[j]) for j in range(i+1, len(a)) if a[j]]
        for b in rows[i+1:]:
            factor = b[i]*inv % prime
            if factor:
                for j, val in rest:
                    b[j] = (b[j] - factor*val) % prime
    return det


if __name__ == "__main__":
    rng = Random(3940)
    prime = 1000000007
    for k in range(6, 13):
        for d in range(3, k//2+1):
            g, word = decorate(d, k-d, 1)
            h, _ = decorate(d, k-d, -1)
            assert cycles(g, k)[pattern(word)] == 0
            assert cycles(h, k)[pattern(word)] == 3
            a, b = truncation(g), truncation(h)
            deg = sorted(set(map(len, a)))
            for _ in range(5):
                w = {(i, j): rng.randrange(1, 500) for i in deg for j in deg if i <= j}
                t = rng.randrange(1, prime)
                assert evaluate(a, w, t, prime) == evaluate(b, w, t, prime)
            print("arc lengths", d, k-d, "positions", len(a), "cycle counts 0, 3")
