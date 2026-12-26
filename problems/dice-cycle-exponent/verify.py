"""Construct exact dice and check the win counts independently, using only Python."""
from bisect import bisect_left
from itertools import combinations, combinations_with_replacement, product


def wins(x, y):
    ranks = sorted(y)
    return sum(bisect_left(ranks, u) for u in x)


def active(s, k, top):
    a, b = divmod(k, s)
    d = int(a < s)
    x = [1] * (s - a - d) + [3] * d + [5] * a
    y = [2] * b + [4] * (s - b)
    return (x + [top - 2, top] * (s // 2), y + [top - 1] * s)


def passive(s, j, top):
    return [6 + j, top - 3 - j] * s


def bases(b, m):
    parts = []
    for start in range(1, m + 1, b):
        size = min(b, m - start + 1)
        parts.append(combinations_with_replacement(range(start, start + size), size))
    return [sum(group, ()) for group in product(*parts)]


def construct(base, s, edges, neutral):
    adj = [set() for _ in base]
    for a, b in edges:
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    q = max(map(len, adj)) ** 2 + 1
    top = 2 * q + 4
    assert s % 2 == 0 and 2 * s >= top
    colors = {}
    for v, neighbors in enumerate(adj):
        near = neighbors.union(*(adj[j] for j in neighbors))
        colors[v] = min(set(range(q)) - {colors.get(j) for j in near})

    m = len(base[0])
    n = m + q * (q - 1) * s
    assert not (neutral and n % 2)
    goal = n * n // 2 + int(not neutral)
    slots = {}
    for v, w in edges:
        z = goal - (n * n - m * m) // 2 - wins(base[v], base[w])
        i, j = sorted((colors[v], colors[w]))
        k = s * s // 2 + (z if colors[v] == i else -z)
        assert 0 <= k <= s * s
        pair = active(s, k, top)
        for u in (v, w):
            assert (u, i, j) not in slots
            slots[u, i, j] = pair[int(colors[u] == j)]

    dice = list(map(list, base))
    for r, (i, j) in enumerate(combinations(range(q), 2)):
        other = sorted(set(range(q)) - {i, j})
        for u, die in enumerate(dice):
            if colors[u] in (i, j):
                part = slots.get((u, i, j), active(s, 0, top)[int(colors[u] == j)])
            else:
                part = passive(s, other.index(colors[u]), top)
            die.extend(m + 2 * r * s + f for f in part)
    assert all(len(d) == n and 1 <= min(d) and max(d) <= n for d in dice)
    assert len(set(tuple(sorted(d)) for d in dice)) == len(base)
    for v, w in edges:
        assert wins(dice[v], dice[w]) == goal


def cycle(size):
    return [(j, (j + 1) % size) for j in range(size)]


def check():
    for s in (8, 10, 16, 20, 32):
        for k in range(s * s + 1):
            x, y = active(s, k, 14)
            assert wins(x, y) == 3 * s * s // 2 + k
            assert wins(y, x) + wins(x, y) == 4 * s * s
            z = [passive(s, j, 14) for j in range(3)]
            for u, v in combinations(z + [x, y], 2):
                if u is x and v is y:
                    continue
                assert wins(u, v) == wins(v, u) == 2 * s * s

    small = bases(2, 8)
    assert len(small) == 81
    for size in range(3, 82):
        construct(small[:size], 8, cycle(size), False)
    large = bases(3, 9)
    assert len(large) == 1000
    construct(large, 8, cycle(1000), False)
    construct(small[:15], 20, cycle(13) + [(0, 13), (13, 14), (14, 0)], True)
    print("All helper counts passed. G168 lengths 3..81, G169 length 1000, H5448 flagged length 13.")


if __name__ == "__main__":
    check()
