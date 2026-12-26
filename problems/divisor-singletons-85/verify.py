"""Reconstruct all endpoint lists, play a decision tree and audit local bounds."""
from collections import Counter
from functools import cache
from itertools import product


def lists():
    # The signs force one closure at positions 7 through 99. The remaining
    # three pairs close at a, b and 100, with closure before the next opening.
    for b in range(5, 101):
        for a in range(3, b + 1):
            end = [0] * 100
            stack = []
            for j in range(1, 101):
                count = (7 <= j <= 99) + 2 * ((a == j) + (b == j) + (j == 100))
                for _ in range(count):
                    end[stack.pop()] = j
                if j != 100:
                    stack.append(j)
            assert not stack and all(end[i] == i + 1 for i in range(6, 100))
            yield tuple(end[1:])


def response(e, colors):
    return tuple(int(colors[i] != colors[j]) for i, j in enumerate(e, 1))


def probe(rows, cols):
    # The first two argument sets encode t, the last two v.
    colors = [4, 0, 3, 0, 1, 2] + [4] * 95
    used = set()
    for group, color in zip((*rows, *cols), (1, 2, 3, 0)):
        for p in group:
            assert p >= 6 and p not in used
            colors[p] = color
            used.add(p)
    return colors


def index(pair):
    return {(0, 1): 0, (1, 0): 1, (1, 1): 2}[pair]


def play(e):
    first = [0] * 101
    first[5] = 1
    u = response(e, first)
    if u[1]:
        return None
    if u[0]:
        return (u,)  # B
    if u[2]:  # A and F, the shared t occurs at 2 and 5
        second = probe(((6, 7, 8), (9, 10, 11)), ((), ()))
        second[2] = 1
        v = response(e, second)
        if not v[0]:
            return u, v  # A
        i = index((v[1], v[4]))
        third = probe(((6 + 3*i,), (7 + 3*i,)), ((), ()))
        third[2] = 1
    else:  # D and H
        second = probe(((6, 7, 8), (9, 10, 11)), ((14, 94, 95), (96, 97, 98)))
        v = response(e, second)
        i = index(v[3:5])
        j = index(v[1:3]) if v[0] else 0  # D needs only i
        a = 94 if i == j == 2 else 6 + 3*i
        b = (94, 97, 99)[j]
        third = probe(((a,), (a+1,)), ((b,), (b+1,)))
    return u, v, response(e, third)


def cut_check():
    # 0, 1 or at least 2 occurrences determine the local collision test.
    # Counts through 4 per group suffice to retain the total capped at 4.
    best = [[0] * 5 for _ in range(5)]
    for a in product(range(5), repeat=3):
        for b in product(range(5), repeat=3):
            x, y = min(4, sum(a)), min(4, sum(b))
            usable = sum(i + j > 0 and i * j <= 1 for i in a for j in b)
            best[x][y] = max(best[x][y], usable)
    assert best == [[0, 3, 6, 9, 9], [3, 5, 7, 9, 8],
                    [6, 7, 8, 9, 7], [9, 9, 9, 9, 6], [9, 8, 7, 6, 6]]


@cache
def partitions(n):
    """Unlabelled partitions into at most three sets in first-use order."""
    if n == 0:
        return ((),)
    return tuple(prefix + (v,) for prefix in partitions(n - 1)
                 for v in range(min(3, max(prefix, default=-1) + 2)))


@cache
def final_bound(degrees):
    # Nonempty row neighborhoods are nested suffixes. Reverse the column
    # order and drop isolated rows and columns before coloring.
    if not degrees:
        return 0
    columns = degrees[0]
    edges = tuple((i, j) for i, degree in enumerate(degrees) for j in range(degree))
    best = 0
    for a in partitions(len(degrees)):
        for b in partitions(columns):
            cells = [0] * 9
            for i, j in edges:
                cells[a[i] * 3 + b[j]] += 1
            best = max(best, cells.count(1))
    assert best <= 6 + degrees.count(3)
    column_degrees = [sum(x > j for x in degrees) for j in range(columns)]
    assert best <= 6 + column_degrees.count(3)
    if best == 9:
        assert degrees == (3, 3, 3)
    return best


def small_boards():
    # Actual probe-two colors may be common, private to one side,
    # or outside both pairs. The extra last column is position 4.
    patterns = (
        (((0, 0), (1, 1), (2, 2)), (0, 1)),
        (((0, 0), (1, 1), (2, 2), (2, 1)), (0, 1)),
        (((0, 2), (1, 2), (2, 0), (2, 1), (2, 2)), (2,)),
    )
    count = 0
    for pattern, (choices, sentinels) in enumerate(patterns):
        for word in product(choices, repeat=6):
            rows = [[p for p, (a, _) in enumerate(word) if a == i] for i in range(3)]
            for sentinel in sentinels:
                cols = [[p for p, (_, b) in enumerate(word) if b == j]
                        + ([6] if j == sentinel else []) for j in range(3)]
                bounds = []
                for r in rows:
                    line = []
                    for c in cols:
                        shape = tuple(sum(v >= t for v in c) for t in r)
                        line.append(final_bound(tuple(d for d in shape if d)))
                    bounds.append(line)
                if pattern == 2:
                    assert bounds[0][2] + bounds[1][2] <= 13
                    assert bounds[2][0] + bounds[2][1] <= 13
                else:
                    for i in range(3):
                        assert bounds[i][i] <= 7
                        for j in range(i):
                            assert (bounds[i][i] + bounds[j][j] +
                                    bounds[i][j] + bounds[j][i]) <= 31
                count += 1
    print(f"Checked {count:,} small label assignments with unrestricted final partitions.")


if __name__ == "__main__":
    small_boards()
    cut_check()
    tree = set(lists())
    assert len(tree) == 4848
    counts = Counter(map(play, tree))
    assert counts.pop(None) == 1
    assert sum(counts.values()) == 4847
    singles = Counter(record[0][:5] for record, count in counts.items() if count == 1)
    assert singles == {(1, 0, 0, 1, 1): 1, (0, 0, 1, 1, 1): 9, (0, 0, 0, 0, 1): 75}
    print(f"Checked {sum(counts.values()):,} lists, {len(counts)} records, "
          f"{sum(singles.values())} singletons. Largest group {max(counts.values()):,}.")
