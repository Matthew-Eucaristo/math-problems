"""Check the weighted expansion coefficient by coefficient, with integer arithmetic."""
from collections import Counter, defaultdict
from itertools import combinations, product


def triangles(n):
    """Generate by interlacing, independently of the component construction."""
    def extend(rows, right, special):
        last = rows[0]
        if len(last) == 1:
            yield rows, (right, special)
            return
        intervals = list(zip(last, last[1:]))
        for row in product(*(range(a, b+1) for a, b in intervals)):
            if len(set(row)) != len(row):
                continue
            add_r = sum(t == b for t, (a, b) in zip(row, intervals))
            add_s = sum(a < t < b for t, (a, b) in zip(row, intervals))
            yield from extend((row,)+rows, right+add_r, special+add_s)
    yield from extend((tuple(range(1, n+1)),), 0, 0)


def threshold_mask(rows, keys):
    return sum(1 << i for i, (r, j, k) in enumerate(keys) if rows[r][j] >= k)


def blocks(mask, keys, n):
    """Find components using tetrahedral order, with zero-based row and column."""
    def coords(i):
        r, j, k = keys[i]
        return j, r-j, k-j-2, n-r-k+j

    def comparable(i, j):
        x, y = coords(i), coords(j)
        a, b, c, d = (s-t for s, t in zip(x, y))
        return min(a, d, -b, -c) >= 0 or max(a, d, -b, -c) <= 0

    remaining = {i for i in range(len(keys)) if mask >> i & 1}
    out = []
    while remaining:
        group = [remaining.pop()]
        for i in group:
            more = {j for j in remaining if comparable(i, j)}
            group.extend(more)
            remaining -= more
        out.append(group)
    return out


def contacts(lo, hi, components, keys):
    owner = {}
    for number, part in enumerate(components):
        for i in part:
            pos = keys[i][:2]
            assert owner.setdefault(pos, number) == number
    edges = []
    base_u = base_v = 0
    for r in range(len(lo)-1):
        for j in range(r+1):
            slots = 2
            for right in (0, 1):
                a, b = (r, j), (r+1, j+right)
                if right == 0:
                    a, b = b, a
                x, y = owner.get(a), owner.get(b)
                if x is not None and y is not None and x != y:
                    assert hi[a[0]][a[1]] <= lo[b[0]][b[1]]
                    if hi[a[0]][a[1]] == lo[b[0]][b[1]]:
                        edges.append((x, y, right))
                        slots -= 1
                else:
                    eq = sum(t[a[0]][a[1]] == t[b[0]][b[1]] for t in (lo, hi))
                    base_u += right*eq
                    slots -= eq
            assert slots >= 0
            base_v += slots
    return base_u, base_v, edges


def expansion(count, a, b, edges):
    """Expand w + (v-w) [same] by choosing constant, +v or -w on each edge."""
    result = defaultdict(Counter)
    for flags in product((0, 1, 2), repeat=len(edges)):
        labels = list(range(count))
        u, v, sign = a, b, 1
        for (s, t, right), flag in zip(edges, flags):
            u += right * (flag != 1)
            v += flag == 1
            if flag:
                sign *= 1 if flag == 1 else -1
                labels = [labels[s] if x == labels[t] else x for x in labels]
        mult = sign * 2**(len(set(labels))-1)
        for i in range(count):
            for j in range(i, count):
                if labels[i] == labels[j]:
                    result[i, j][u, v] += mult
    return result


def check(n):
    keys = [(r, j, k) for r in range(n-1) for j in range(r+1)
            for k in range(j+2, j+n-r+1)]
    data = {threshold_mask(t, keys): (t, power) for t, power in triangles(n)}
    assert len(data) == {3: 7, 4: 42, 5: 429}[n]
    # Direct determinant. An unordered pair contributes once, with sign
    # positive if both boundary bits belong to the same member.
    pairs = defaultdict(list)
    for (s, (_, (u, v))), (t, (_, (x, y))) in combinations(data.items(), 2):
        if (s ^ t).bit_count() >= 2:
            pairs[s & t, s | t].append((s, u+x, v+y))
    checks = active = parallel = 0
    for (h, top), terms in pairs.items():
        c = blocks(top ^ h, keys, n)
        assert len(terms) == 2**(len(c)-1)
        u, v, edges = contacts(data[h][0], data[top][0], c, keys)
        active += bool(edges)
        parallel += len({tuple(sorted(e[:2])) for e in edges}) < len(edges)
        rhs = expansion(len(c), u, v, edges)
        for i, part in enumerate(c):
            for j in range(i, len(c)):
                for x in part:
                    for y in c[j]:
                        if i == j and x >= y:
                            continue
                        lhs = Counter()
                        for s, r, z in terms:
                            lhs[r, z] += 1 if ((s >> x) ^ (s >> y)) & 1 == 0 else -1
                        assert lhs == rhs[i, j], (n, h, top, x, y, lhs, rhs[i, j])
                        checks += 1
    if n == 3:
        a, b, c, d = (keys.index(t) for t in [(0,0,2),(1,1,3),(0,0,3),(1,0,2)])
        ab = 2**a + 2**b
        assert sorted((x,y) for _,x,y in pairs[0,ab]) == [(1,1),(2,0)]
        assert data[ab][1] == (1,1) and data[15][1] == (3,0)
        assert sorted((x,y) for _,x,y in pairs[ab,15]) == [(4,0),(4,1)]
    print(n, 'rows,', len(data), 'triangles,', len(pairs), 'intervals,', active,
          'with edges,', parallel, 'with parallel edges,', checks, 'coefficient checks')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions')
    for n in range(3, 6):
        check(n)
