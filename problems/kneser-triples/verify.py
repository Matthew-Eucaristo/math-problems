"""Independent small-case checks of the triple classification. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def maximal_intersecting(triples):
    """Bron–Kerbosch on the graph in which distinct *intersecting* triples are adjacent."""
    adj = [sum(1 << j for j, y in enumerate(triples) if x != y and x & y)
           for x in triples]

    def enumerate_cliques(current, possible, excluded):
        if not possible:
            if not excluded:
                yield current
            return
        pivot = max(bits(possible | excluded), key=lambda i: (adj[i] & possible).bit_count())
        for i in bits(possible & ~adj[pivot]):
            bit = 1 << i
            yield from enumerate_cliques(current | bit, possible & adj[i], excluded & adj[i])
            possible ^= bit
            excluded |= bit
    yield from enumerate_cliques(0, (1 << len(triples))-1, 0)


def family(points):
    return [sum(1 << p for p in t) for t in combinations(range(points), 3)]


def incidences(mask, triples, n):
    return tuple(sorted(sum((triples[i] >> p) & 1 for i in bits(mask)) for p in range(n)))


def core():
    triples = family(7)
    all_sets = (1 << 35)-1
    maximal = list(maximal_intersecting(triples))
    optimal, next_size = set(), set()
    pairs = 0
    # Sort by size. A smaller partner cannot improve a union of size < 25.
    maximal.sort(key=int.bit_count, reverse=True)
    assert len(maximal) == len(set(maximal)) == 6127
    assert maximal[0].bit_count() == 15
    for i, u in enumerate(maximal):
        if 2*u.bit_count() < 25:
            break
        for v in maximal[i+1:]:
            if u.bit_count() + v.bit_count() < 25:
                break
            pairs += 1
            left = all_sets ^ (u | v)
            assert left.bit_count() >= 9
            if left.bit_count() == 9:
                optimal.add(left)
            elif left.bit_count() == 10:
                next_size.add(left)
    assert Counter(incidences(m, triples, 7) for m in optimal) == {
        (0, 3, 3, 3, 6, 6, 6): 140, (3, 3, 3, 3, 3, 3, 9): 70}
    extendible = {h | (1 << i) for h in optimal for i in bits(all_sets ^ h)}
    assert len(extendible) == 5460
    locked = next_size - extendible
    signatures = Counter(incidences(m, triples, 7) for m in locked)
    assert {s: c for s, c in signatures.items() if s[0]} == {
        (1, 1, 4, 6, 6, 6, 6): 630, (1, 2, 5, 5, 5, 5, 7): 1260,
        (2, 2, 4, 4, 5, 5, 8): 1260}
    support = Counter()
    for s, c in signatures.items():
        support[7 - s.count(0)] += c
    assert support == {5: 21, 6: 7*978, 7: 3150}
    assert len(locked | extendible) == 15477
    print('n=7, maximal classes', len(maximal), 'candidate pairs', pairs)
    print('Maximum', len(optimal), 'one below', len(locked | extendible),
          'locked by support', dict(sorted(support.items())))


def templates(n):
    """Generate every labelled nonstar allowed by the size test in the note."""
    triples = family(n)
    ijk = {t: 1 << i for i,t in enumerate(triples)}
    vertices = set(range(n))

    def single(x, y, z):
        return ijk[(1 << x) | (1 << y) | (1 << z)]

    def pair(x, y):
        return sum(single(x, y, z) for z in vertices - {x,y})

    for a, b, c in combinations(range(n), 3):
        yield 'B', pair(a,b) | pair(a,c) | pair(b,c)
        for x in vertices - {a,b,c}:
            yield 'A', pair(x,a) | pair(x,b) | pair(x,c) | single(a,b,c)
    if n == 8:
        for x in range(n):
            for y, z in combinations(vertices - {x}, 2):
                for v, w in combinations(vertices - {x,y,z}, 2):
                    yield 'C', (pair(x,y) | pair(x,z) | single(x,v,w)
                                | single(y,z,v) | single(y,z,w))


def no_star(n):
    """Try to reach at least C(n,3)-10, fixing only the first class by symmetry."""
    r = n-5
    max_size = 3*n-8
    target = comb(n,3)-10
    masks = []
    first = {}
    for name, t in templates(n):
        first.setdefault(name, t)
        assert t.bit_count() == (2*n-2 if name == 'C' else max_size)
        masks.append(t)
    assert len(masks) == len(set(masks))
    states = Counter()

    def visit(mask, start, left):
        states[left] += 1
        assert left > 0, 'found near-maximum formed solely of nonstars'
        need = target - (left-1)*max_size
        for i in range(start, len(masks)):
            union = mask | masks[i]
            if union.bit_count() >= need:
                visit(union, i+1, left-1)

    for t in first.values():
        visit(t, 0, r-1)
    print('n=', n, 'templates', len(masks), 'partial unions', sum(states.values()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    core()
    for n in (8,9,10):
        no_star(n)
