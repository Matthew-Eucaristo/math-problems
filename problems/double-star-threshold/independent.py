"""A second finite exclusion using python-sat, with different case splits."""
from itertools import combinations
from pysat.card import CardEnc
from pysat.formula import IDPool
from pysat.solvers import Solver


def coloring(n, root=None, red=None):
    """A bad coloring with the given maximum-degree root or fixed first color."""
    pool = IDPool()
    clauses = []
    V, K = range(n), range(3)
    a = n // 2 - 1
    D = root[0] if root else a

    def edge(i, j, k):
        return pool.id((min(i, j), max(i, j), k))

    def heavy(i, k):
        return pool.id(('heavy', i, k))

    for i, j in combinations(V, 2):
        options = [edge(i, j, k) for k in K]
        clauses.append(options)
        clauses.extend([-x, -y] for x, y in combinations(options, 2))
        if red is not None:
            clauses.append([options[0] if (i, j) in red else -options[0]])
        for k in K:
            path = [edge(i, j, k), heavy(i, k), heavy(j, k)]
            for m in V:
                if m != i and m != j:
                    leg = pool.id()
                    clauses.append([-leg, edge(i, m, k)])
                    clauses.append([-leg, edge(j, m, k)])
                    path.append(leg)
            clauses.append(path)

    for i in V:
        for k in K:
            row = [edge(i, j, k) for j in V if j != i]
            clauses.extend(CardEnc.atmost(row, D, vpool=pool).clauses)
            if root is None:
                clauses.append([-heavy(i, k)])
                clauses.extend(CardEnc.atleast(row, 3, vpool=pool).clauses)
            else:
                bound = CardEnc.atleast(row, a+1, vpool=pool)
                clauses.extend([-heavy(i, k)] + c for c in bound.clauses)

    if root:
        # Sort the root's neighbors, then minimize the remaining upper triangle.
        colors = [k for k in K for _ in range(root[k])]
        for i, k in enumerate(colors, 1):
            clauses.append([edge(0, i, k)])
        for i in range(1, n-1):
            j = i+1
            if colors[i-1] != colors[j-1]:
                continue
            same = pool.id()
            clauses.append([same])
            for v in range(1, n):
                if v in (i, j):
                    continue
                follow = pool.id()
                for k in K:
                    for smaller in range(k):
                        clauses.append([-same, -edge(i, v, k), -edge(j, v, smaller)])
                    clauses.append([-same, -edge(i, v, k), -edge(j, v, k), follow])
                same = follow

    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        if solver.solve():
            model = set(solver.get_model())
            raise AssertionError([(i, j, k) for i, j in combinations(V, 2)
                                  for k in K if edge(i, j, k) in model])


def sparse_colors(n):
    """Enumerate the sparsest graph by SAT, in increasing degree order."""
    pool = IDPool()
    V = range(n)
    a = n // 2 - 1
    D = range(3, a+1)
    edges = {e: pool.id() for e in combinations(V, 2)}

    def edge(i, j):
        return edges[min(i, j), max(i, j)]

    def degree(i, d):
        return pool.id((i, d))

    clauses = CardEnc.atmost(list(edges.values()), len(edges)//3, vpool=pool).clauses
    for i in V:
        row = [edge(i, j) for j in V if j != i]
        clauses.append([degree(i, d) for d in D])
        for d in D:
            exact = CardEnc.equals(row, d, vpool=pool)
            clauses.extend([-degree(i, d)] + c for c in exact.clauses)
        for j in range(i+1, n):
            path = [edge(i, j)]
            for y in V:
                if y not in (i, j):
                    w = pool.id()
                    clauses.extend([[-w, edge(i, y)], [-w, edge(j, y)]])
                    path.append(w)
            clauses.append(path)
            # Among all equal-degree permutations minimize the upper triangle.
            same = pool.id()
            for d in D:
                for e in D:
                    if d > e:
                        clauses.append([-degree(i, d), -degree(j, e)])
                    if d == e:
                        clauses.append([-degree(i, d), -degree(j, e), same])
            for y in V:
                if y in (i, j):
                    continue
                follow = pool.id()
                x, z = edge(i, y), edge(j, y)
                clauses.extend([[-same, -x, z], [-same, -x, -z, follow],
                                [-same, x, z, follow]])
                same = follow
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        while solver.solve():
            model = set(solver.get_model())
            yield {e for e, v in edges.items() if v in model}
            solver.add_clause([-v if v in model else v for v in edges.values()])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for n in (6, 8, 10, 12):
        count = 0
        for D in range(n//2, n):
            for j in range((n-D)//2, n-D):
                coloring(n, root=(D, j, n-1-D-j))
                count += 1
        assert count == {6: 4, 8: 6, 10: 9, 12: 12}[n]
        print(n, count, 'maximum-degree root cases excluded', flush=True)
        if n < 10:
            continue  # No all-light coloring with all three degrees >= 3.
        count = 0
        for red in sparse_colors(n):
            coloring(n, red=red)
            count += 1
        assert count == {10: 1, 12: 143}[n]
        print(n, count, 'sparse first colors excluded', flush=True)
