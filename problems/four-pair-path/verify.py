"""Test the parity obstruction without any graph coloring search."""
from itertools import combinations, product
from operator import xor
from functools import reduce


def span(vectors):
    result = {0}
    for v in vectors:
        result |= {u ^ v for u in result}
    return frozenset(result)


def allowed(blocks):
    # Exactly the sums on intervals ending at the current block.
    tails = set()
    for space in blocks:
        tails = {x ^ y for x in tails | {0} for y in space if y}
        if 0 in tails:
            return False
    return True


def enumerate_spaces(m, d):
    # Adjacent spaces intersect trivially. After a change of basis
    # the first two must be the first two coordinate blocks.
    units = [1 << i for i in range(d)]
    a, b = span(units[:m]), span(units[m:2*m])
    spaces = {span(v) for v in combinations(range(1, 1 << d), m)}
    spaces = [s for s in spaces if len(s) == 2**m]
    valid = 0
    for c, e in product(spaces, repeat=2):
        if allowed([a, b, c, e]):
            valid += 1
            assert max(len(span(a | b | c)), len(span(b | c | e))) == 2**(3*m)
    assert (valid == 0) == (d < 3*m)
    print(f'm={m}, d={d}, {len(spaces)**2} normalized tuples, {valid} survive')


def witness(m):
    # For independent fibers the levels 0,1,0,2,0,1,0,3 use 1+3m colors.
    blocks = [tuple((1, 1 << (level*m+j+1)) for j in range(m))
              for level in (0, 1, 0, 2)]
    spaces = [span(a ^ b for a, b in pairs) for pairs in blocks]
    assert all(len(s) == 1 << m for s in spaces)
    assert allowed(spaces)
    # Realize every interval of nonempty subsets as an actual simple path.
    count = 0
    for start in range(4):
        for end in range(start+1, 5):
            for choices in product(range(1, 1 << m), repeat=end-start):
                path = [(2*i+side, j, blocks[i][j][side])
                        for i, bits in enumerate(choices, start)
                        for j in range(m) if bits >> j & 1 for side in (0, 1)]
                assert len(set(path)) == len(path)
                assert all(abs(x[0]-y[0]) == 1 for x, y in zip(path, path[1:]))
                assert reduce(xor, (v[2] for v in path))
                count += 1
    print(f'm={m}, {count} matched paths checked')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    for sizes in [(1, 2), (1, 3), (2, 4), (2, 5), (2, 6)]:
        enumerate_spaces(*sizes)
    for size in range(1, 5):
        witness(size)
