"""Tag table for the bounded-list reduction and finite sparse-grid examples.

The demo writes bits in selected tape columns. Which bits a fixed universal
enumerator eventually sets is not computed here.
"""
from functools import lru_cache
from itertools import product

A, B, C, D = 1, 2, 3, 4
# '*' admits any digit, 'p' the pair {A,B}, 'm' the last digit.
TESTS = (("p", "*"), ("*", "p"), ("p", "p"),
         (0, "p"), ("m", "p"), ("p", 0), ("p", "m"),
         (A, "p"), (B, "p"), ("p", A), ("p", B), (A, B))
COUNT = 1 << len(TESTS)
ALL = COUNT-1
V, H, BOTH, LEFT, RIGHT, BOTTOM, TOP, FIRST_X, LAST_X, FIRST_Y, LAST_Y, GUIDE = (
    1 << j for j in range(len(TESTS)))


def admitted(s, x, size):
    return (s == "*" or (s == "p" and x in (A, B)) or
            (s == "m" and x == size-1) or x == s)


@lru_cache(maxsize=32768)
def update(x, y, tag, size):
    if (x, y) == (C, C):
        return ALL
    return tag & sum(1 << j for j, (s, t) in enumerate(TESTS)
                     if admitted(s, x, size) and admitted(t, y, size))


def target(x, y, parent_tag):
    return x == B and y == D and bool(parent_tag & GUIDE)


def sparse(index, r, size):
    """Physical coordinate of one index in an ordered set of 2^r active lines."""
    assert 0 <= index < 2**r
    return sum((A+(index >> j & 1))*size**j for j in range(r))


def tag_at(x, y, height, size, tag=0):
    for j in reversed(range(height)):
        z = size**j
        tag = update(x//z % size, y//z % size, tag, size)
    return tag


def levels(x, y, height, size):
    """Direct interpretation of the address. None means no such line."""
    v = h = None
    for j in range(height):
        z = size**j
        if (x//z % size, y//z % size) != (C, C):
            continue
        if all(x//size**k % size in (A, B) for k in range(j)):
            assert v is None
            v = j
        if all(y//size**k % size in (A, B) for k in range(j)):
            assert h is None
            h = j
    return v, h


def readout(n, r, size):
    """A rank-n target inside the square triggered at rank r."""
    assert 0 <= n < r
    u = 2**n
    x = sparse(u, r, size)
    # Replace its n low digits by zero. Fix y above the top active row.
    x -= x % size**n
    y = sum(B*size**j for j in range(n+1, r)) + D*size**n
    q = C*size**r
    return q+x, q+y


def example_track(n, r, size, programs):
    """Read the top data of one grid at every arriving column of a target."""
    x, y = readout(n, r, size)
    above = tag_at(x//size**(n+1), y//size**(n+1), r-n, size)
    assert target(x//size**n % size, y//size**n % size, above)
    assert y-C*size**r > sparse(2**r-1, r, size)
    ones = {2**j for j in programs}
    outputs = []
    for off in range(2**n):
        p = x+sparse(off, n, size)
        assert p == C*size**r+sparse(2**n+off, r, size)
        for t in {y, y+size**n-1}:
            assert levels(p, t, r+1, size) == (r, None)
        outputs.append(int(2**n+off in ones))
    return outputs


if __name__ == "__main__":
    for r, n in product(range(1, 9), range(8)):
        if n < r:
            bits = example_track(n, r, 3125, {0, 2, 5, 7})
            print(n, r, bits[0], sum(bits[1:]))
