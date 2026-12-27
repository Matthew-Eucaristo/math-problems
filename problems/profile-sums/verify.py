"""Profile witnesses and independent searches, standard Python 3.10+."""

from functools import cache
from itertools import combinations, permutations
from math import gcd


def divisors(n):
    return [d for d in range(2, n) if n % d == 0]


def antichains(n):
    ds = divisors(n)
    for s in range(len(ds) + 1):
        for keys in combinations(ds, s):
            if all(b % a for a, b in combinations(keys, 2)):
                yield keys


def expected(n, keys):
    return {d for d in divisors(n) if any(d % a == 0 for a in keys)}


def witness(n, keys):
    """n = 2pq for distinct odd primes p < q, with keys an antichain."""
    ds = divisors(n)
    p, q = [d for d in ds if d % 2][:2]
    assert p * q * 2 == n and len(ds) == 6
    if keys == (2, p):
        return None
    if not keys:
        return tuple(range(n, 0, -1))
    if len(keys) == 1:
        size = n // keys[0]
        return tuple(
            x for top in range(n, 0, -size) for x in range(top - size + 1, top + 1)
        )
    if keys == (2, p, q):
        return tuple(range(1, n + 1))
    if keys == (2 * p, 2 * q, p * q):
        m = n // 2
        return (m + 2, m, *range(m + 3, n + 1), *range(1, m), m + 1)
    a, b = keys
    g = gcd(a, b)
    if g > 1:
        B = n // g
        return tuple(
            base + x for base in range(n - B, -1, -B) for x in (2, 1, *range(3, B + 1))
        )
    # Swap the order of two adjacent value intervals at each cut.
    t = n // (a * b)
    h = a * t
    size = b * t
    rows = [list(range(top - size + 1, top + 1)) for top in range(n, 0, -size)]
    for i in range(1, a):
        r = (i * b % a) * t
        portion = rows[i][-(h - r) :] + rows[i - 1][:r]
        assert portion == list(range(portion[0], portion[0] + h))
        rows[i - 1][:r] = portion[:r]
        rows[i][-(h - r) :] = portion[r:]
    return tuple(x for row in rows for x in row)


def partition(w, k):
    """Backtrack on entries in position order, returning chains of indices or None."""
    n = len(w)
    assert n % k == 0
    m = n // k
    # A box remembers the bit mask of compatible future positions.
    later = [sum(1 << j for j in range(i + 1, n) if x < w[j]) for i, x in enumerate(w)]

    @cache
    def solve(i, boxes):
        if i == n:
            return ()
        for j, (free, last) in enumerate(boxes):
            if not free or not (last & (1 << i)) or (j and boxes[j] == boxes[j - 1]):
                continue
            new = (free - 1, later[i] if free > 1 else 0)
            nxt = tuple(
                sorted(
                    (a, b & ~(1 << i)) for a, b in boxes[:j] + boxes[j + 1 :] + (new,)
                )
            )
            if any(a > b.bit_count() for a, b in nxt):
                continue
            rest = solve(i + 1, nxt)
            if rest is not None:
                return (j,) + rest
        return None

    boxes = ((m, (1 << n) - 1),) * k
    steps = solve(0, boxes)
    solve.cache_clear()
    if steps is None:
        return None
    active = [(box, []) for box in boxes]
    for i, j in enumerate(steps):
        (free, _), group = active.pop(j)
        group.append(i)
        active = [((a, b & ~(1 << i)), g) for (a, b), g in active]
        active.append(((free - 1, later[i] if free > 1 else 0), group))
        active.sort(key=lambda pair: pair[0])
    return [group for _, group in active]


def check_groups(w, groups):
    assert sorted(i for group in groups for i in group) == list(range(len(w)))
    for group in groups:
        assert len(group) * len(groups) == len(w)
        assert group == sorted(group, key=w.__getitem__) == sorted(group)


def combine(w, parts):
    """Construct a root with as many classes as the sum of the supplied counts."""
    d = sum(map(len, parts))
    n = len(w)
    if not d or n % d:
        raise ValueError("Need a positive sum dividing the length")
    m = n // d
    slots = []
    for groups in parts:
        check_groups(w, groups)
        for group in groups:
            slots.extend([group] * m)
    owner = [None] * n

    def assign(slot, seen):
        for i in slots[slot]:
            if i in seen:
                continue
            seen.add(i)
            if owner[i] is None or assign(owner[i], seen):
                owner[i] = slot
                return True
        return False

    for slot in range(n):
        if not assign(slot, set()):
            raise AssertionError("Unmatched slot")
    result = [[] for _ in range(d)]
    for i, slot in enumerate(owner):
        result[slot // m].append(i)
    check_groups(w, result)
    return result


def verify():
    searches = matches = profiles = small = 0
    for n in (30, 42):
        accepted = 0
        for keys in antichains(n):
            w = witness(n, keys)
            if w is None:
                continue
            assert sorted(w) == list(range(1, n + 1))
            good = {}
            for d in divisors(n):
                part = partition(w, d)
                if part is not None:
                    check_groups(w, part)
                    good[d] = part
                searches += 1
            assert set(good) == expected(n, keys), (n, keys, set(good))
            if 2 in good:
                for p, partition_p in good.items():
                    if p % 2:
                        for q in divisors(n):
                            if q % 2 and q > p:
                                combine(w, [partition_p] + [good[2]] * ((q - p) // 2))
                                matches += 1
            accepted += 1
        assert len(list(antichains(n))) == 18 and accepted == 17
        profiles += accepted
    for n in range(2, 9):
        ds = divisors(n)
        for w in permutations(range(1, n + 1)):
            roots = [d for d in ds if partition(w, d) is not None]
            # Compute additive closure without requiring intermediate divisors.
            sums = {0}
            for total in range(1, n):
                if any(total - d in sums for d in roots):
                    sums.add(total)
            assert sums.intersection(ds) == set(roots)
            small += 1
    print(
        profiles,
        "witness profiles,",
        searches,
        "decisions,",
        matches,
        "matched partitions,",
        small,
        "small permutations",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    verify()
