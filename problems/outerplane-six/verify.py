"""Check a finite inductive certificate for ALL outerplane polygon sizes.

A mask is a subset of the palette. Colors 0,1,2,3 correspond to bits 1,2,4,8.
Each row of profiles.txt is k a b followed by the promised state numbers
10*t + [left mark in right set] + 2*[right mark in left set].
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path


def example():
    edges = [(i, i+1) for i in range(12)]+[(0, 12), (0, 2), (0, 3), (0, 4),
                                           (4, 6), (6, 8), (4, 8), (8, 12), (9, 12), (10, 12)]
    labels = [4, 1, 5, 3, 4, 3, 4, 3, 4, 3, 2, 4, 3, 0, 2, 1, 2, 1, 0, 2, 0, 1]
    return edges, labels


def check_example():
    edges, labels = example()
    degree = Counter(i for edge in edges for i in edge)
    assert len(set(edges)) == len(labels) == 22 and max(degree.values()) == 5
    assert set(degree) == set(range(13)) and set(labels) == set(range(6))
    for i, (a, b) in enumerate(edges):
        for j, (c, d) in enumerate(edges[:i]):
            assert not a < c < b < d and not c < a < d < b
            if {a, b} & {c, d}:
                assert labels[i] != labels[j]
    color = dict(zip(edges, labels))
    cycles = 0
    for a, b, c, d in combinations(range(13), 4):
        ring = {(a, b), (b, c), (c, d), (a, d)}
        if ring <= set(edges):
            assert len({color[e] for e in ring}) == 4
            cycles += 1
    print('13 vertices, 22 edges,', cycles, 'rainbow four-cycles')


def read(k):
    rows = {}
    for line in Path(__file__).with_name('profiles.txt').read_text().splitlines():
        size, a, b, *codes = map(int, line.split())
        if size == k:
            assert (a, b) not in rows and codes
            rows[a, b] = set(codes)
    assert rows[1, 1] == {10}
    assert set(rows) == {(1, 1)} | set(product(range(2, k), repeat=2))
    return rows


def check(k):
    profiles = read(k)
    bits = [1 << i for i in range(k)]
    domain = list(profiles)
    counts = Counter()

    @lru_cache(None)
    def sets(size, root=0):
        return [m for m in range(1 << k) if m.bit_count() == size and m & root == root]

    def code(a, b, i, j):
        return 10*(a & b).bit_count()+int(bool(i & b))+2*int(bool(j & a))

    def requirements(left, right):
        # A saturated endpoint makes this the top polygon. No later promise.
        if k in (left, right):
            return None
        return profiles[left, right]

    @lru_cache(None)
    def tables(side, root, other=0):
        """Possible endpoint sets. If joining a triangle, filter both marks."""
        if side == (1, 1):
            return [(root, root)]
        targets = profiles[side]
        common = {v//10 for v in targets}
        out = []
        for a in sets(side[0], root):
            for b in sets(side[1], root):
                if (a & b).bit_count() not in common:
                    continue
                if other:
                    forbidden = root | other | 1
                    if not any(code(a, b, i, j) in targets
                               for i in bits if i & a and not i & forbidden
                               for j in bits if i != j and j & b and not j & forbidden):
                        continue
                out.append((a, b))
        return out

    # Shape and realizability of the promises as color sets, before induction.
    for side in domain[1:]:
        possible = {code(a, b, 2, 4) for a in sets(side[0], 3) for b in sets(side[1], 5)}
        assert profiles[side] <= possible
        assert all(0 <= t % 10 <= 3 for t in profiles[side])

    @lru_cache(None)
    def compatible(first, second):
        return first[1]+second[0] <= k

    for p, q in product(domain, repeat=2):
        if not compatible(p, q):
            continue
        # Triangle with closing color 0 and sides colored 1 and 2.
        possible = set()
        for a, b in tables(p, 2, 4):
            if a & 1 or b & 4:
                continue
            for c, d in tables(q, 4, 2):
                if not (b & c or d & 1):
                    possible.add(code(a | 1, d | 1, 2, 4))
        required = requirements(p[0]+1, q[1]+1)
        assert possible and (required is None or required <= possible), (k, p, q)
        counts['triangle'] += 1

    @lru_cache(None)
    def first_two(p, q):
        # First and second side of a quadrilateral, with next side colored 3.
        return {(a, d) for a, b in tables(p, 2) if not (a & 1 or b & 4)
                for c, d in tables(q, 4) if not (b & c or d & 8)}

    @lru_cache(None)
    def last(r, blocked):
        return {f for e, f in tables(r, 8) if not (e & blocked or f & 1)}

    for p, q, r in product(domain, repeat=3):
        if not compatible(p, q) or not compatible(q, r):
            continue
        required = requirements(p[0]+1, r[1]+1)
        wanted = {v//10 for v in required} if required else None
        found = set()
        for a, d in first_two(p, q):
            found.update(1+(a & f).bit_count() for f in last(r, d))
            if found and (not wanted or wanted <= found):
                break
        assert found and (not wanted or wanted <= found), (k, p, q, r)
        counts['quadrilateral'] += 1

    # For a longer face keep only the endpoint intersection size in open chains.
    @lru_cache(None)
    def extend(a, b, t, q):
        # Use one representative pair of endpoint sets of sizes a,b with overlap t.
        left = (1 << a)-1
        right = (1 << t)-1 | (((1 << (b-t))-1) << a)
        assert right < 1 << k
        # The root of q can have any color in the intersection of its sets.
        overlaps = {v//10 for v in profiles[q]}
        return {(left & d).bit_count() for c in sets(q[0]) if not right & c
                for d in sets(q[1]) if (c & d).bit_count() in overlaps}

    steps = {side: {t//10 for t in profiles[side]} for side in domain}
    for length in (2, 3):
        new = {}
        for (a, b), overlaps in steps.items():
            for q in domain:
                if b+q[0] > k:
                    continue
                poss = set().union(*(extend(a, b, t, q) for t in overlaps))
                key = a, q[1]
                new[key] = new.get(key, poss) & poss
                counts['chain'] += 1
        assert set(new) == set(product(range(1, k), repeat=2))
        steps = new
    for (a, b), found in steps.items():
        assert found == set(range(max(0, a+b-k), min(a, b)+1))
    print(k, 'colors,', sum(map(len, profiles.values())), 'states,', dict(counts))
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check_example()
    total = sum((check(k) for k in (6, 7, 8)), Counter())
    print('Checked', sum(total.values()), 'local cases.')
