"""Exact recurrences in height. Python 3.10+ and C++20 with assertions."""

import argparse
import runpy
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Number of masks at a cut, first height, period, gain, then prefix costs.
ROWS = {
    2: (46, 1, 2, 1, 1, 1),
    3: (325, 3, 4, 3, 2, 2, 3, 4, 5, 5),
    4: (2322, 2, 2, 2, 2, 2, 4),
    5: (16149, 5, 4, 5, 3, 3, 5, 6, 7, 8, 10, 11),
    6: (112363, 11, 2, 3, 3, 3, 6, 6, 9, 9, 12, 12, 15, 15, 18, 18),
    7: (781148, 9, 4, 7, 4, 4, 7, 8, 10, 11, 13, 15, 17, 18, 20, 22),
    8: (5426642, 13, 2, 4, 4, 4, 8, 8, 12, 12, 15, 16, 19, 20, 23, 24, 27, 28),
}


def compare():
    """Check the overlap with the four fixed-height formulas."""
    cost = runpy.run_path(str(ROOT / "verify.py"))["cost"]
    for m, (_, h0, period, gain, *prefix) in ROWS.items():
        assert len(prefix) == h0 + period - 1
        for h, expected in [
            (3, m),
            (5, (7 * m + 4) // 5),
            (7, cost(m, 7)),
            (9, cost(m, 9)),
        ]:
            i = h
            extra = 0
            while i >= h0 + period:
                extra += gain
                i -= period
            assert prefix[i - 1] + extra == expected


def project(tiles, m):
    result = set()
    for cells in tiles:
        lo = min(y for x, y, d in cells)
        assert max(y for x, y, d in cells) - lo <= 3
        for i in range(m):
            bits = {2 * ((y - lo) * m + (x + i) % m) + d for x, y, d in cells}
            if len(bits) == len(cells):
                result.add(sum(1 << j for j in bits))
    return result


def decode(parity, bits):
    for j in range(bits.bit_length()):
        if bits >> j & 1:
            q, b = parity + j // 9, 8 - j % 9
            a, d = divmod(q - b, 2)
            yield a, b, d


def flip(t, width):
    return sum(
        1 << (j + width - 1 - 2 * (j % width))
        for j in range(t.bit_length())
        if t >> j & 1
    )


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    compare()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", nargs="*", type=int)
    args = parser.parse_args()
    sets = runpy.run_path(str(ROOT / "verify.py"))["sets"]
    patterns = runpy.run_path(str(ROOT / "crosscheck.py"))["patterns"]
    first = [t for k in range(1, 9) for d in (0, 1) for t in sets(k, (0, 0, d))]
    second = [set(decode(p, t)) for p, t in patterns(9)]
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rings"
        subprocess.run(
            [
                "g++",
                "-std=c++20",
                "-O3",
                "-Wall",
                "-Wextra",
                "-Werror",
                str(ROOT / "rings.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        for m in args.sizes or sorted(ROWS):
            assert m in ROWS
            tiles = project(first, m)
            check = project(second, m)
            assert tiles == check and len(tiles) == (175 if m == 2 else 136 * m)
            for direction, masks in [
                ("forward", tiles),
                ("reverse", {flip(t, 2 * m) for t in check}),
            ]:
                data = "".join(f"{t}\n" for t in sorted(masks))
                out = subprocess.check_output([exe, str(m)], input=data, text=True)
                print(m, direction, out.strip(), flush=True)
                assert tuple(map(int, out.split())) == ROWS[m]


if __name__ == "__main__":
    main()
