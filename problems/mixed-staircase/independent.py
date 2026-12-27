"""Test uniqueness by integer feasibility, without the interval argument.

Run separately with uv run --no-project --with z3-solver==5.5.0.0 python independent.py
or install z3-solver and run python3 -I -B independent.py.
"""

import z3


def model(k, extra=0):
    # Signed band index from left to right. Create rows from last to first.
    blocks = {}
    q = 1
    for i in range(k, 0, -1):
        for b in range(1 - i, 4 if i < k else 3):
            if b:
                blocks[b, i] = 1 if b == 1 else q
        q = sum(blocks.values()) + 1
    m = q + extra
    for i in range(1, k + 1):
        blocks[0, i] = m - sum(n for (b, j), n in blocks.items() if j == i)
    return m, blocks


def test(k, extra):
    m, blocks = model(k, extra)

    # Build edges directly by comparing two sorted orders on the blocks.
    def ranks(s):
        order = sorted(blocks, key=lambda t: ((t[0] - s) // 2, t[1], t[0]))
        return {b: i for i, b in enumerate(order)}

    a, b = ranks(0), ranks(1)
    edges = [(u, v) for u in blocks for v in blocks if a[u] < a[v] and b[u] > b[v]]
    # Each block is an independent set with one common neighborhood.
    # Allow arbitrary splits of its copies among colors.
    solver = z3.SolverFor("QF_LIA")
    x = {u: [z3.Int(f"x_{i}_{c}") for c in range(k)] for i, u in enumerate(blocks)}
    for u, n in blocks.items():
        solver.add(z3.Sum(x[u]) == n, *[y >= 0 for y in x[u]])
    for c in range(k):
        solver.add(z3.Sum([y[c] for y in x.values()]) == m)
        for u, v in edges:
            solver.add(z3.Or(x[u][c] == 0, x[v][c] == 0))
    # Symmetry breaking only. Pivots may share colors. They use colors
    # in order of first appearance, unused colors are free.
    for i in range(1, k + 1):
        for c in range(1, k):
            old = [x[1, j][c - 1] for j in range(1, i)]
            solver.add(z3.Implies(x[1, i][c] > 0, z3.Sum(old) >= 1))
    assert solver.check() == z3.sat
    solver.add(z3.Or([x[u][u[1] - 1] != n for u, n in blocks.items()]))
    result = solver.check()
    print(
        f"k={k} m={m} blocks={len(blocks)} edges={len(edges)} alternative={result}",
        flush=True,
    )
    assert result == z3.unsat


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    print("Z3", z3.get_version_string(), flush=True)
    for k in range(3, 7):
        for extra in [0, 17]:
            test(k, extra)
