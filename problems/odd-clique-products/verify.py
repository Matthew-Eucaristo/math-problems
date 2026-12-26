"""Construct AVD total colorings. Integers 0,...,Delta+1 name colors."""
from itertools import combinations, product


def row_cycles(m):
    h = (m-1)//2
    for t in range(h):
        w = [m-1, t]
        for i in range(1, h):
            w.extend(((t-i) % (2*h), (t+i) % (2*h)))
        w.append((t-h) % (2*h))
        # The h-th finite difference is antipodal. Put its tail first.
        yield w[h:] + w[:h]


def edge(a, b):
    return (a, b) if a < b else (b, a)


def construct(m, n, cycle=False):
    """Return (vertex coloring, edge coloring), with cycle=True for K_m x C_n."""
    if m < 3 or n < 3 or m % 2 == 0 or n % 2 == 0:
        raise ValueError("both orders must be odd and at least three")
    if m == 3 and not cycle:
        vc, ec = construct(n, 3, True)
        return ({(b, a): v for (a, b), v in vc.items()},
                {edge(a[::-1], b[::-1]): v for (a, b), v in ec.items()})
    vertices = {(a, b): a for a in range(m) for b in range(n)}
    edges = {}
    star = m
    fresh = m+1

    def put(a, b, color):
        key = edge(a, b)
        assert key not in edges
        edges[key] = color

    for rows in row_cycles(m):
        unused = [({1, n-1} if cycle else set(range(1, n))) for _ in rows]
        for s in ([1] if cycle else (t for t in range(1, n) if t != 2)):
            if cycle:
                shifts = [1] + [-1, 1]*((m-1)//2)
            else:
                shifts = [8*s, -8*s, s, s, 4-2*s] + [s, -s]*((m-5)//2)
            for i, d in enumerate(shifts):
                unused[i].remove(d % n)

            # Start at a marked edge. For s != 1 the unique tail solves
            # 8s = 8 - 2j. For s = 1 the three tails are 0, 4, -4.
            j = 0 if cycle or s == 1 else (4*(1-s)) % n
            first = j
            parity = 0
            visited = set()
            for step in range(m*n):
                i = step % m
                a = (rows[i], j)
                visited.add(a)
                marked = i == 0 and (cycle or step == 0 or (s == 1 and j in (4 % n, -4 % n)))
                if marked:
                    assert parity == 0
                    color = star
                else:
                    color = fresh+parity
                    parity ^= 1
                j = (j+shifts[i]) % n
                put(a, (rows[(i+1) % m], j), color)
            assert j == first and len(visited) == m*n and parity == 0
            fresh += 2

        for i, a in enumerate(rows):
            b = rows[(i+1) % m]
            d, = unused[i]
            color = ((a+b)*((m+1)//2)) % m
            for j in range(n):
                put((a, j), (b, (j+d) % n), color)
    return vertices, edges


def validate(m, n, cycle, vertices, edges):
    """Use only the direct product definition and the two color maps."""
    nodes = list(product(range(m), range(n)))
    assert vertices.keys() == set(nodes)
    degree = (m-1)*(2 if cycle else n-1)
    palette = set(range(degree+2))
    incident = {v: {vertices[v]} for v in nodes}
    count = 0
    for u, v in combinations(nodes, 2):
        d = (u[1]-v[1]) % n
        adjacent = u[0] != v[0] and (d in {1, n-1} if cycle else d != 0)
        assert ((u, v) in edges) == adjacent
        if not adjacent:
            continue
        count += 1
        assert vertices[u] != vertices[v]
        color = edges[u, v]
        for w in [u, v]:
            assert color not in incident[w]
            incident[w].add(color)
    assert len(edges) == count == m*n*degree//2
    for colors in incident.values():
        assert colors < palette and len(colors) == degree+1
    for u, v in edges:
        assert incident[u] != incident[v]
    return count


if __name__ == "__main__":
    cases = list(product(range(3, 18, 2), range(3, 18, 2), [False, True]))
    cases += [(5, 45, False), (9, 27, False), (21, 25, False),
              (31, 21, False), (25, 25, False), (45, 15, True)]
    total = sum(validate(m, n, cycle, *construct(m, n, cycle)) for m, n, cycle in cases)
    print(len(cases), "products,", total, "edges checked")
    # Regression test for the checker, with a vertex-edge conflict.
    v, e = construct(5, 5)
    u, w = next(iter(e))
    e[u, w] = v[u]
    try:
        validate(5, 5, False, v, e)
    except AssertionError:
        print("Corrupted coloring rejected")
    else:
        raise RuntimeError("invalid coloring accepted")
