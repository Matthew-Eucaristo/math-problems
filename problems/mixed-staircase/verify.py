"""Construct the examples, audit the counting margins and test actual permutations."""

import argparse
from itertools import combinations


def blocks(k, m=None):
    if k < 3:
        raise ValueError("Choose k >= 3")
    # A cell (i,b) is row i in column b. Column zero is bulk.
    sizes = {}
    tail = 0
    for i in range(k, 0, -1):
        q = tail + 1
        for b in range(1 - i, 0):
            sizes[i, b] = q
        sizes[i, 1] = 1
        sizes[i, 2] = q
        if i < k:
            sizes[i, 3] = q
        tail += 1 + (i + int(i < k)) * q
    if m is None:
        m = tail + 1
    if m <= tail:
        raise ValueError(f"Construction needs m >= {tail + 1}")
    for i in range(1, k + 1):
        sizes[i, 0] = m - sum(v for (j, b), v in sizes.items() if i == j)
    return m, sizes


def orders(sizes):
    def order(parity):
        # Read a pair of columns row by row, left before right.
        cells = []
        for left in range(min(b for _, b in sizes) - 1, 4):
            if left % 2 == parity:
                cells.extend(sorted((i, b) for i, b in sizes if b in (left, left + 1)))
        assert len(cells) == len(sizes) == len(set(cells))
        return cells

    return order(0), order(1)


def expand(sizes):
    pos, val = orders(sizes)
    starts = {}
    first = 1
    for u in val:
        starts[u] = first
        first += sizes[u]
    return [(starts[u] + i, u) for u in pos for i in range(sizes[u])]


def check(k, extra=0):
    m, sizes = blocks(k)
    if extra:
        m, sizes = blocks(k, m + extra)
    assert min(sizes.values()) > 0 and sum(sizes.values()) == k * m
    assert sum(n for (_, b), n in sizes.items() if b) < m
    for i in range(1, k + 1):
        assert sum(v for (j, _), v in sizes.items() if i == j) == m
        out = sum(v for (j, b), v in sizes.items() if b and j > i)
        for b in [*range(1 - i, 0), 2] + ([3] if i < k else []):
            assert sizes[i, b] > out

    pos, val = orders(sizes)
    rank = {u: i for i, u in enumerate(val)}
    graph = {u: set() for u in pos}
    for u, v in combinations(pos, 2):
        (i, b), (j, c) = sorted((u, v), key=lambda z: z[1])
        edge = rank[u] > rank[v]
        assert edge == (c == b + 1 and i > j)
        if edge:
            assert i != j and b % 2 != c % 2
            graph[u].add(v)
            graph[v].add(u)
    seen = set()
    todo = [pos[0]]
    while todo:
        u = todo.pop()
        if u not in seen:
            seen.add(u)
            todo.extend(graph[u] - seen)
    assert len(seen) == len(pos) and all(graph.values())

    if k <= 5:
        entries = expand(sizes)
        assert sorted(v for v, _ in entries) == list(range(1, k * m + 1))
        for i in range(1, k + 1):
            chain = [v for v, (row, _) in entries if row == i]
            assert chain == sorted(chain) and len(chain) == m
        for side in [0, 1]:
            chain = [v for v, (_, b) in entries if b % 2 == side]
            assert chain == sorted(chain)
        if k <= 4:
            for (v, (i, b)), (w, (j, c)) in combinations(entries, 2):
                assert (v > w) == (abs(b - c) == 1 and (i - j) * (b - c) < 0)
    return m


def main():
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--emit", type=int, metavar="K", help="print the permutation for K rows"
    )
    parser.add_argument("--length", type=int, metavar="M", help="length per row")
    args = parser.parse_args()
    if args.emit is not None:
        m, sizes = blocks(args.emit, args.length)
        if m * args.emit > 1000000:
            parser.error(
                "Too large to print. Use blocks(k,m) for a compact representation."
            )
        print(" ".join(str(v) for v, _ in expand(sizes)))
        return
    if args.length is not None:
        parser.error("--length requires --emit")
    for k in range(3, 26):
        m = check(k)
        assert check(k, 17) == m + 17
        assert m <= (k + 3) ** k
        if k <= 6:
            print(f"k={k}, threshold {m}, total {k * m}")
    print("Checked 46 block constructions and six expanded permutations.")


if __name__ == "__main__":
    main()
