"""Test padding by coloring the inversion graph, without exact covers or block constraints."""

import runpy
from itertools import permutations
from math import factorial
from pathlib import Path


def graph_count(w, P, decision=False):
    n = len(w)
    m = n // P
    edges = [
        {j for j, y in enumerate(w) if (i - j) * (x - y) < 0} for i, x in enumerate(w)
    ]
    order = sorted(range(n), key=lambda i: -len(edges[i]))
    classes = []

    def extend(i):
        if i == n:
            return 1
        v = order[i]
        count = 0
        for group in classes:
            if len(group) < m and edges[v].isdisjoint(group):
                group.add(v)
                count += extend(i + 1)
                group.remove(v)
                if decision and count:
                    return 1
        if len(classes) < P:
            classes.append({v})
            count += extend(i + 1)
            classes.pop()
        return count

    return extend(0)


def check():
    pad = runpy.run_path(str(Path(__file__).with_name("verify.py")))["pad"]
    tests = 0
    for k, m, P, M in [
        (2, 2, 3, 3),
        (2, 2, 4, 3),
        (2, 3, 2, 4),
        (3, 2, 3, 3),
        (2, 2, 2, 8),
        (2, 2, 8, 2),
    ]:
        for w in permutations(range(1, k * m + 1)):
            x = graph_count(w, k)
            out = pad(w, k, P, M)
            assert graph_count(out, P) == x * factorial(k) ** (M - m) * factorial(
                P - k
            ) ** (M - 1)
            if P != 4:  # The remaining targets have prime-power length.
                profile = [
                    bool(graph_count(out, d, decision=True))
                    for d in range(2, len(out))
                    if len(out) % d == 0
                ]
                if P in (2, 3):
                    assert all(profile) == bool(x)
                if M in (2, 3):
                    assert any(profile) == bool(x)
            tests += 1
    print(
        tests,
        "inversion graph comparisons including inputs outside the avoidance classes",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
