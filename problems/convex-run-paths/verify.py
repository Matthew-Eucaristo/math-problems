"""Run formula and independent ambient Hasse-diagram census. Python 3.10+."""
from collections import Counter
from itertools import groupby, product
from math import comb


def codes(runs):
    """Map each valid run code to its minimum stock and run endpoints."""
    assert all(r for r in runs)
    assert all(x*y < 0 for x, y in zip(runs, runs[1:]))
    choices = [(i, j) for i in (0, 1) for j in (2, 3)]

    def extend(points, code):
        t = len(code)
        if t == len(runs):
            low = [min(p[i] for p in points) for i in range(4)]
            yield tuple(code), tuple(-a for a in low), tuple(points)
            return
        for u, v in choices:
            if t and code[-1] == (u, v):
                continue
            end = list(points[-1])
            end[u] -= runs[t]
            end[v] += runs[t]
            for i in range(t):
                # Each boundary run contributes between 1 and its full length.
                for direction in (1, -1):
                    delta = [b-a for a, b in zip(points[i], end)]
                    for k, (x, y) in [(i, code[i]), (t, (u, v))]:
                        if direction*runs[k] < 0:
                            delta[x] += runs[k]+direction
                            delta[y] -= runs[k]+direction
                    if all(direction*z >= 0 for z in (-delta[0], -delta[1], *delta[2:])):
                        break
                else:
                    continue
                break
            else:
                yield from extend(points+[tuple(end)], code+[(u, v)])

    return extend([(0,)*4], [])


def histogram(word):
    assert set(word) <= {'+', '-'}
    runs = [(1 if c == '+' else -1)*len(list(g)) for c, g in groupby(word)]
    return Counter(sum(stock) for _, stock, _ in codes(runs))


def ambient(n, limit):
    """Use the original threshold implications, with no transfer codes."""
    vertices = [(r, j, k) for r in range(1, n) for j in range(1, r+1)
                for k in range(j+1, j+n-r+1)]
    ids = {v: i for i, v in enumerate(vertices)}
    size = len(ids)
    down = [1 << i for i in range(size)]
    for i, (r, j, k) in enumerate(vertices):
        for v in ((r, j, k-1), (r, j+1, k+1), (r-1, j, k), (r+1, j+1, k)):
            if v in ids:
                down[i] |= 1 << ids[v]
    for i in range(size):
        for j in range(size):
            if down[j] >> i & 1:
                down[j] |= down[i]
    up = [sum(1 << j for j in range(size) if down[j] >> i & 1) for i in range(size)]
    edges = [[] for _ in vertices]
    for i, j in product(range(size), repeat=2):
        if (up[i] & down[j]).bit_count() == 2:
            edges[i].append(('+', j))
            edges[j].append(('-', i))
    counts = Counter()

    def visit(w, path, mask):
        counts[w] += 1
        if len(w) == limit:
            return
        for step, j in edges[path[-1]]:
            if mask >> j & 1:
                continue
            for l in range(len(path)-1):
                i = path[l]
                segment = w[l:] + step
                above, below = up[i] & down[j], down[i] & up[j]
                if bool(above) != ('-' not in segment) or bool(below) != ('+' not in segment):
                    break
                if (above | below) & ~(mask | (1 << j)):
                    break
            else:
                visit(w+step, path+[j], mask | (1 << j))
    for i in range(size):
        visit('', [i], 1 << i)
    return counts


def published_bound(w):
    def m(word):
        return max(word[:i].count('-') + word[i:].count('+') for i in range(len(w)+1))
    return 2 + min(m(w), m(w.translate(str.maketrans('+-', '-+'))))


def main():
    assert __debug__
    total = 0
    tables = [ambient(n, 7) for n in range(2, 9)]
    losses = Counter()
    for length in range(8):
        freq = Counter()
        for chars in product('+-', repeat=length):
            w = ''.join(chars)
            dist = histogram(w)
            first = 2+min(dist)
            freq[first] += 1
            if 1 <= length <= 6:
                losses[published_bound(w)-first] += 1
            for n, table in enumerate(tables, 2):
                predicted = sum(c*comb(n+1-m, 3) for m, c in dist.items() if m <= n-2)
                assert table[w] == predicted, (n, w, table[w], predicted)
                total += 1
        print(length+1, 'vertices', dict(sorted(freq.items())))
    assert losses == {0: 98, 1: 26, 2: 2}
    for x, y, z in product(range(1, 11), repeat=3):
        expected = x+z if y <= min(x, z) else max(x, y, z)
        assert min(sum(a) for _, a, _ in codes([x, -y, z])) == expected
    print(total, 'ordered embedding counts and 1000 three-run minima checked.')
    for w in ('+--+', '+--++-', '+++---+++', '+++----+++'):
        print(w, sorted(histogram(w).items()), 'order bound', published_bound(w))


if __name__ == '__main__':
    main()
