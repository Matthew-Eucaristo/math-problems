"""A 5 by 7 by 52 coloring. No search or packages required."""
from itertools import combinations, product
from pathlib import Path

# Bit i of entry j is the color of cell (i,j), numbering from zero.
SEEDS = (
    (7, 11, 18, 17, 5, 10, 28),
    (6, 9, 11, 7, 18, 17, 28),
    (3, 22, 5, 10, 20, 13, 25),
    (3, 12, 26, 18, 25, 6, 21),
    (12, 18, 11, 28, 17, 7, 22),
    (6, 5, 24, 21, 12, 19, 11),
    (7, 22, 17, 9, 10, 28, 5),
    (11, 17, 22, 24, 6, 21, 13),
    (7, 17, 13, 10, 22, 28, 19),
    (11, 12, 6, 5, 24, 18, 21),
    (5, 13, 22, 17, 28, 10, 11),
    (9, 7, 19, 6, 17, 26, 28),
    (10, 20, 19, 6, 13, 24, 3),
    (7, 12, 25, 10, 18, 22, 17),
)


def expand():
    out = []
    for n, seed in enumerate(SEEDS):
        assert len(seed) == 7 and all(0 <= v < 32 for v in seed)
        orbit = []
        for a, b in product((0, 1), repeat=2):
            block = []
            for i in range(5):
                row = i ^ (a * (i < 4)) ^ (b * (i < 2))
                line = ""
                for j in range(7):
                    col = j ^ (a * (j < 6)) ^ (b * (j < 2))
                    line += str(((seed[col] >> row) & 1) ^ b)
                block.append(line)
            if block not in orbit:
                orbit.append(block)
        assert len(orbit) == (2 if n < 2 else 4)
        out.extend(orbit)
    return out


def verify(layers):
    assert len(layers) == 52
    assert all(len(layer) == 5 and all(len(line) == 7 and set(line) <= set("01")
               for line in layer) for layer in layers)
    rows, cols = [list(combinations(range(n), 2)) for n in (5, 7)]
    unused = set(product(rows, cols, "01"))
    for layer in layers:
        used = 0
        for ij, uv in product(rows, cols):
            colors = {layer[i][u] for i, u in product(ij, uv)}
            if len(colors) == 1:
                key = (ij, uv, colors.pop())
                assert key in unused, ("repeated rectangle", key)
                unused.remove(key)
                used += 1
        assert used == 8
    assert unused == {((0, 1), (4, 5), c) for c in "01"} | {
        ((2, 3), (0, 1), c) for c in "01"}

    # Independent traversal: read all eight corners of every possible box.
    checked = 0
    for ab, xy, pq in product(rows, cols, combinations(range(52), 2)):
        colors = {layers[k][i][j] for k in pq for j in xy for i in ab}
        assert colors == {"0", "1"}, (ab, xy, pq)
        checked += 1
    assert checked == 278460
    print(f"52 layers, 416 distinct colored rectangles, {checked} boxes, zero monochromatic")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    certificate = Path(__file__).with_name("layers.txt")
    layers = expand()
    if certificate.is_file():
        original = [part.splitlines() for part in certificate.read_text().strip().split("\n\n")]
        assert layers == original
        layers = original
    verify(layers)
