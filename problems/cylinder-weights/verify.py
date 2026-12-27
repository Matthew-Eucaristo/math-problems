"""Verify weights, repeatable blocks and the exhaustive column potential."""

import json
import subprocess
import tempfile
from fractions import Fraction
from functools import cache
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parent


@cache
def sets(k, z):
    x, y, d = z
    if k == 1:
        return {frozenset([z])}
    t = 1 - 2 * d
    return {
        A | B
        for j in range(1, k // 2 + 1)
        for A in sets(k - j, z)
        for w in ((x, y, 1 - d), (x - t, y, 1 - d), (x, y - t, 1 - d))
        for B in sets(j, w)
        if not A & B
    }


def profiles(h):
    V = set()
    for k in range(1, 9):
        for d in range(2):
            for A in sets(k, (0, 0, d)):
                a = min(y for x, y, c in A)
                b = max(y for x, y, c in A)
                for z in range(-a, h - b):
                    v = [0] * (2 * h)
                    for x, y, c in A:
                        v[2 * (y + z) + c] += 1
                    V.add(tuple(v))
    return V


def general():
    """Check the five-row reduction both by profiles and by branch caps."""

    def weight(v):
        b, d = v
        return b // 2 if d else (4 - b) // 2

    V = profiles(5)
    assert len(V) == 193
    weights = [weight(divmod(i, 2)) for i in range(10)]
    assert max(sum(x * y for x, y in zip(t, weights)) for t in V) == 6
    for k in range(1, 9):
        for d in (0, 1):
            for s in sets(k, (0, 0, d)):
                rows = [y for x, y, c in s]
                assert max(rows) - min(rows) <= 3
                assert max(sum(c == i for x, y, c in s) for i in (0, 1)) <= 4

    def neighbors(v):
        b, d = v
        row = b + (1 if d else -1)
        return [(b, 1 - d)] * 2 + ([(row, 1 - d)] if 0 <= row < 5 else [])

    def best(v, parent, steps):
        options = neighbors(v)
        if parent is not None:
            options.remove(parent)
        return weight(v) + max(
            sum(best(u, v, j) for j, u in enumerate(order[:steps]))
            for order in permutations(options)
        )

    table = []
    for b in range(5):
        v = (b, 0)
        branches = ["".join(str(best(u, v, i)) for i in range(3)) for u in neighbors(v)]
        assert branches[0] == branches[1]
        table.append((branches[0], branches[2] if b else "-", best(v, None, 3)))
    assert table == [
        ("023", "-", 4),
        ("013", "024", 6),
        ("123", "012", 6),
        ("113", "124", 6),
        ("222", "112", 6),
    ]
    print("Odd heights: span, orientation counts and five-row weight table verified.")


def check(h, dual, cap, den, rows):
    V = profiles(h)
    counts = [0] * (2 * h)
    total = 0
    for line in rows.splitlines():
        s, m = line.split()
        t = tuple(map(int, s))
        assert t in V
        m = int(m)
        counts = [a + m * b for a, b in zip(counts, t)]
        total += m
    assert counts == [den] * (2 * h)
    assert total * cap == den * sum(dual)
    assert max(sum(a * b for a, b in zip(t, dual)) for t in V) == cap
    print(f"Height {h}: {len(V)} distinct profiles. Tight ratio {total}/{den}.")


def sharp_weights():
    """Check both sides of the optimal linear bound using integer arithmetic."""
    data = json.loads((ROOT / "weights.json").read_text())
    assert set(data) == {str(h) for h in range(9, 102, 2)}
    # Every footprint occupies at most four rows, checked in general().
    shapes = set()
    for v in profiles(5):
        a = next(i // 2 for i, n in enumerate(v) if n)
        b = max(i // 2 for i, n in enumerate(v) if n)
        shapes.add(v[2 * a : 2 * b + 2])
    for key, (down, cap, den, copies) in data.items():
        h = int(key)
        assert len(down) == h and cap > 0 and den > 0
        weights = [n for pair in zip(reversed(down), down) for n in pair]
        V = sorted(
            (0,) * j + t + (0,) * (2 * h - len(t) - j)
            for t in shapes
            for j in range(0, 2 * h - len(t) + 1, 2)
        )
        if h in (9, 101):
            assert V == sorted(profiles(h))
        assert all(sum(x * y for x, y in zip(t, weights)) <= cap for t in V)
        counts = [0] * (2 * h)
        total = 0
        for i, n in copies:
            assert 0 <= i < len(V) and n > 0
            t = V[i]
            assert t[::-1] in V
            for j, x in enumerate(t):
                counts[j] += n * x
                counts[-1 - j] += n * x
            total += 2 * n
        assert counts == [2 * den] * (2 * h)
        assert total * cap == 2 * den * sum(weights)
        if h <= 13:
            gap = Fraction(5, 12 * h - 16)
        elif h <= 31:
            gap = Fraction(9, 28 * h - 112)
        elif h <= 77:
            gap = Fraction(23, 84 * h - 672)
        else:
            gap = Fraction(65, 252 * h - 3024)
        assert Fraction(sum(weights), cap) == Fraction(h, 4) + gap
    print("Matched weights and covering profiles for all odd heights 9 through 101.")


def catalogue(h=7):
    # Normalize by even shifts in q = 2a + b + d. Retain the parity of
    # the leftmost slice and a mask starting at row zero of that slice.
    result = set()
    for size in range(1, 9):
        for orient in (0, 1):
            for cells in sets(size, (0, 0, orient)):
                low = min(b for _, b, _ in cells)
                high = max(b for _, b, _ in cells)
                start = min(2 * a + b + d for a, b, d in cells)
                for shift in range(-low, h - high):
                    mask = sum(
                        1 << (h * (2 * a + b + d - start) + b + shift)
                        for a, b, d in cells
                    )
                    assert 0 < mask < (1 << 64) and mask.bit_count() == size
                    result.add(((start + shift) % 2, mask))
    assert len(result) == {7: 734, 9: 1006}[h]
    return result


def lower():
    tiles = catalogue()
    data = "".join(f"{p} {t}\n" for p, t in sorted(tiles))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "potential"
        subprocess.run(
            [
                "g++",
                "-O3",
                "-std=c++20",
                "-Wall",
                "-Wextra",
                "-Werror",
                str(ROOT / "potential.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        subprocess.run([exe], text=True, input=data, check=True)


def coordinates(i, m, h):
    q, b = divmod(i, h)
    a, d = divmod(q - b, 2)
    return (a if m is None else a % m, b, d)


def adjacent(i, j, m, h):
    a, b, d = coordinates(i, m, h)
    x, y, c = coordinates(j, m, h)
    if (c, d) == (0, 1):
        a, b, d, x, y, c = x, y, c, a, b, d
    return (d, c) == (0, 1) and (x, y) in {
        (a, b),
        ((a - 1) if m is None else (a - 1) % m, b),
        (a, b - 1),
    }


def play(plan, m, h):
    cells = {i for pair in plan for i in pair}
    assert min(cells) >= 0
    tree = {i: f"(cell {i})" for i in cells}
    mass = dict.fromkeys(cells, 1)
    for i, j in plan:
        assert adjacent(i, j, m, h) and 0 < mass[i] <= mass[j]
        mass[j] += mass.pop(i)
        tree[j] = f"(move {tree.pop(i)} {tree[j]})"
    assert list(mass.values()) == [len(cells)] and len(tree) == 1
    return cells, next(iter(tree.values()))


def split(m):
    q, r = divmod(m, 7)
    if r == 1:
        return [7] * (q - 1) + [8]
    return [7] * q + ([3] if r % 2 else []) + [2] * ((r - 3 * (r % 2)) // 2)


def cost(m, h):
    if h == 7:
        return (13 * m + 6) // 7
    return (7 * m + 2) // 3 + int(m in {3, 6, 15})


def split_nine(m):
    if m in {3, 6, 15}:
        return {3: [3], 6: [2] * 3, 15: [9, 2, 2, 2]}[m]
    if m % 3 == 1:
        return [2] + split_nine(m - 2)
    if m % 3 == 2:
        return [9] * (m // 9) + [m % 9]
    q = m // 3
    b = q % 3
    return [12] * b + [9] * ((q - 4 * b) // 3)


def upper(h):
    size = 2 * h
    print("Checking height", h)
    if h == 7:
        file, source = "blocks.json", "Seven.lean"
        keys = {"2", "3", "7", "8"}
        seam = {4, 5, 6, 11, 12, 13, 19}
        decompose = split
    else:
        file, source = "nine.json", "Nine.lean"
        keys = {"2", "3", "5", "8", "9", "12"}
        seam = {0, 1}
        decompose = split_nine
    data = json.loads((ROOT / file).read_text())
    assert set(data) == keys
    lean = (ROOT / source).read_text()
    for key, plans in data.items():
        n = int(key)
        assert len(plans) == cost(n, h)
        seen = set(seam)
        trees = []
        for plan in plans:
            cells, tree = play(plan, None, h)
            assert seen.isdisjoint(cells)
            seen.update(cells)
            trees.append(tree)
        assert seen == set(range(size * n)) | {size * n + i for i in seam}
        body = lean.split(f"def block{n} : List Plan := [", 1)[1].split("]", 1)[0]
        assert [s.strip() for s in body.split(",")] == trees
        print(f"Block {n}: {len(plans)} stacks, {sum(map(len, plans))} moves.")
    # Additional direct tests of projection into actual cylindrical coordinates.
    for m in range(2, 101):
        total = k = 0
        cover = set()
        for n in decompose(m):
            for plan in data[str(n)]:
                moves = [
                    [(size * total + i) % (size * m) for i in pair] for pair in plan
                ]
                cells, _ = play(moves, m, h)
                assert len(cells) == len(plan) + 1 and not cover & cells
                cover |= cells
                k += 1
            total += n
        assert total == m and k == cost(m, h) and cover == set(range(size * m))
    print("Projected covers and moves verified for m = 2 to 100.", flush=True)


def direct_six():
    """Separate small example using the old weight bound and direct exact cover."""
    size = 14
    m = 6
    cap = (13 * m + 6) // 7 - 1
    gap = 34 * cap - 62 * m
    assert cap == 11 and gap == 2
    weights = [13, 0, 8, -4, 8, 3, 3, 3, 3, 8, -4, 8, 0, 13]
    options = [set() for i in range(size * m)]
    placements = set()
    for parity, mask in catalogue():
        for i in range(m):
            cells = {
                (j + 14 * i + 7 * parity) % (size * m)
                for j in range(mask.bit_length())
                if mask >> j & 1
            }
            if len(cells) < mask.bit_count():
                continue
            slack = 34 - sum(weights[2 * (z % 7) + z % 2] for z in cells)
            assert slack >= 0
            if slack <= gap:
                cover = sum(1 << z for z in cells)
                placements.add(cover)
                for z in cells:
                    options[z].add((cover, slack))
    assert len(placements) == 720

    @cache
    def fit(free, left):
        if not free:
            return True
        best = None
        for i, group in enumerate(options):
            if free >> i & 1:
                candidates = [(t, s) for t, s in group if s <= left and free & t == t]
                if not candidates:
                    return False
                if best is None or len(candidates) < len(best):
                    best = candidates
        return any(fit(free ^ t, left - s) for t, s in best)

    assert not fit((1 << (size * m)) - 1, gap)
    print("m = 6, 720 possible placements. No cover with 11 stacks.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    general()
    sharp_weights()
    upper(7)
    upper(9)
    direct_six()
    lower()
    check(
        5,
        [9, 0, 4, -2, 4, 4, -2, 4, 0, 9],
        22,
        44,
        """0000000112 4
0000002222 6
0000012122 12
0000221200 4
0000221210 4
0121220000 8
2110000000 3
2122000000 6
2212100000 12
2310000000 1""",
    )
    check(
        7,
        [13, 0, 8, -4, 8, 3, 3, 3, 3, 8, -4, 8, 0, 13],
        34,
        34,
        """00000000000132 2
00000000002212 6
00000000002222 3
00000000012122 6
00000000221210 4
00000022220000 4
00000121220000 6
00002212100000 6
00002222000000 4
01212200000000 4
21220000000000 6
22121000000000 6
22220000000000 3
23100000000000 2""",
    )
