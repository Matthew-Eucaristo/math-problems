"""Compare the two-copy test with a direct finite box in the infinite lift."""
from collections import Counter

DIR = (1, 1j, -1, -1j)


def once(path):
    seen = set()
    for i, z in enumerate(path):
        if z in seen or sum(z + e in seen for e in DIR) != int(i > 0):
            return False
        seen.add(z)
    return True


def lift(path):
    v, n = path[-1], len(path) - 1
    if not v:
        return False
    # For a collision or contact, |k|*|v|_1 <= |p_i-p_j|_1+1 <= n.
    limit = n // int(abs(v.real) + abs(v.imag))
    for k in range(1, limit + 1):
        for j, z in enumerate(path[:-1]):
            for i, u in enumerate(path[:-1]):
                diff = u - z - k*v
                if abs(diff.real) + abs(diff.imag) <= 1 and k*n+j-i != 1:
                    return False
    return True


def visit(path, counts, depth):
    v, n = path[-1], len(path) - 1
    twice = once(path + [u + v for u in path[1:]])
    assert twice == lift(path), path
    counts[n, twice] += 1
    if n < depth:
        for e in DIR:
            q = v + e
            if q not in path and sum(q + d in path for d in DIR) == 1:
                visit(path + [q], counts, depth)


if __name__ == "__main__":
    assert once([0, 1, 1+1j, 1+2j, 2j])
    counts = Counter()
    visit([0, 1], counts, 12)
    assert counts[1, True] == 1 and counts[3, True] == 7
    for n in range(1, 13):
        print(n, sum(counts[n, b] for b in (False, True)), counts[n, True])
    print("First step east, total", sum(counts.values()))
