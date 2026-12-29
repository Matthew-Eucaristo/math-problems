"""Finite checks for Q338. Use exact equations, without numerical tolerances."""
from fractions import Fraction as F
from itertools import combinations, product


def inverse(matrix):
    """Gauss-Jordan, with row swaps."""
    n = len(matrix)
    a = [[F(x) for x in row] + [F(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j])
        a[j], a[k] = a[k], a[j]
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                factor = a[i][j]
                a[i] = [x - factor*y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def resolvent(g, nu, diagonal=None):
    diagonal = diagonal or [0] * len(g)
    return inverse([[int(i == j) - nu * int(j in row)
                     - (diagonal[i] if i == j else 0) for j in range(len(g))]
                    for i, row in enumerate(g)])


def edge(g, i, j):
    assert i != j and j not in g[i] and i not in g[j]
    g[i].add(j)
    g[j].add(i)


def regular(g, layer, degree):
    n = len(layer)
    assert n % 2 == 0 and degree < n
    for i, v in enumerate(layer):
        for j in range(1, degree//2 + 1):
            edge(g, v, layer[(i+j) % n])
        if degree % 2 and i < n//2:
            edge(g, v, layer[i+n//2])


def piece(g, degree, r):
    """Append a hub and r+1 layers and return their indices."""
    d = 1 if degree % 2 else 2
    w = degree - d
    hub = len(g)
    g.append(set())
    layers = []
    for i in range(r+1):
        count = w if not i else 2*w
        layer = list(range(len(g), len(g)+count))
        g.extend(set() for _ in layer)
        for j, v in enumerate(layer):
            if i == 0:
                edge(g, hub, v)
            elif i == 1:
                edge(g, layers[0][j//2], v)
            else:
                for shift in range(d):
                    edge(g, layers[-1][(j + shift) % count], v)
        layers.append(layer)
    for layer in layers:
        regular(g, layer, degree - len(g[layer[0]]))
        assert all(len(g[i]) == degree for i in layer)
    assert len(g[hub]) == w
    return hub, layers


def formula(degree, lam, r):
    d = 1 if degree % 2 else 2
    a = degree/lam - degree
    c = [F(1), F(1)]  # C_{-1}, C_0
    for _ in range(r-1):
        c.append((2 + a/d)*c[-1] - c[-2])
    p = (1+a)*c[-1] + d*(c[-1]-c[-2])
    m = 1 / ((3+a)*p - 2*c[-1])
    return d / (degree+a-(degree-d)*p*m), [x*m for x in [p]+c[:0:-1]]


def support(g, degree, nu, green, sources):
    # Solve the original hitting equations by prescribing Dirichlet values.
    # For a piece with missing incidences the missing neighbours are sources.
    base = [sum((nu*(degree-len(g[j]))*x for j, x in enumerate(row)
                 if len(g[j]) != degree), F(0)) for row in green]
    principal = [[green[i][j] for j in sources] for i in sources]
    weights = [sum(w*(1-base[j]) for j, w in zip(sources, row))
               for row in inverse(principal)]
    values = [b+sum(row[j]*w for j, w in zip(sources, weights))
              for row, b in zip(green, base)]
    for i, x in enumerate(values):
        rhs = nu * (degree - len(g[i]) + sum(values[j] for j in g[i]))
        assert x == (1 if i in sources else rhs)
    return values


def check_piece(degree, lam, r):
    g = []
    s, layers = piece(g, degree, r)
    nu = lam / degree
    green = resolvent(g, nu)
    z, values = formula(degree, lam, r)
    for sources, scale in [((), z), ((s,), F(1))]:
        actual = support(g, degree, nu, green, sources)
        assert actual[s] == scale
        for layer, x in zip(layers, values):
            assert all(actual[i] == x*scale for i in layer)


def check_forcing(degree, lam):
    # Choose K to be the piece at r=2, with its hub unsourced.
    d = 1 if degree % 2 else 2
    z2, layer2 = formula(degree, lam, 2)
    z3, layer3 = formula(degree, lam, 3)
    target = z2*layer2[-1]
    assert z3*layer3[-1] <= target <= layer3[-1]
    g = []
    copies = [piece(g, degree, 2)[0] for _ in range(d)]
    hubs = [piece(g, degree, 3)[0] for _ in range(d)]
    for a, b in product(copies, hubs):
        edge(g, a, b)
    assert all(len(row) == degree for row in g)
    seen, stack = {0}, [0]
    while stack:
        more = g[stack.pop()] - seen
        seen.update(more)
        stack.extend(more)
    assert len(seen) == len(g)
    nu = lam/degree
    green = resolvent(g, nu)
    assert min(support(g, degree, nu, green, hubs)) == target
    count = 0
    for sources in combinations(range(len(g)), d):
        assert min(support(g, degree, nu, green, sources)) <= target
        count += 1
    return count


def check_influence(degree, lam, n):
    g, levels, frontier = [set()], [0], [0]
    for i in range(n-1):
        new = []
        for v in frontier:
            for _ in range(degree - int(i > 0)):
                new.append(len(g))
                g.append(set())
                edge(g, v, new[-1])
                levels.append(i+1)
        frontier = new
    slots = [v for v in frontier for _ in range(degree-len(g[v]))]
    nu = lam/degree

    def influence(slopes):
        diag = [F(0)] * len(g)
        for parent, slope in zip(slots, slopes):
            diag[parent] += nu*slope
        return [[nu*row[u] for u in slots] for row in resolvent(g, nu, diag)]

    low = influence([F(0)]*len(slots))
    mixed = influence([lam*(i % 4)/3 for i in range(len(slots))])
    high = influence([lam]*len(slots))
    for v, upper in enumerate(high):
        h = sum(low[v])
        multiplicity = (degree-1)**(n-levels[v])
        assert 0 < h <= sum(mixed[v]) <= sum(upper) <= h/(1-lam)
        for a, b, c in zip(low[v], mixed[v], upper):
            assert a <= b <= c <= h/((1-lam)*multiplicity)
            assert upper.count(c) >= multiplicity


def main():
    assert __debug__
    discounts = [F(1, 40), F(1, 3), F(1, 2), F(3, 4), F(99, 100)]
    pairs = 0
    for degree, lam in product(range(3, 17), discounts):
        for r in range(1, 17):
            z, layer = formula(degree, lam, r)
            _, following = formula(degree, lam, r+1)
            assert z*layer[-1] <= following[-1] < layer[-1]
            assert (z*layer[-1] == following[-1]) == (degree == 4 and r == 1)
            pairs += 1
    for degree, lam in product([3, 4, 5, 6], [F(1, 2), F(3, 4)]):
        for r in (1, 2, 3):
            check_piece(degree, lam, r)
        check_influence(degree, lam, 3)
    count = sum(check_forcing(d, t) for d, t in
                product([3, 4], [F(1, 2), F(3, 4)]))
    print(f"OK: {pairs} interval comparisons, 24 pieces, 8 cores, "
          f"{count} source choices on 4 completed graphs")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions")
    main()
