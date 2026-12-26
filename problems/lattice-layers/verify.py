"""Exact rank-3 unranking, rank-4 Burnside counts and independent poset tests."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, lcm
from pathlib import Path
import sys


def compare(key, expected):
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])/'seq'/key[:4]/(key+'.seq')
        text = ''.join(s.split()[2] for s in path.read_text().splitlines()
                       if s[:3] in ('%S ', '%T ', '%U '))
        values = list(map(int, text.split(',')))
        assert values and expected[:len(values)] == values, key
        print(key, len(values), "export terms matched")



def linear_families(m):
    blocks = [s for s in range(1, 1 << m) if s.bit_count() >= 2]

    def extend(prefix, rest):
        yield prefix
        for j, s in enumerate(rest):
            tail = [t for t in rest[j+1:] if (s & t).bit_count() <= 1]
            yield from extend(prefix + (s,), tail)
    return list(extend((), blocks))


def missing(m, family):
    return tuple(int(not any(s >> i & 1 for s in family)) for i in range(m))


def cost(m, family):
    return len(family) + sum(missing(m, family))


def act(p, family):
    return tuple(sorted(sum(1 << p[i] for i in range(len(p)) if s >> i & 1)
                        for s in family))


def cycles(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i not in seen:
            start = len(seen)
            while i not in seen:
                seen.add(i)
                i = p[i]
            lengths.append(len(seen) - start)
    return tuple(sorted(lengths))


def compatible(m, left, right):
    def test(low, high):
        for s in low:
            touched = [t for t in high if s & t]
            for i in range(m):
                if not s >> i & 1 and sum(t >> i & 1 for t in touched) > 1:
                    return False
        for s, u in combinations(low, 2):
            if not s & u and sum(bool(t & s) and bool(t & u) for t in high) > 1:
                return False
        return True
    return test(left, right) and test(right, left)


@cache
def samples(weights, residue):
    # First d values on one residue class determine its polynomial.
    d, period = len(weights), lcm(*weights)
    table = [1] + [0] * (residue + period * (d - 1))
    for w in weights:
        for n in range(w, len(table)):
            table[n] += table[n-w]
    row = table[residue::period]
    diffs = []
    while row:
        diffs.append(row[0])
        row = [y-x for x, y in zip(row, row[1:])]
    return diffs


def ways(weights, n):
    if n < 0:
        return 0
    if not weights:
        return int(n == 0)
    k, r = divmod(n, lcm(*weights))
    return sum(comb(k, j) * a for j, a in enumerate(samples(weights, r)))


def burnside(m, bound):
    fs = linear_families(m)
    r3, r4, types = Counter(), Counter(), {}
    for p in permutations(range(m)):
        lengths = cycles(p)
        fixed = [f for f in fs if act(p, f) == f]
        single = Counter(cost(m, f) for f in fixed)
        both = Counter((cost(m, f), cost(m, g)) for f in fixed for g in fixed
                       if compatible(m, f, g))
        assert types.setdefault(lengths, (single, both)) == (single, both)
    for lengths, mult in Counter(map(cycles, permutations(range(m)))).items():
        single, both = types[lengths]
        extras = [ways(lengths, n) for n in range(bound+1)]
        for r, count in single.items():
            for a in range(r, bound+1):
                r3[a] += mult * count * extras[a-r]
        for (r, s), count in both.items():
            for a in range(r, bound+1):
                for c in range(s, bound+1):
                    r4[c, a] += mult * count * extras[a-r] * extras[c-s]
    for counts in (r3, r4):
        for key in counts:
            assert counts[key] % factorial(m) == 0
            counts[key] //= factorial(m)
    return r3, r4, types


@cache
def strata(m):
    # A stratum fixes the nonsingletons and the ordered equality pattern of extras.
    group = list(permutations(range(m)))
    result = []
    for f in linear_families(m):
        if f != min(act(p, f) for p in group):
            continue
        stabilizer = [p for p in group if act(p, f) == f]
        for d in range(1, m+1):
            for b in product(range(d), repeat=m):
                if len(set(b)) < d:
                    continue
                if any(tuple(b[j] for j in p) < b for p in stabilizer):
                    continue
                weights = tuple(sum(k >= j for k in b) for j in range(d))
                result.append((f, b, weights, cost(m, f) + sum(b)))
    return result


def unrank(m, a, index):
    """One-based rank. Return masks of large neighborhoods and singleton counts."""
    if min(m, a, index) < 1:
        raise ValueError("positive inputs required")
    for f, b, weights, base in strata(m):
        n = a - base
        size = ways(weights, n)
        if index > size:
            index -= size
            continue
        levels = []
        while weights:
            w = weights[0]
            lo, hi = 0, n // w + 1
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if ways(weights, n - w * mid) >= index:
                    lo = mid
                else:
                    hi = mid
            index -= ways(weights, n - w * (lo + 1))
            n -= w * lo
            levels.append((levels[-1] + 1 if levels else 0) + lo)
            weights = weights[1:]
        assert index == 1 and n == 0
        return f, tuple(v + levels[j] for v, j in zip(missing(m, f), b))
    raise IndexError("rank exceeds the number of lattices")


# Independent test. Use complete incidence multisets including repeated large
# sets. Adjoin the extrema and check joins and meets directly in the order.
def lattice(m, left, right):
    layers = [len(left), m] + ([] if right is None else [len(right)])
    top = sum(layers) + 1
    up = [{i, top} for i in range(top+1)]
    up[0] = set(range(top+1))
    start = len(left)+1
    for j in range(m):
        if right is not None:
            for i, t in enumerate(right):
                if t & (1 << j):
                    up[start+j].add(start+m+i)
        for i, s in enumerate(left):
            if s & (1 << j):
                up[1+i].update(up[start+j])
    down = [{i for i in up[0] if j in up[i]} for j in up[0]]
    for cones in (up, down):
        for x, y in combinations(cones, 2):
            if x & y not in cones:
                return False
    return True


def canonical(m, left, right):
    # Independently permute incidence columns as Boolean vectors.
    def columns(f, p):
        return tuple(sorted(tuple(bool(mask & (1 << j)) for j in p) for mask in f))
    return min((columns(left, p), columns(right, p)) for p in permutations(range(m)))


def brute(m, bound, r3, r4):
    covers = {}
    for a in range(1, bound+1):
        covers[a] = [f for f in combinations_with_replacement(range(1, 1 << m), a)
                     if all(any(s & 1 << i for s in f) for i in range(m))]
        expected = {canonical(m, f, ()) for f in covers[a] if lattice(m, f, None)}
        generated = set()
        for i in range(1, r3[a]+1):
            f, counts = unrank(m, a, i)
            row = f + tuple(1 << j for j, t in enumerate(counts) for _ in range(t))
            generated.add(canonical(m, row, ()))
        assert expected == generated and len(expected) == r3[a]
        try:
            unrank(m, a, r3[a]+1)
        except IndexError:
            pass
        else:
            raise AssertionError("out-of-range rank accepted")
    tested = 0
    for a, c in product(covers, repeat=2):
        expected = set()
        for f, g in product(covers[a], covers[c]):
            ok = lattice(m, f, g)
            large = tuple(tuple(s for s in side if s.bit_count() > 1) for side in (f, g))
            linear = all(all((s & t).bit_count() <= 1 for s, t in combinations(side, 2))
                         for side in large)
            assert ok == (linear and compatible(m, *large))
            tested += 1
            if ok:
                expected.add(canonical(m, f, g))
        assert len(expected) == r4[c, a]
    return tested


def rank_three_test(r3):
    c = (0, 13, 8, -45, 40, -19, 0, -5, 8, -27, 40, -37)
    numerator = [0, 1, 3, 8, 17, 21, 21, 16, 7, 3]
    denominator = [1, -1, -1, 0, 0, 2, 0, 0, -1, -1, 1]
    for n in range(48):
        assert 144*r3[n] == 97*n**3 - 120*n**2 + (132+9*(n%2))*n + 2*c[n%12]
        assert sum(d*r3[n-i] for i, d in enumerate(denominator)) == (
            numerator[n] if n < len(numerator) else 0)
    compare("A322599", [r3[n] for n in range(1, 42)])
    a = 10**12
    total = sum(ways(w, a-base) for _, _, w, base in strata(4))
    assert 144*total == 97*a**3 - 120*a**2 + 132*a + 2*c[a%12]
    for i in (1, total//2, total):
        f, singleton = unrank(4, a, i)
        assert len(f)+sum(singleton) == a
    print("Rank 3: 48 coefficients, plus compressed unranking at", a, "atoms")


if __name__ == "__main__":
    tested = 0
    for m in range(1, 5):
        r3, r4, types = burnside(m, 47 if m == 4 else 5)
        print("Middle size", m, "compatible labeled cores", sum(types[(1,)*m][1].values()))
        print([[r4[c, a] for a in range(1, 6)] for c in range(1, 6)])
        tested += brute(m, 4 if m <= 3 else 2, r3, r4)
        if m == 4:
            for k, (single, _) in types.items():
                print(k, sorted(single.items()))
            rank_three_test(r3)
    print("Checked all joins and meets against the gluing test on", tested, "pairs")
