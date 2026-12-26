"""Exact heterogeneous activities checked by enumerating the enlarged hypergraph."""
from fractions import Fraction
from itertools import product
from math import prod


def direct(vertices, edges, z):
    value = 0
    for mask in range(1 << len(vertices)):
        selected = {v for i, v in enumerate(vertices) if mask >> i & 1}
        if all(len(selected & e) <= 1 for e in edges):
            value += prod(z[v] for v in selected)
    return value


def check(n, edges, sizes):
    grown = edges.copy()
    m = n
    branches = [[] for _ in range(n)]
    for i, pattern in enumerate(sizes):
        for size in pattern:
            new = set(range(m, m+size))
            m += size
            branches[i].append(new)
            grown.append(new | {i})
    for z in ([1]*m, list(range(1, m+1)), [Fraction(i+1, i+2) for i in range(m)]):
        p = [prod(1 + sum(z[v] for v in e) for e in es) for es in branches]
        q = [Fraction(z[i], p[i]) for i in range(n)]
        answer = prod(p) * direct(range(n), edges, q)
        assert answer == direct(range(m), grown, z)

        def messages(v, parent):
            a, b = p[v], z[v]
            for edge in edges:
                if edge == parent or v not in edge:
                    continue
                zero, one = 1, 0
                for w in edge - {v}:
                    absent, present = messages(w, edge)
                    zero, one = zero*absent, one*absent + zero*present
                a *= zero + one
                b *= zero
            return a, b

        assert sum(messages(0, None)) == answer


if __name__ == '__main__':
    count = 0
    for patterns in product([(), (1,), (2,), (1, 1)], repeat=3):
        check(3, [{0, 1}, {1, 2}], patterns)
        count += 1
    check(6, [{0, 1, 2}, {1, 3}, {1, 4, 5}], [(1, 2), (), (1,), (), (2,), ()])
    print(f'{3*(count+1)} weighted comparisons including a mixed-size hypertree')
