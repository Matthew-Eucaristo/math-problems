"""Small exact tests of the alternative row factor and the entropy switch."""
from itertools import combinations, permutations, product
from math import factorial

H, L = 201, 200
P = H**3 + 3*H*L**2 + 2*L**3


def check_max(n):
    # Complete missing entries to full rows first (n>=3). Ordering rows
    # lexicographically avoids repeating equivalent matrices.
    rows = []
    for h in range(n):
        for a, b in combinations([i for i in range(n) if i != h], 2):
            rows.append(((1 << h, H), (1 << a, L), (1 << b, L)))
    best = checked = 0

    def visit(depth, start, terms):
        nonlocal best, checked
        if depth == n:
            checked += 1
            best = max(best, terms.get((1 << n)-1, 0))
            return
        for k in range(start, len(rows)):
            nxt = {}
            for mask, total in terms.items():
                for bit, wt in rows[k]:
                    if not mask & bit:
                        nxt[mask | bit] = nxt.get(mask | bit, 0) + total * wt
            visit(depth+1, k, nxt)

    visit(0, 0, {0: 1})
    assert best**3 <= P**n
    if n == 3:
        assert best == P
    print(n, checked, "weighted row multisets, maximum", best)


def check_switch(n):
    # Each support has three columns, but the column degrees can differ.
    supports = list(map(frozenset, combinations(range(n), 3)))
    tested = 0
    for rows in product(supports, repeat=n):
        if any(rows.count(r) >= 3 for r in rows):
            continue
        orderings = [m for m in permutations(range(n)) if all(m[i] in r for i, r in enumerate(rows))]
        if not orderings:
            continue
        tested += 1
        good = bad = 0
        images = {}
        for m in orderings:
            for u in range(n):
                x, y = [v for v in range(n) if v != u and m[v] in rows[u]]
                if m[u] not in rows[x] or m[u] not in rows[y]:
                    bad += 1
                    continue
                good += 1
                v, w = (x, y) if m[y] not in rows[x] else (y, x)
                changed = list(m)
                changed[u], changed[v] = m[v], m[u]
                changed = tuple(changed)
                assert changed in orderings
                assert changed[v] in rows[w] and changed[w] not in rows[v]
                assert changed[u] in rows[v]
                key = (changed, w)
                images[key] = images.get(key, 0)+1
        assert good <= 4*bad and max(images.values(), default=0) <= 4
        # Degree-three permanent bound before perturbing the weights.
        assert len(orderings)**60 * 3**n <= factorial(3)**(20*n) * 2**n
    print(n, tested, "support matrices with a matching and no complete triple")


if __name__ == "__main__":
    assert 2*H**60 < 3*L**60
    assert H**2*(H+L) > H**3+H*L**2
    for size in (3, 4, 5):
        check_max(size)
    for size in (4, 5):
        check_switch(size)
