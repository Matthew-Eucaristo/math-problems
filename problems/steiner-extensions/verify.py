"""Heavy color anchors and binary implications vs direct search over all words."""
from itertools import combinations, product
from collections import Counter


def factor_labels(old):
    # Classic round-robin factorization. Vertex v is the extra point.
    v = len(old)
    label = [[None]*(v+1) for _ in range(v+1)]
    for r, color in enumerate(old):
        for d in range((v+1)//2):
            a, b = (v, r) if not d else ((r-d) % v, (r+d) % v)
            assert label[a][b] is None
            label[a][b] = label[b][a] = color
    return label


def ok(a, b, c):
    return len({a, b, c}) == 2


def binary(graph, choices):
    # Literal 2v+s means taking option s at vertex v.
    n = len(choices)
    reach = [1 << i for i in range(2*n)]
    for u, v in combinations(range(n), 2):
        for a, b in product(range(2), repeat=2):
            if not ok(choices[u][a], choices[v][b], graph[u][v]):
                x, y = 2*u+a, 2*v+b
                reach[x] |= 1 << (y ^ 1)
                reach[y] |= 1 << (x ^ 1)
    for k in range(2*n):
        for j in range(2*n):
            if reach[j] >> k & 1:
                reach[j] |= reach[k]
    return all(not ((reach[x] >> (x+1) & 1) and (reach[x+1] >> x & 1))
               for x in range(0, 2*n, 2))


def extends(graph, sizes):
    vertices = range(len(graph))
    for color, size in sizes.items():
        for anchor in combinations(vertices, size+1):
            if any(graph[u][v] == color for u, v in combinations(anchor, 2)):
                continue
            choices = []
            for u in vertices:
                seen = {graph[u][v] for v in anchor} - {color}
                choices.append((color, next(iter(seen))) if u not in anchor and len(seen) == 1
                               else (color, color))
            if binary(graph, choices):
                return True
    return False


def brute(graph, palette):
    n = len(graph)
    edges = list(combinations(range(n), 2))
    return any(all(len({graph[i][j], word[i], word[j]}) == 2 for i, j in edges)
               for word in product(palette, repeat=n))


def gap_check(s, e):
    return all(t+1 in e for t in range(min(s), max(s)) if t not in s)


if __name__ == '__main__':
    total = yes = 0
    for v, k in [(3, 2), (3, 3), (5, 2), (5, 3), (7, 2)]:
        for old in product(range(k), repeat=v):
            if len(set(old)) != k or old[0] != 0:
                continue
            graph = factor_labels(old)
            result = extends(graph, Counter(old))
            assert result == brute(graph, range(k)), old
            total += 1
            yes += result
    assert 0 < yes < total
    print(total, 'factor labelings checked against every candidate until success,', yes, 'positive')
    count = 0
    for code in product(range(3), repeat=8):
        s = {i for i, c in enumerate(code) if c}
        if not s:
            continue
        e = {i for i, c in enumerate(code) if c == 2}
        new = e | {i+1 for i in s}
        assert gap_check(s, e) == (len(new) == max(new)-min(new)+1)
        count += 1
    print(count, 'abstract pairs of spectra and surviving counts checked.')
