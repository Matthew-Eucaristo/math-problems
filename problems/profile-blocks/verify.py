"""Check all block witnesses and both limitations with integer arithmetic.

Use survey.py and replay.cpp for the separate finite coverage computation.
"""
from collections import Counter
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent


def verify():
    if not __debug__:
        raise SystemExit("Enable assertions")
    survey = runpy.run_path(str(ROOT / "survey.py"))
    lines = (ROOT / "blocks.txt").read_text().splitlines()
    hits = {int(s.split()[0]) for s in lines}
    rows = {n: (p, q, r, a) for n, p, q, r, a in survey["candidates"](survey["LIMIT"])
            if n in hits}
    assert rows.keys() == hits and len(hits) == len(lines) == 42
    count = Counter()
    for line in lines:
        n, d, tag, *values = line.split()
        n, d = int(n), int(d)
        p, q, r, a = rows[n]
        P, Q = p**a, q*q
        assert d == n // (p*q*r) and max(r, P, Q) < d
        keys = (r, Q, P)
        # All possible open cells with a point from the first grid.
        for i in range(1, r):
            t = i*d // r
            assert i*d % r
            assert any((t*j//d + 1)*d >= (t+1)*j for j in keys[1:])
        data = list(map(int, values))
        if tag == "B":
            m = len(data)
            assert min(data) >= 0 and sum(data) == d+1-m
            assert (m-1)*(n//d) >= m
            for j in keys:
                assert sum(t*j//d+1 for t in data) <= j
            count[m] += 1
        else:
            assert tag == "W"
            u, x, y, z = data
            assert min(data) > 0 and x*r + y*Q + z*P < u*(d+1)
            for t in range(d):
                assert (x*(t*r//d+1) + y*(t*Q//d+1) + z*(t*P//d+1)
                        >= u*(t+1))
            count["limits"] += 1
        if n == 750168042779:
            assert data == [2078, 3532, 173727] and tag == "B"
            for skip, i in [(Q, 389), (P, 70)]:
                sizes = [n//j for j in keys if j != skip]
                assert survey["method"](n//r, n//d, sizes, i)
    assert count == {3: 33, 4: 4, 5: 3, "limits": 2}
    print("Block certificates by size and method limits", dict(count))


if __name__ == "__main__":
    verify()
