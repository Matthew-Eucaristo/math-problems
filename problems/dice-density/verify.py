"""Executable examples for the dice density proof. Python 3.10+, standard library."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

LETTERS = ((2, 3, 5), (1, 4, 5), (1, 3, 6))
ZERO = (0,) * 4
P = 13 * 10000 - 1


def add(x, y, sign=1):
    return tuple((a + sign*b) % 3 for a, b in zip(x, y, strict=True))


def wt(x):
    return sum(a != 0 for a in x)


def direct(x, y):
    """Count strictly smaller opposing faces by binary search on the full die."""
    assert len(x) == len(y)
    return sum(bisect_left(y, v) for v in x)


def target(n):
    return n*n//2 + 1


def moment_tests():
    p = Q(3, 512)
    rho = (Q(3, 2)-p/12) / (Q(3, 2)-p/12+Q(9, 26))
    mu = p*(1-rho)/6
    assert (rho, mu) == (Q(39923, 49139), Q(9, 49139))
    assert 2*rho/(13*(P-1)) < Q(6, 1000)*mu
    # Integrate the actual comparison index pairs, including coincident indices.
    for shift, expected in ((0, 39), (1, -9), (2, -5)):
        moment = lambda i, j: 3 if i == j else 1
        m2 = sum(moment(i, j) for i in range(13) for j in range(13))
        wins = sum(moment(i, (j+shift) % 13) for i in range(13) for j in range(i))
        assert m2-2*wins == expected
    for u, v in product(LETTERS, repeat=2):
        assert sum(a > b for a in u for b in v) == 3+(u != v)
    for n in range(12, 800):
        for q in range(13):
            length = n*13+q*P
            assert (-length) % 13 == q and (length-q*P)//13 == n


def fill(masks, rows, weights, skip):
    m = len(masks[0])
    cursor = 0
    for i in rows:
        needed = weights[i] - wt(masks[i])
        assert 0 <= needed <= m-skip
        for _ in range(needed):
            masks[i][skip+cursor] = 1
            cursor = (cursor+1) % (m-skip)


def sign_columns(masks, skip=0, first=0):
    for j in range(skip, len(masks[0])):
        used = [i for i in range(first, len(masks)) if masks[i][j]]
        assert len(used) >= 2
        for i in used[:-2:2]:
            masks[i][j] = -1
        for a, b in product((1, -1), repeat=2):
            masks[used[-2]][j], masks[used[-1]][j] = a, b
            if sum(row[j] for row in masks) % 3 == 0:
                break
        else:
            raise AssertionError('column residual')


def check_rows(masks, weights):
    assert list(map(wt, masks)) == weights
    assert all(sum(col) % 3 == 0 for col in zip(*masks, strict=True))


def make_masks(m, weights):
    # External phases 0..6, internal phases 7..12.
    masks = [[0]*m for _ in range(13)]
    d = m//100
    pairs = list(combinations(range(7, 13), 2))
    for j in range(d):
        for i in (*range(7), *pairs[j % len(pairs)]):
            masks[i][j] = 1
    fill(masks, range(7), weights, 2*d)
    fill(masks, range(7, 13), weights, 2*d)
    sign_columns(masks, 2*d)
    check_rows(masks, weights)
    return masks


def test_masks():
    rng = Random(35806)
    tested = 0
    for m in (3000, 3001, 3099, 3141, 4097, 8192):
        lo, hi = (49*m+99)//100, (51*m)//100
        for weights in [[lo]*13, [hi]*13, [lo, hi]*6+[hi],
                        [rng.randint(lo, hi) for _ in range(13)]]:
            a = make_masks(m, weights)
            assert all(row[:2*(m//100)] == [1]*(m//100)+[0]*(m//100)
                       for row in a[:7])
            pairs = list(combinations(range(7, 13), 2))
            hits = {pair: [j for j in range(m) if a[pair[0]][j] == a[pair[1]][j] == 1]
                    for pair in pairs}
            assert all(len(lst) >= 2 for lst in hits.values())
            for j in range(m):
                i, k = next(pair for pair in pairs if a[pair[0]][j] == a[pair[1]][j] == 0)
                b, c = hits[i, k][:2]
                for t, s in product((i, k), (-1, 1)):
                    x = (a[t][b], a[t][c], a[t][j])
                    assert wt(add(x, (1,-1,s))) == wt(add(x, (1,-1,s), -1)) == wt(x)
                tested += 1
    print(f'24 mask arrays, {tested} column generators tested.')


def die(guard, offsets, word, singles, broken=None):
    """Two guard ranks, 13 faces per rotating block, then sixes, doubles, singles."""
    faces = [guard]
    rank = 2
    for off in offsets:
        faces.extend([rank+1+off]*13)
        rank += 13
    for j, v in enumerate(word):
        triple = LETTERS[v] if j != broken else (2, 2, 5)
        faces.extend(rank+t for t in triple)
        rank += 6
    for _ in range(3*len(word)+1):
        rank += 1
        faces.extend((rank, rank))
    faces.extend(range(rank+1, rank+singles+1))
    assert len(faces) == rank+singles
    return tuple(faces)


def verify_cycle(edges, labels):
    """Check one permutation orbit, unique valid dice and exact wins on every arc."""
    assert len(edges) == len(set(labels.values())) == len(labels)
    start = u = next(iter(edges))
    seen = set()
    for _ in range(len(edges)):
        assert u not in seen
        seen.add(u)
        v = edges[u]
        x, y = labels[u], labels[v]
        assert min(x) >= 1 and max(x) <= len(x) and list(x) == sorted(x)
        assert direct(x, y) == target(len(x))
        u = v
    assert u == start
    return len(edges)


def gray(basis):
    if not basis:
        return [ZERO]
    sub = gray(basis[1:])
    return [add(x, basis[0], sign)
            for sign, part in ((0, sub), (1, sub[::-1]), (-1, sub)) for x in part]


def join_small():
    # A small hand-balanced array in place of the large-m pointer construction.
    a, b = (1, 1, 0, 0), (0, 0, 1, 1)
    masks = [a]*5+[(-1,-1,0,0)]*2+[a]*3+[b]*3
    check_rows(masks, [2]*13)
    basis = [(1,-1,1,0), (1,-1,-1,0), (1,0,1,-1), (-1,0,1,-1)]
    order = gray(basis)
    assert len(set(order)) == len(order) == 81
    edges, labels = {}, {}
    for guard in (1, 2):
        for start in order:
            x = start
            for t in range(13):
                u = guard, start, t
                edges[u] = guard, start, (t+1) % 13
                labels[u] = die(guard, [(i-t) % 13 for i in range(13)], x, 1796)
                x = add(x, masks[t])
            assert x == start
        last = None
        for x, y in zip(order, order[1:]):
            z = add(y, x, -1)
            t = next(t for t in range(7, 13) if t != last
                     and wt(add(masks[t], z)) == wt(add(masks[t], z, -1)) == 2)
            u, v = (guard, x, t), (guard, y, t)
            edges[u], edges[v] = edges[v], edges[u]
            last = t
    left, right = (1, ZERO, 0), (2, (1,0,0,0), 0)
    edges[left], edges[right] = edges[right], edges[left]
    assert verify_cycle(edges, labels) == 2106
    for u in (left, right):
        x, y = labels[u], labels[edges[u]]
        assert sum(i > j for i in x for j in y) == target(len(x))
    print(f'One joined cycle with 2106 distinct dice, n={len(x)}, W={target(len(x))}.')


def unequal_marks(offsets, first, singles):
    """Change one face in a marked block, then recompute both crossed edges."""
    m = len(first)
    x = (0,)*m
    old = die(1, offsets[0], x, singles)
    new = die(1, offsets[1], add(x, first), singles)
    W = target(len(old))
    assert direct(old, new) == W
    cases = 0
    for j in [0, 5, 10, 23, 109, m-1]:
        y = die(1, offsets[0], x, singles, broken=j)
        correction = W-direct(y, die(1, offsets[1], x, singles, broken=j))
        second = make_masks(m-1, [correction]*13)[0]
        second.insert(j, 0)
        y1 = die(1, offsets[1], add(x, second), singles, broken=j)
        assert direct(y, y1) == W
        u, v = W-direct(old, y1), W-direct(y, new)
        k = max(0, u, v)
        z = [0]*m
        for digit, diff, count in [(0,1,k), (1,-1,k-u), (1,1,k-v)]:
            for _ in range(count):
                i = next(i for i in range(m) if i != j and not z[i]
                         and first[i] == second[i] == digit)
                z[i] = diff
        y = die(1, offsets[0], add(x, z), singles, broken=j)
        y1 = die(1, offsets[1], add(z, second), singles, broken=j)
        assert direct(old, y1) == direct(y, new) == direct(y, y1) == W
        cases += 1
    print(f'{cases} exchanges after losing a mark checked on full dice.')


def residue_example():
    # A shorter schedule than in the limiting argument. Check actual row capacities.
    m, singles, period = 800, 1806, 90
    first = [i % 13 for i in range(91)]
    short = [tuple((i-t) % 13 for i in first) for t in range(13)]
    long, x = [], tuple(first)
    for t in range(period):
        long.append(x)
        x = tuple((off-1-(t == 1+i % (period-1))) % 13 for i, off in enumerate(x))
    assert x == long[0] and len(set(long)) == period
    assert short[:2] == long[:2]

    def weights(schedule):
        # Each winning concentrated block contributes 13². Work with twice the deficit.
        result = []
        for x, y in zip(schedule, schedule[1:]+schedule[:1]):
            deficit = 1+3*m+4*(3*m+1)+singles+169*sum(1-2*(a > b) for a, b in zip(x,y))
            assert deficit % 2 == 0
            result.append(1+deficit//2)
        return result

    ordinary = make_masks(m, weights(short))
    auxiliary = [ordinary[0][:]]+[[0]*m for _ in range(period-1)]
    fill(auxiliary, range(1, period), weights(long), 0)
    sign_columns(auxiliary, first=1)
    check_rows(auxiliary, weights(long))
    unequal_marks(short, ordinary[0], singles)
    edges, labels = {}, {}
    for guard, schedule, masks in ((1, short, ordinary), (2, long, auxiliary)):
        start = x = (guard-1,)+(0,)*(m-1)
        for t, (off, mask) in enumerate(zip(schedule, masks, strict=True)):
            labels[guard,t] = die(guard, off, x, singles)
            edges[guard,t] = guard, (t+1) % len(schedule)
            x = add(x, mask)
        assert x == start
    edges[1,0], edges[2,0] = edges[2,0], edges[1,0]
    assert verify_cycle(edges, labels) == 103
    n = len(labels[1,0])
    print(f'13 + 90 = 103 distinct dice, n={n}, W={target(n)}, '
          f'long mask weights {sorted(Counter(weights(long)).items())}.')



def boundary_checks():
    # Independent unconditioned counts. Compare the full ordered lists even when
    # the transfer crosses a block boundary. These trials need no large-n hypothesis.
    rng = Random(130005)
    tested = 0
    parities = set()

    def expand(blocks):
        return tuple(i for i, count in enumerate(sum(blocks, []), 1) for _ in range(count))

    def rotate(blocks, t):
        return [x[t:]+x[:t] if len(x) == 13 else x for x in blocks]

    def marked(letter):
        return [int(i in LETTERS[letter]) for i in range(1, 7)]

    for _ in range(24):
        blocks = [[rng.randrange(5) for _ in range(n)] for n in (5,13,13,6,6,6)]
        blocks[-1] = marked(0)
        for t in range(13):
            x, y = rotate(blocks, t), rotate(blocks, (t+1) % 13)
            y[-1] = marked(t % 3)
            full, other = expand(x), expand(y)
            n = len(full)
            parities.add(n % 2)
            deficit2 = sum(sum(a)**2-2*sum(s*sum(b[:i]) for i, s in enumerate(a))
                           for a, b in zip(x, y))
            actual = direct(full, other)
            assert 2*(target(n)-actual) == deficit2+2-n % 2
            for p in (0, 1, 2, 3, 4):
                if not blocks[p][-1]:
                    continue
                moved = [row[:] for row in blocks]
                moved[p][-1] -= 1
                moved[p+1][0] += 1
                alt = expand(rotate(moved, t))
                lost, gained = Counter(full)-Counter(alt), Counter(alt)-Counter(full)
                assert sum(lost.values()) == sum(gained.values()) == 1
                assert abs(next(iter(lost))-next(iter(gained))) <= 25
                assert abs(direct(alt, other)-actual) <= 25*max(Counter(other).values())
                tested += 1
    assert parities == {0,1}
    print(f'{tested} boundary transfers and 312 block comparisons, both parities.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    moment_tests()
    test_masks()
    boundary_checks()
    join_small()
    residue_example()
