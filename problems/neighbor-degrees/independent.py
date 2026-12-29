"""An exhaustive five-vertex check using permutation determinants."""
from itertools import combinations, permutations
from math import prod


def determinant(matrix):
    d = len(matrix)
    total = 0
    for p in permutations(range(d)):
        inversions = sum(p[i] > p[j] for i in range(d) for j in range(i+1, d))
        total += (-1)**inversions * prod(matrix[i][p[i]] for i in range(d))
    return total


def check(g):
    degrees = list(map(len, g))
    for a in sorted(set(degrees)):
        others = sorted(set(degrees) - {a})
        powers = {b: (a+1)**i for i, b in enumerate(others)}
        for v, nbrs in enumerate(g):
            if degrees[v] != a:
                continue
            facing = [degrees[w] for w in nbrs if degrees[w] != a]
            code = sum(powers[b] for b in facing)
            decoded = []
            t = code
            for b in others:
                t, mult = divmod(t, a+1)
                decoded.extend([b] * mult)
            decoded.extend([a]*(a-len(decoded)))
            assert t == 0 and sorted(decoded) == sorted(degrees[w] for w in nbrs)

            # Multiply each row of the limiting matrix by the corresponding
            # power of the base to clear all denominators. Its determinant
            # should be C^(j-1)*(C-code).
            for C in (1, 11, 101):
                block = [[C*(i == j) - powers[b] for j in range(len(facing))]
                         for i, b in enumerate(facing)]
                assert C*determinant(block) == C**len(facing)*(C-code)


if __name__ == "__main__":
    tested = 0
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            g = [[] for _ in range(n)]
            for j, (x, y) in enumerate(edges):
                if mask >> j & 1:
                    g[x].append(y)
                    g[y].append(x)
            if all(g):
                check(g)
                tested += 1
    print(tested, "labelled graphs without isolates")
