"""Replay five upper bounds, then run the C++ exclusions."""

import hashlib
import json
import subprocess
import tempfile
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# SHA-256 of sorted cell numbers in sorted footprints, encoded as compact
# JSON. Source triples [x,y,z] map to (x+y+z)^2 + 2*x + z.
BOARDS = {
    17: (42, "b306f472b616b76f72515381e073645d815500cf45e1a3e321cbe24918281e0d"),
    22: (67, "a4d14897dd1872f60ed502e31f0dbfa658104bbf41be8385b140c7b1a2622662"),
    23: (73, "d29d6594123c2c29516088e29836bb907a7b4ea2cf7b10a94af1674ba1272135"),
    24: (79, "122e98661975a1c89a95b03f1bfb6f67a5991417093dc5949d6115906a9b0432"),
    29: (113, "1fdc7fbefdd91abc38fee0d36a9238962e7f19ed0822044b5192f8a50e2b0779"),
}


def coords(i):
    r = isqrt(i)
    j = i - r * r
    return (r - (j + 1) // 2, j // 2, j % 2)


def replay(n, groups):
    count, digest = BOARDS[n]
    assert len(groups) == count
    piles = [{i} for i in range(n * n)]
    trees = {}
    for i in range(n * n):
        r = isqrt(i)
        trees[i] = f"(cell {r} {i - r * r})"
    plans = []
    for moves in groups:
        touched = set()
        for a, b in moves:
            assert type(a) is type(b) is int and 0 <= a < n * n and 0 <= b < n * n
            (x, y, d), (u, v, e) = sorted((coords(a), coords(b)), key=lambda p: p[2])
            assert (d, e) == (0, 1) and (x - u, y - v) in {(0, 0), (1, 0), (0, 1)}
            assert 0 < len(piles[a]) <= len(piles[b])
            piles[b].update(piles[a])
            piles[a].clear()
            trees[b] = f"(move {trees.pop(a)} {trees[b]})"
            touched.update([a, b])
        assert touched == piles[moves[-1][1]]
        plans.append("  " + trees[moves[-1][1]][1:-1])
    assert len(trees) == count
    normalized = json.dumps(
        sorted(sorted(p) for p in piles if p), separators=(",", ":")
    )
    assert hashlib.sha256(normalized.encode()).hexdigest() == digest
    lean = f"def witness{n} : List Plan := [\n" + ",\n".join(plans) + "]"
    assert lean in (ROOT / "Upper.lean").read_text()
    print(
        n, "rows,", sum(map(len, groups)), "legal moves,", count, "stacks", flush=True
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    data = json.loads((ROOT / "moves.json").read_text())
    assert set(data) == {str(n) for n in BOARDS}
    for n in BOARDS:
        replay(n, data[str(n)])
    with tempfile.TemporaryDirectory() as folder:
        exe = Path(folder) / "exclude"
        subprocess.run(
            [
                "g++",
                "-std=c++20",
                "-O3",
                "-march=native",
                str(ROOT / "exclude.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        subprocess.run([str(exe)], check=True)
