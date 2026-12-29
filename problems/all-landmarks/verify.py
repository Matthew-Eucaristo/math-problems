"""Replay the finite parts of the all-landmark construction with Python 3.10+.

Optional argument: print the edge list of a constructed graph at the given order.
No randomness, numerical approximations or downloaded data.
"""
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def graph(order, text):
    g = [set() for _ in range(order)]
    for edge in text.split():
        u, v = (ord(c)-ord('a') for c in edge)
        assert 0 <= u < v < order and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    return g


def load(name):
    out = {}
    for line in (HERE/name).read_text().splitlines():
        n, text = line.split(' ', 1)
        assert int(n) not in out
        out[int(n)] = graph(int(n), text)
    return out


BLOCKS = load('blocks.txt')
DIRECT = load('examples.txt')


def tables():
    for line in (HERE/'templates.txt').read_text().splitlines():
        n, sizes, edges = line.split(' | ')
        sizes = list(map(int, sizes.split()))
        assert int(n) == sum(sizes)
        yield int(n), (sizes, graph(len(sizes) + sum(w > 1 for w in sizes), edges))


TEMPLATES = dict(tables())


def distances(g):
    matrix = []
    for i in range(len(g)):
        seen = {i: 0}
        queue = [i]
        for v in queue:
            for w in g[v]:
                if w not in seen:
                    queue.append(w)
                    seen[w] = seen[v]+1
        assert len(seen) == len(g)
        matrix.append([seen[j] for j in range(len(g))])
    return matrix


def check_seed(g, ports):
    n = len(g)
    if ports:
        # One extra vertex simulates an outside neighbor of every port.
        augmented = [neighbors | ({n} if i < n-1 else set()) for i, neighbors in enumerate(g)]
        augmented.append(set(range(n-1)))
        d = [row[:-1] for row in distances(augmented)[:-1]]
        assert min(d[-1][:-1]) == 1 and max(d[-1]) <= 3
        assert all(max(row[:-1]) <= 2 for row in d[:-1])
        assert len({tuple(sorted(row)) for row in d[:-1]}) == n-1
        assert max(map(len, g)) <= 10
        assert len(g[-1]) in (3, 4)
        assert all(len(x) >= 2 for x in g[:-1])
    else:
        d = distances(g)
        assert len({tuple(sorted(row)) for row in d}) == n
    # Addition of base-(n+1) digits is an exact encoding of a distance histogram.
    coeff = [[(n+1)**v for v in row] for row in d[:n-int(ports)]]
    scores = [0]*len(coeff)
    last = 0
    for j in range(1 << n):
        mask = j ^ (j >> 1)
        if j:
            i = (mask ^ last).bit_length()-1
            delta = 1 if mask & (1 << i) else -1
            for k, terms in enumerate(coeff):
                scores[k] += delta*terms[i]
        assert (len(set(scores)) == len(scores)) == (mask == (1 << n)-1)
        last = mask
    # Recheck directly in ordinary set order for the three small blocks.
    if ports:
        for r in range(n+1):
            for S in combinations(range(n), r):
                fingerprints = {tuple(sorted(row[i] for i in S)) for row in d[:-1]}
                assert (len(fingerprints) == n-1) == (r == n)


def column(index, width):
    step = 1 << index
    bits = ((1 << step)-1) << step
    span = step*2
    while span < width:
        bits |= bits << span
        span *= 2
    return bits


def packed(g):
    """Independent all-subsets test, in batches of at most 2^17 bits."""
    d = distances(g)
    n = len(g)
    assert max(map(max, d)) == 3
    width = 1 << min(n, 17)
    variable = [column(j, width) for j in range(min(n, 17))]
    ones = (1 << width)-1
    # With diameter 3, the counts at 0, 1, 3 determine the count at 2.
    order = sorted(range(n), key=lambda i: (d[i].count(3), d[i].count(1)))
    heads = []
    for i in order:
        heads.append([[j for j in range(n) if d[i][j] == h] for h in (0, 1, 3)])
    lengths = [max(len(x[k]) for x in heads).bit_length() for k in range(3)]
    for start in range(0, 1 << n, width):
        columns = variable + [ones if start & (1 << j) else 0
                              for j in range(len(variable), n)]
        alive = ones
        previous = []
        for row in heads:
            signature = []
            for size, group in zip(lengths, row):
                digits = [0]*size
                for j in group:
                    # Add one to this count just in the columns that select j.
                    carry = columns[j]
                    for k in range(size):
                        digits[k], carry = digits[k] ^ carry, digits[k] & carry
                        if not carry:
                            break
                    assert not carry
                signature.extend(digits)
            for other in previous:
                different = 0
                for x, y in zip(signature, other):
                    different |= x ^ y
                alive &= different
                if not alive:
                    break
            if not alive:
                break
            previous.append(signature)
        # The last bit in the last batch must be the unique success.
        assert alive == ((1 << (width-1)) if start+width == 1 << n else 0)


def edge(g, i, j):
    assert i != j and j not in g[i]
    g[i].add(j)
    g[j].add(i)


def expand(sizes, base):
    g = []
    ports = []
    singles = set()
    for size in sizes:
        start = len(g)
        if size == 1:
            singles.add(start)
            g.append(set())
            ports.append([start])
        else:
            ports.append(range(start, start+size-1))
            g.extend({start+v for v in row} for row in BLOCKS[size])
    # The extra names following the list are the private vertices in order.
    ports.extend([[p[-1]+1] for p in ports if len(p) > 1])
    for i, row in enumerate(base):
        for j in row:
            if i < j:
                for u, v in product(ports[i], ports[j]):
                    edge(g, u, v)
    return g, singles


def check_expansion(sizes, base):
    assert 2 <= len(sizes) <= len(base)
    g, singles = expand(sizes, base)
    d = distances(g)
    assert len({tuple(sorted(row)) for row in d}) == len(g)
    start = 0
    for size in sizes:
        if size > 1:
            block = BLOCKS[size]
            augmented = [v | ({size} if i < size-1 else set()) for i, v in enumerate(block)]
            augmented.append(set(range(size-1)))
            internal = distances(augmented)
            for i in range(size):
                assert d[start+i][start:start+size] == internal[i][:size]
            for j in set(range(len(g)))-set(range(start, start+size)):
                assert len({d[i][j] for i in range(start, start+size-1)}) == 1
        start += size
    # The port lemma forces every nonsingleton block in full. Test the
    # remaining subsets by direct comparison of distance multisets.
    for r in range(1, len(singles)+1):
        for omitted in combinations(singles, r):
            selected = sorted(set(range(len(g)))-set(omitted))
            assert len({tuple(sorted(row[i] for i in selected)) for row in d}) < len(g)
    return 1 << len(singles)


def path(n):
    assert n >= 78
    k = (n-1)//11
    sizes = [11]*k
    extra = n-11*k
    for i in range(k-1, 0, -1):
        x = min(2, extra)
        sizes[i] += x
        extra -= x
    assert extra == 0 and sizes[0] != sizes[-1]
    g = [set() for _ in sizes]
    for i in range(1, k):
        edge(g, i-1, i)
    return sizes, g


def construct(n):
    if n in DIRECT:
        return DIRECT[n]
    if n == 11:
        return BLOCKS[11]
    if n in TEMPLATES:
        return expand(*TEMPLATES[n])[0]
    if n >= 78:
        return expand(*path(n))[0]
    raise ValueError("No certificate for this order in this note")


def check_g2():
    # Decode Allikvere's Table 1 G2 (the third byte is a grave accent).
    code = bytes([74, 63, 96, 67, 82, 74, 87, 122, 78, 108, 95])
    n = code[0]-63
    bits = ''.join(format(j-63, '06b') for j in code[1:])
    g = [set() for _ in range(n)]
    swap = [0, 1, 2, 3, 4, 5, 6, 10, 8, 9, 7]
    for bit, (j, i) in zip(bits, ((j, i) for j in range(n) for i in range(j))):
        if bit == '1':
            edge(g, swap[i], swap[j])
    assert g == BLOCKS[11]
    check_seed(g, False)


def main():
    assert __debug__
    check_g2()
    assert set(DIRECT) == set(range(12, 27)) and set(BLOCKS) == {11, 12, 13}
    for g in BLOCKS.values():
        check_seed(g, True)
    for g in DIRECT.values():
        if len(g) <= 16:
            check_seed(g, False)
        packed(g)
    print('Block orders', sorted(BLOCKS), 'and direct examples', [11]+sorted(DIRECT))
    assert set(TEMPLATES) == set(range(27, 78))
    assert len(TEMPLATES) == len(list(tables()))
    total = sum(check_expansion(*v) for v in TEMPLATES.values())
    assert total == 2294
    print(len(TEMPLATES), 'templates and', total, 'choices including the singletons.')
    for n, diameter in ((11, 3), (30, 4), (47, 5), (57, 6), (68, 7), (78, 8)):
        assert max(map(max, distances(construct(n)))) == diameter
    for n in range(78, 122):
        sizes, base = path(n)
        assert sum(sizes) == n
        check_expansion(sizes, base)
    print('Direct shortest-path tests for orders 78 through 121 passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    if len(sys.argv) > 1:
        g = construct(int(sys.argv[1]))
        for u, row in enumerate(g):
            for v in sorted(row):
                if u < v:
                    print(u, v)
    else:
        main()
