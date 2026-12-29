"""Finite checks for the two connected families. Standard library, Python >=3.10."""
from itertools import combinations, product


def graph(n, edges):
    adj = [0] * n
    for i, j in edges:
        assert i != j and not adj[i] & (1 << j)
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return adj


def bits(vertices):
    return sum(1 << i for i in set(vertices))


def minimal(adj):
    # Proper subsets are smaller integers, hence tested first.
    found = []
    for f in range(1, 1 << len(adj)):
        outside = ((1 << len(adj)) - 1) ^ f
        while outside:
            v = outside & -outside
            if (adj[v.bit_length()-1] & f).bit_count() == 1:
                break
            outside -= v
        else:
            if not any(m & f == m for m in found):
                found.append(f)
    return set(found)


def check_hub(adj):
    n = len(adj)
    assert all(adj)
    hub = 1 << n
    extended = [v | hub for v in adj] + [7*hub-1, hub, hub]
    old = minimal(adj)
    assert minimal(extended) == old | {6*hub}
    return old


def certify(forts, weights, packing, denominator, value):
    # All weights and the common objective are scaled by denominator.
    assert min(weights) >= 0 and sum(weights) == value
    for f in forts:
        assert sum(w for i, w in enumerate(weights) if f >> i & 1) >= denominator
    assert sum(packing.values()) == value and min(packing.values()) > 0
    assert all(f in forts for f in packing)
    for i in range(len(weights)):
        assert sum(w for f, w in packing.items() if f >> i & 1) <= denominator


def base_d():
    edges, pack = [], {}
    for first in (1, 9):
        edges.append((first, first+4))
        for a, other in ((first, first+4), (first+4, first)):
            p, b, c = a+1, a+2, a+3
            edges += [(a,p), (a,b), (b,c), (0,a), (0,c)]
            pack[bits([a,c,p,other+1])] = 4
            pack[bits([other,other+3,other+1,b,c])] = 4
    pack[bits([0,3,7,11,15])] = 8
    forts = check_hub(graph(17, edges))
    certify(forts, [0]+[0,5,3,2]*4, pack, 12, 40)
    print("D:", len(forts), "minimal forts, fractional value 10/3")


def base_e():
    a,b,c,x1,x2,x3,y1,y2,y3,u,v = range(11)
    edges = [(a,b),(b,c),(a,c),(a,u),(b,v),(a,x1),(x1,x2),(x2,x3),(x3,c),
             (b,y1),(y1,y2),(y2,y3),(y3,c)]
    forts = check_hub(graph(11, edges))
    pack = {bits(f): 1 for f in [(a,u,v,x2,x3), (b,u,v,y2,y3),
                                 (c,x1,y1,x2,y2), (c,x1,y1,x3,y3)]}
    certify(forts, [2*int(i in (u,x1)) for i in range(11)], pack, 2, 4)
    assert all(f & g for f, g in combinations(forts, 2))
    print("E:", len(forts), "minimal forts, fractional value 2, disjoint packing 1")


def nullity(matrix):
    rows = [r[:] for r in matrix]
    k = 0
    for col in range(len(rows)):
        pivot = next((i for i in range(k, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(k+1, len(rows)):
            coeff = rows[i][col]*rows[k][col]  # each unit mod 3 is self-inverse
            rows[i] = [(a-coeff*b) % 3 for a,b in zip(rows[i], rows[k])]
        k += 1
    return len(rows)-k


def small_matrices():
    best = 0
    for diag in product(range(3), repeat=5):
        for entries in product([1,2], repeat=5):
            mat = [[0]*5 for _ in diag]
            for i, d in enumerate(diag):
                mat[i][i] = d
            for (i,j), x in zip([(0,1),(0,2),(1,2),(2,3),(2,4)], entries):
                mat[i][j] = mat[j][i] = x
            bound = nullity([r[:2] for r in mat[:2]]) + 1
            size = nullity(mat)
            assert size <= bound
            if diag[3:] == (0,0):
                assert size == bound
            best = max(best, size)
    assert best == 2
    print("7,776 matrices over F3, maximum nullity 2")


if __name__ == "__main__":
    base_d()
    base_e()
    count = 0
    for n in range(2,5):
        possible = list(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            adj = graph(n, [e for j,e in enumerate(possible) if mask >> j & 1])
            if all(adj):
                check_hub(adj + [v << n for v in adj])
                count += 1
    print(count, "doubled graphs checked")
    small_matrices()
