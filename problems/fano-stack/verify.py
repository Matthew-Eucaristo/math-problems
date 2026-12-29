"""Construct an optimal 7 by 7 by 42 grid."""
from itertools import combinations, product
import sys


def layers():
    for flip, multiplier, offset in product((0, 1), (1, 2, 4), range(7)):
        grid = [[flip]*7 for _ in range(7)]
        for i in range(7):
            for shift in (0, 1, 3):
                col = (multiplier*(i+shift)+offset) % 7
                grid[i][col] ^= 1
        yield grid


def check(stack):
    assert len(stack) == 42
    pairs = list(combinations(range(7), 2))
    for rows, cols in product(pairs, repeat=2):
        marks = []
        for layer in stack:
            corners = {layer[r][c] for r in rows for c in cols}
            if len(corners) == 1:
                marks.append(corners.pop())
        assert sorted(marks) == [0, 1]
    boxes = 0
    for i, j in combinations(range(42), 2):
        for r, s in pairs:
            for u, v in pairs:
                zeros_or_ones = sum(stack[k][x][y] for k in (i, j)
                                    for x in (r, s) for y in (u, v))
                assert 0 < zeros_or_ones < 8
                boxes += 1
    assert boxes == 379701
    print(f"{len(stack)} layers, 882 colored rectangles, {boxes} boxes checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    result = list(layers())
    check(result)
    if "--print-grid" in sys.argv:
        for grid in result:
            print()
            for row in grid:
                print("".join(map(str, row)))
