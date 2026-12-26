"""Direct enumeration, independent row formula and a binary-rank test."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


def system(n, blocks):
    pairs = Counter(p for b in blocks for p in combinations(sorted(b), 2))
    assert pairs == Counter(combinations(range(n), 2))
    return blocks


def direct(n, blocks):
    last = [[] for _ in range(n)]
    for a, b, c in map(sorted, system(n, blocks)):
        last[c].append((a, b))
    f = []
    counts = Counter()

    def visit(k):
        i = len(f)
        if i == n:
            counts[k] += 1
            return
        for u in range(k + 1):
            if all(len({f[a], f[b], u}) == 2 for a, b in last[i]):
                f.append(u)
                visit(max(k, u + 1))
                f.pop()
    visit(0)
    return counts


def lift(n, blocks, mask):
    out = [(0, 2*i+1, 2*i+2) for i in range(n)]
    for r, block in enumerate(blocks):
        for u, v in product(range(2), repeat=2):
            bits = (u, v, u ^ v ^ (mask >> r & 1))
            out.append(tuple(1 + 2*x + t for x, t in zip(block, bits)))
    return system(2*n+1, out)


def binary_rank(blocks):
    pivots = {}
    for block in blocks:
        row = sum(1 << i for i in block)
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


@lru_cache(None)
def stirling(n, s):
    if not n:
        return int(s == 0)
    if not s:
        return 0
    return s * stirling(n-1, s) + stirling(n-1, s-1)


def count_partitions(active, pairs, triples):
    def join(state, i, j):
        return tuple(state[i] if t == state[j] else t for t in state)

    def expand(state, rest, weight):
        if not rest:
            c = len({state[i] for i in active})
            for s in range(c+1):
                result[s] += weight * stirling(c, s)
            return
        i, j, k = rest[0]
        if len({state[i], state[j], state[k]}) < 3:
            # Exactly two equal already, so subtract the all-equal case.
            if len({state[i], state[j], state[k]}) == 2:
                expand(state, rest[1:], weight)
                expand(join(join(state, i, j), i, k), rest[1:], -weight)
            return
        for a, b in combinations((i, j, k), 2):
            expand(join(state, a, b), rest[1:], weight)
        expand(join(join(state, i, j), i, k), rest[1:], -3*weight)

    result = Counter()
    state = tuple(range(3))
    for i, j in pairs:
        state = join(state, i, j)
    expand(state, list(triples), 1)
    return +result


def row_formula():
    # Order-three factors, their loops have elements 0,1,2,3 with product XOR.
    result = Counter()
    for unique in range(1, 4):
        axis = {i: int(i == unique) for i in range(1, 4)}
        patterns = [r for r in product((0, 1, -1), repeat=4)
                    if all(len({r[i], r[j], axis[i ^ j]}) == 2
                           for i, j in combinations(range(4), 2))]
        for rows in product(patterns, repeat=3):
            active = {i for i, r in enumerate(rows) if -1 in r}
            pairs, triples = set(), set()
            for i, j in product(range(4), repeat=2):
                vals = rows[0][i], rows[1][j], rows[2][i ^ j]
                stars = tuple(k for k, t in enumerate(vals) if t == -1)
                if len(stars) <= 1 and len(set(vals)) != 2:
                    break
                if len(stars) == 2:
                    pairs.add(stars)
                if len(stars) == 3:
                    triples.add(stars)
            else:
                for s, count in count_partitions(active, pairs, triples).items():
                    result[2+s] += count
    return result


def main():
    line = [(0, 1, 2)]
    for bit in (0, 1):
        assert direct(7, lift(3, line, bit)) == {3: 21}
    fano = lift(3, line, 0)
    counts = Counter()
    for mask in range(128):
        spectrum = direct(15, lift(7, fano, mask))
        assert set(spectrum) == {4}
        counts[spectrum[4]] += 1
    print("Fano lifts by number of four-color partitions:", sorted(counts.items()))
    product_blocks = [(i-1, j-1, k-1) for i, j, k in combinations(range(1, 16), 3)
                      if i ^ j == k]
    exact = direct(15, product_blocks)
    assert row_formula() == exact == {4: 315}
    print("Triple times triple, partitions by palette size:", dict(exact))
    plane = system(9, [t for t in combinations(range(9), 3)
                       if sum(t) % 3 == sum(i//3 for i in t) % 3 == 0])
    assert plane[0] == (0, 1, 2)
    twisted = lift(9, plane, 1)
    f = [3] + [int(x % 3 != 0) + int(x//3 != 0) for x in range(9) for _ in range(2)]
    assert all(len({f[i] for i in t}) == 2 for t in twisted)
    assert binary_rank(twisted) == 19
    print("Twisted affine plane: 57 triples, four colors, binary rank 19")
    print("Direct partitions for the base and lift:", dict(direct(9, plane)),
          dict(direct(19, twisted)))


if __name__ == "__main__":
    main()
