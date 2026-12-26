"""Direct permutation variances and exact color-word averages."""
from fractions import Fraction
from itertools import permutations, product


def variance_data(n, edges, x, y):
    supported = []
    for p in permutations(range(n)):
        if any(i != j and (i, j) not in edges for i, j in enumerate(p)):
            continue
        seen = set()
        cycles = 0
        for i in range(n):
            if i not in seen:
                cycles += 1
                while i not in seen:
                    seen.add(i)
                    i = p[i]
        moved = [(i, j) for i, j in enumerate(p) if i != j]
        fixed = n - len(moved)
        supported.append((moved, fixed, x**cycles * y**fixed))
    z = sum(w for _, _, w in supported)
    fixed_var = (Fraction(sum(f*f*w for _, f, w in supported), z) -
                 Fraction(sum(f*w for _, f, w in supported), z)**2)
    for ranks in permutations(range(n)):
        ex = [(sum(ranks[i] < ranks[j] for i, j in moved), w)
              for moved, _, w in supported]
        var = (Fraction(sum(e*e*w for e, w in ex), z) -
               Fraction(sum(e*w for e, w in ex), z)**2)
        yield ranks, 4*var - fixed_var


def gap(word):
    up = sum(a < b for a, b in zip(word, word[1:] + word[:1]))
    return abs(2*up-len(word))


def bound(k, m):
    best = Fraction(0)
    for word in product(range(k), repeat=m):
        if any(a == b for a, b in zip(word, word[1:] + word[:1])):
            continue
        if any(color > 1 + max(word[:i], default=-1) for i, color in enumerate(word)):
            continue
        distinct = max(word) + 1
        vals = [gap(tuple(pi[x] for x in word))**2 for pi in permutations(range(distinct))]
        best = max(best, Fraction(sum(vals), len(vals)))
    return best


def check():
    cactus = [(0, 1, 2, 3), (0, 4, 5, 6)]
    edges = {(u, v) for c in cactus for u, v in zip(c, c[1:] + c[:1])}
    edges |= {(v, u) for u, v in edges}
    for x, y in [(1, 1), (2, 3)]:
        scores = list(variance_data(7, edges, x, y))
        least, greatest = min(v for _, v in scores), max(v for _, v in scores)
        for ranks, v in scores:
            gaps = [gap(tuple(ranks[i] for i in c)) for c in cactus]
            assert (v == least) == (gaps == [0, 0])
            assert (v == greatest) == (gaps == [2, 2])
        print(f'7-vertex cactus, x={x}, y={y}, {len(scores)} orders: q in [{least}, {greatest}]')
    complete = set(permutations(range(5), 2))
    assert {v for _, v in variance_data(5, complete, 1, 1)} == {1}
    for k in (3, 4, 5):
        values = [bound(k, m) for m in (3, 4, 5)]
        total = sum(v/m for m, v in enumerate(values, start=3))
        assert total == {3: Fraction(8, 15), 4: Fraction(13, 15), 5: 1}[k]
        print(f'K5 color bound for k={k}: {total}')


if __name__ == '__main__':
    check()
