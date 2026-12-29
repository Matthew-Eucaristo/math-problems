"""A second search on degree triples, then neighborhood types, for a=6..9."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

COLORS = range(3)


def eliminate(n, a, sizes):
    L = n-2*a-1
    heavy = n-a-1
    types = [i for i in range(4) if sizes[i]]
    triples = [(x, y, n-1-x-y) for x in range(n) for y in range(n-x)]
    degrees = {s: [d for d in triples if all((d[c] >= heavy) == (c == s) for c in COLORS)]
               for s in types}

    # A light vertex needs L units for each other light vertex. A direct
    # neighbor contributes L there and can supply paths to other targets.
    while True:
        upper = {(s, c): max(d[c] for d in degrees[s]) for s in types for c in COLORS}
        changed = False
        for s in types:
            for c in COLORS:
                if c == s:
                    continue
                reach = sorted((upper[t, c]-1+L*(t != c) for t in types
                                for _ in range(sizes[t]-(s == t))), reverse=True)
                need = L*(n-sizes[c]-1)
                keep = [d for d in degrees[s] if sum(reach[:d[c]]) >= need]
                if not keep:
                    return 'degrees'
                if keep != degrees[s]:
                    changed = True
                    degrees[s] = keep
        if not changed:
            break

    def rows(s):
        # Choose the two color columns with the smallest degree bounds.
        # For a heavy vertex they are the two non-own colors.
        i, j, k = sorted(COLORS, key=lambda c: upper[s, c])
        assert k == s or s == 3
        slots = tuple(v-(s == t) for t, v in enumerate(sizes))

        def reaches(c, x):
            return c == s or sum(x[t]*(upper[t, c]-1+L*(t != c)) for t in types) >= L*(n-sizes[c]-1)

        def columns(c):
            allowed = {d[c] for d in degrees[s]}
            result = {d: [] for d in allowed}
            for x in product(*(range(min(m, upper[s, c])+1) for m in slots)):
                if sum(x) in allowed and reaches(c, x):
                    result[sum(x)].append(x)
            return result

        first, second = columns(i), columns(j)
        for d in degrees[s]:
            for x in first[d[i]]:
                for y in second[d[j]]:
                    if L*(d[i]-x[j]+d[j]-y[i]) > d[i]*d[j]-x[j]*y[i]:
                        continue
                    z = tuple(v-p-q for v, p, q in zip(slots, x, y))
                    if min(z) >= 0 and reaches(k, z):
                        record = [None]*3
                        record[i], record[j], record[k] = x, y, z
                        yield tuple(record)

    tables = {}
    for s in types:
        tables[s] = list(rows(s))
        if not tables[s]:
            return 'local tables'

    while True:
        cap = {}
        for s in types:
            for c in COLORS:
                if c == s:
                    continue
                for t in types:
                    # The intermediate vertex of type t must have a c-edge
                    # to a vertex of type s, namely our starting vertex.
                    reach = [sum(m[c])-m[c][c]-1 + L*(t != c)
                             for m in tables[t] if m[c][s]]
                    cap[s, c, t] = max(reach, default=-1)

        def covers(s, m):
            for c in COLORS:
                if c == s:
                    continue
                if any(m[c][t] and cap[s, c, t] < 0 for t in types):
                    return False
                if sum(m[c][t]*cap[s, c, t] for t in types) < L*(n-sizes[c]-1):
                    return False
            return True

        smaller = {s: [m for m in tables[s] if covers(s, m)] for s in types}
        if not all(smaller.values()):
            return 'capacity'
        if smaller == tables:
            break
        tables = smaller

    for s in types:
        for t in types:
            if s == t:
                continue
            for c in COLORS:
                low = sizes[s] * min(m[c][t] for m in tables[s])
                high = sizes[t] * max(m[c][s] for m in tables[t])
                if low > high:
                    return 'edge balance'
    raise AssertionError((n, sizes))


def light(n, a):
    L = n-2*a-1
    N = n-1
    upper = N-4*L
    return {
        p for p in combinations_with_replacement(range(max(0, upper+1)), 3)
        if sum(p) == N and all(d*(upper-1) >= L*(N-d) for d in p)
        and all(x*y >= L*(x+y) for x, y in combinations(p, 2))}


def run():
    for a, n, count in ((6, 15, 173), (7, 18, 273), (8, 20, 357), (9, 22, 457)):
        stats = Counter()
        for h in combinations_with_replacement(range(n+1), 3):
            if 1 <= sum(h) <= n:
                stats[eliminate(n, a, h+(n-sum(h),))] += 1
        assert sum(stats.values()) == count
        print('a =', a, dict(stats), flush=True)
        p = light(n, a)
        if a == 6:
            assert p == {(4, 4, 6), (4, 5, 5)}
            assert max(sum(d*(d-1) for d in triple) for triple in p) < 4*(n-1)
        elif a == 9:
            assert p == {(6, 6, 9), (6, 7, 8), (7, 7, 7)}
            # Total two-step supply minus the forced local minimum.
            def slack(triple):
                return sum(d*(d-1) - max(5*d, 3*(21-d)) for d in triple)
            assert [slack(triple) for triple in sorted(p)] == [-3, 1, 0]
        else:
            assert not p


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    run()
