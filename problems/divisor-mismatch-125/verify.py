"""Enumerate by stack closures and simulate the probes on exact base-two exponents."""
from collections import Counter
from pathlib import Path
import re

N = 100
SIGNS = [0] + [(-1 if j in (2, 4, 6) else 1) for j in range(1, N + 1)]


def all_lists():
    # Section 8.13. At a boundary close the newest edges first, then open.
    for z2 in range(5, N + 1):
        for z1 in range(3, z2 + 1):
            endpoints = [0] * N
            stack = []
            for j in range(1, N + 1):
                count = int(7 <= j < N) + 2 * ((j == z1) + (j == z2) + (j == N))
                for _ in range(count):
                    endpoints[stack.pop()] = j
                if j < N:
                    stack.append(j)
            assert not stack
            yield tuple(endpoints[1:])


def exponents(word):
    # The probe uses B_j = 2^(word[j]-word[N]), B_0 = 1.
    prefix = [0] + [int(c) - int(word[-1]) for c in word]
    return [0] + [SIGNS[j] * (prefix[j] - prefix[j - 1]) for j in range(1, N + 1)]


def probe(endpoints, powers):
    signed = [s * k for s, k in zip(SIGNS, powers)]
    assert sum(signed) == 0
    # Section 3, Lemma 3.1. Include all divisors, even those with fixed ends.
    return tuple(int(SIGNS[i+1] * sum(signed[i+1:e+1]) != 0)
                 for i, e in enumerate(endpoints, start=1))


if __name__ == "__main__":
    source = Path(__file__).with_name("Probes.lean").read_text()
    colors = re.findall(r"\b1([0-4]{100})\b", source)
    assert len(colors) == 5
    second, *third = map(exponents, colors)
    first = [int(j in (5, 6)) for j in range(N + 1)]
    target = (100, 100, 100, 6, 6) + tuple(range(7, N + 1))
    rows = set(all_lists())
    assert len(rows) == 4848 and target in rows
    branch = [x for x in rows if probe(x, first) == probe(target, first)]
    assert len(branch) == 4750
    assert probe(target, first)[:5] == (0, 0, 0, 0, 1)
    counts = Counter()
    for row in branch:
        assert row[5:] == target[5:]
        r = probe(row, second)
        b = int(not r[0])
        v = b or r[1]
        predicted = (b, v, (1-b)*r[1], r[4], r[4]) + (0,) * 94
        assert predicted == tuple(int(x != y) for x, y in zip(row, target))
        u = probe(row, third[2*r[3]+r[2]])
        counts[r, u] += 1
    for r in sorted({r for r, u in counts}):
        sizes = [size for (s, u), size in counts.items() if s == r]
        print("".join(map(str, r[:5])), sum(sizes), sorted(sizes))
    assert max(counts.values()) == 125
    print(f"{len(branch):,} candidates, {len(counts)} final records, maximum 125")
