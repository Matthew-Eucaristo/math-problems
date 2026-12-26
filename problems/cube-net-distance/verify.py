"""Cube nets by exhaustive growth and folding. See lower.py for distance two."""

from functools import lru_cache
from itertools import product

BOARD = set(product(range(12), repeat=2))
PICTURE = """\
.A............
.AAAACCCEEEGG.
.AICCCEEEGGGK.
.IIIIMMMOGKKK.
.IQMMMOOOKKSS.
.QQQQOOUUSSSW.
.Q.XXUUUVSWWW.
.XXXTUVVVWW.R.
.XTTTVVPPRRRR.
.TTLLPPPNNNRJ.
.LLLHPNNNJJJJ.
.LHHHFFFDDDJB.
.HHFFFDDDBBBB.
............B."""


def steps(t, n, e):
    return ((1, 0, -e, n, t), (-1, 0, e, n, -t), (0, 1, -n, t, e), (0, -1, n, -t, e))


def normalize(cells):
    i, j = min(cells)
    return tuple(sorted((x - i, y - j) for x, y in cells))


def folds(cells):
    start = min(cells)
    labels = {start: (1, 2, 3)}
    stack = [start]
    while stack:
        x, y = stack.pop()
        for i, j, *faces in steps(*labels[x, y]):
            v = x + i, y + j
            if v not in cells:
                continue
            if v not in labels:
                labels[v] = tuple(faces)
                stack.append(v)
            elif labels[v] != tuple(faces):
                return False
    return len({f[0] for f in labels.values()}) == 6


def shapes():
    pool = {((0, 0),)}
    for _ in range(5):
        pool = {
            normalize((*a, (x + i, y + j)))
            for a in pool
            for x, y in a
            for i, j, *_ in steps(1, 2, 3)
            if (x + i, y + j) not in a
        }
    assert len(pool) == 216
    nets = sorted(a for a in pool if folds(a))
    assert len(nets) == 64
    return nets


def placements():
    nets = shapes()
    for i in range(-1, 13):
        for j in range(-1, 13):
            for a in nets:
                yield {(x + i, y + j) for x, y in a}


def picture():
    pieces = {}
    for i, row in enumerate(PICTURE.splitlines(), -1):
        assert len(row) == 14
        for j, c in enumerate(row, -1):
            if c != ".":
                pieces.setdefault(c, set()).add((i, j))
    assert len(pieces) == 24
    nets = shapes()
    assert all(normalize(a) in nets for a in pieces.values())
    cells = set.union(*pieces.values())
    assert len(cells) == 144 and len(BOARD ^ cells) == 4
    print("Missing", sorted(BOARD - cells), "exterior", sorted(cells - BOARD))


def perfect():
    choices = [[] for _ in BOARD]
    for p in placements():
        if p <= BOARD:
            m = sum(1 << (12 * x + y) for x, y in p)
            choices[(m & -m).bit_length() - 1].append(m)

    @lru_cache(None)
    def fits(free):
        if not free:
            return True
        first = (free & -free).bit_length() - 1
        return any(fits(free - m) for m in choices[first] if m & free == m)

    assert not fits((1 << 144) - 1)
    print("No perfect cover.", fits.cache_info())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    picture()
    perfect()
