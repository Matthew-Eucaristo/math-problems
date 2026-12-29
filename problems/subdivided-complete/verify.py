"""Exact vertex spectrum for the once-subdivided complete graph, n >= 3.
Run with python3 -IB verify.py. No nonstandard packages are needed.
"""
from itertools import combinations, product
from math import comb


def feasible_sizes(n):
    # Two degree lists, each strictly increasing, entries in 0,...,n-2.
    for i in range(n//2 + 1):
        j = n-i
        if i*j <= 2*(2*n-3) and comb(j, 2) <= 2*(2*n-5):
            yield i, j


def at_most_twice(sums):
    seen, twice = set(), set()
    for s in sums:
        if s in twice:
            return False
        if s in seen:
            twice.add(s)
        seen.add(s)
    return True


def lists(n, length):
    for block in combinations(range(n-1), length):
        if at_most_twice(x+y for x, y in combinations(block, 2)):
            yield block


def candidates(n):
    for i, j in feasible_sizes(n):
        right = list(lists(n, j))
        if not right:
            continue
        for left in lists(n, i):
            for other in right:
                if i == j and left > other:
                    continue
                degrees = left+other
                if sum(degrees) % 2:
                    continue
                if not at_most_twice(x+y for x in left for y in other):
                    continue
                d = sorted(degrees, reverse=True)
                if any(sum(d[:k]) > k*(k-1)+sum(min(x, k) for x in d[k:])
                       for k in range(1, n+1)):
                    continue
                yield (1,)*i + (0,)*j, degrees


def realizations(flags, degrees):
    """Try every simple graph on these labelled vertices, constrained by degrees.
    Charge a pair when its first endpoint is removed from the active set.
    """
    n = len(flags)

    def branch(vertices, remaining, labels, edges):
        if not vertices:
            yield edges
            return
        if any(not 0 <= remaining[i] < len(vertices) for i in vertices):
            return
        i = max(vertices, key=lambda v: remaining[v])
        others = tuple(v for v in vertices if v != i)
        for neighbors in combinations(others, remaining[i]):
            new = {(flags[i]+flags[j], degrees[i]+degrees[j], j in neighbors)
                   for j in others}
            if len(new) != len(others) or new & labels:
                continue
            left = list(remaining)
            for j in neighbors:
                left[j] -= 1
            chosen = {tuple(sorted((i, j))) for j in neighbors}
            yield from branch(others, left, labels | new, edges | chosen)

    yield from branch(tuple(range(n)), degrees, set(), set())


def metric(n):
    """Build the subdivision and compute all distances directly by BFS."""
    pairs = list(combinations(range(n), 2))
    g = [[] for _ in range(n+len(pairs))]
    for w, pair in enumerate(pairs, n):
        for i in pair:
            g[i].append(w)
            g[w].append(i)
    vertex = []
    for i in range(len(g)):
        queue = [i]
        d = [-1]*len(g)
        d[i] = 0
        for u in queue:
            for v in g[u]:
                if d[v] == -1:
                    queue.append(v)
                    d[v] = d[u]+1
        assert min(d) == 0
        vertex.append(d)
    edge = []
    for w, pair in enumerate(pairs, n):
        for i in pair:
            edge.append([min(x, y) for x, y in zip(vertex[i], vertex[w])])
    return pairs, vertex, edge


def check(n):
    pairs, vertices, _ = metric(n)
    counts = [0, 0]
    result = set()
    for flags, degrees in candidates(n):
        counts[0] += 1
        for edges in realizations(flags, degrees):
            counts[1] += 1
            assert tuple(sum(v in e for e in edges) for v in range(n)) == degrees
            for flip_a, flip_b in product((0, 1), repeat=2):
                chosen = [i for i in range(n) if flags[i] ^ flip_a]
                chosen += [j for j, pair in enumerate(pairs, n) if (pair in edges) ^ flip_b]
                if len({tuple(sorted(row[i] for i in chosen)) for row in vertices}) == len(vertices):
                    result.add(len(chosen))
    return (*counts, sorted(result))


def direct(rows):
    """Independent exhaustive check. Bit s records the outcome on sensor set s."""
    n = len(rows[0])
    width = 1 << n
    full = (1 << width)-1
    variables = []
    for j in range(n):
        step = 1 << j
        # 0^step,1^step,0^step,1^step,... read from low bits to high.
        variables.append((full // ((1 << step)+1)) << step)
    # Encode each count in binary, independently at every bit position.
    surviving = full
    previous = []
    D = max(map(max, rows))
    for row in rows:
        binary = []
        for distance in range(D):  # the last count is forced by the subset size
            digits = [0]*n.bit_length()
            for var, value in zip(variables, row):
                if value == distance:
                    for k in range(len(digits)):
                        digits[k], var = digits[k] ^ var, digits[k] & var
                        if not var:
                            break
                    assert var == 0
            binary.extend(digits)
        for other in previous:
            different = 0
            for x, y in zip(binary, other):
                different |= x ^ y
            surviving &= different
        previous.append(binary)
    spectrum = set()
    while surviving:
        bit = surviving & -surviving
        spectrum.add((bit.bit_length()-1).bit_count())
        surviving -= bit
    return sorted(spectrum)


def edge_witness(n):
    """Inspect the two colliding edge multisets after normalization."""
    pairs, _, rows = metric(n)
    chosen = [i for i in range(n) if 2*i >= n]
    chosen += [w for w, (i, j) in enumerate(pairs, n) if i+j >= n]

    def distances(i, j):
        pos = pairs.index(tuple(sorted((i, j))))
        return sorted(rows[2*pos + int(i > j)][k] for k in chosen)

    j = 0 if n < 5 else (n-1)//2
    assert distances(1, j) == distances(0, j+2)


def main():
    for n in range(16, 24):
        assert not list(feasible_sizes(n))
    assert comb(24, 2) > 6*(2*24-3)
    expected = {3: [3], 4: [3, 5, 7], 6: [9, 10, 11, 12]}
    for n, count in enumerate((1, 4, 8, 23, 47, 46, 9, 1, 0, 0, 0, 0, 0), start=3):
        a, b, spectrum = check(n)
        print(n, a, b, spectrum)
        assert a == count
        assert b == {3: 1, 4: 1, 6: 4}.get(n, 0)
        assert spectrum == expected.get(n, [])
        edge_witness(n)
    for n in range(3, 7):
        _, V, E = metric(n)
        assert direct(V) == expected.get(n, []) and direct(E) == []
        print("Direct vertex and edge check:", n, 1 << len(V), "sensor sets")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    main()
