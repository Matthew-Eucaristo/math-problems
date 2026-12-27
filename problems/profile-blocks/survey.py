"""Produce the full cut stream. Run with Python 3.10+ from any directory."""
from bisect import bisect_right
from collections import Counter
from itertools import chain
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
old = runpy.run_path(str(ROOT.parent / "profile-powers" / "verify.py"))
gap, method, probes = (old[key] for key in ("gap", "method", "probes"))
LIMIT = 10**14


def candidates(limit):
    # (pq)^3 < n and r < pq. All primes are below 100000 here.
    assert limit <= 10**15
    primes = old["odd_primes"](100000)
    for p in primes:
        if p**6 >= limit:
            break
        for q in primes:
            if q <= p:
                continue
            if q >= p * p or (p * q)**3 >= limit:
                break
            lo = q * q // p
            hi = min(p * q - 1, limit // (p**3 * q * q))
            for r in primes[bisect_right(primes, lo):bisect_right(primes, hi)]:
                if not gap(r, p, q) or not gap(q * q, p, r):
                    continue
                for a in (3, 4):
                    P = p**a
                    n = P * q * q * r
                    if n > limit or not gap(P, q, r):
                        continue
                    d = P // p * q
                    if all(gap(d - x * P, q * q, r) for x in range(d // P + 1)):
                        yield n, p, q, r, a


def certificates(row, split, stats):
    n, p, q, r, a = row
    ds = old["divisors"](p, q, r, a)
    powers = (p, q, r, p*p, p**3, p**4, q*q)
    for d in ds:
        for k in ds:
            if k >= d:
                break
            if not d % k:
                continue
            keys = [k] + [j for j in ds if k < j < d and d % j and j % k]
            special = split and (d, k) == (p**(a-1)*q, r)
            for skip in ((q*q, p**a) if special else (0,)):
                sizes = [n // j for j in keys if j != skip]
                for i in chain(probes(k, d, powers), range(1, k)):
                    assert 0 < i < k
                    label = method(n // k, n // d, sizes, i)
                    if label:
                        stats[label] += 1
                        yield i
                        break
                else:
                    raise ArithmeticError("unresolved", n, d, k, keys, skip)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    blocks = {int(line.split()[0]) for line in (ROOT / "blocks.txt").read_text().splitlines()}
    stats = Counter()
    rows = sorted(candidates(LIMIT))
    assert blocks <= {row[0] for row in rows}
    for row in rows:
        print(*row, *certificates(row, row[0] in blocks, stats))
    print(len(rows), Counter(row[-1] for row in rows), stats, file=sys.stderr)
