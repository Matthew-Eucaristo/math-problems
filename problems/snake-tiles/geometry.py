"""Encode one labelled tile by a finite lattice path in a square."""
from itertools import pairwise

E, N, W, S = range(4)
DIR = ((1, 0), (0, 1), (-1, 0), (0, -1))


def rotate(x, y, n):
    for _ in range(n % 4):
        x, y = -y, x
    return x, y


def bits(u, k):
    assert 0 <= u < 1 << k
    return [(u >> j) & 1 for j in range(k)]


def slots(i, c, k):
    """Offsets in increasing global x or y, independent of traversal."""
    return [8*(2*j+1+(v ^ int(i in (W, S)))) for j, v in enumerate(bits(c, k))]


def outline(entry, exit_side, label, colors, width, depth):
    """Turn vertices of the internal path. No connecting step at the end."""
    m = 64*(1+width+depth)
    a, b = m//4, m//2
    rot = entry-W
    target = (exit_side-rot) % 4
    assert target != W
    if target == E:
        bend = [(-b, 0), (-b, m-2), (b, m-2), (b, 0),
                (-a, 0), (-a, 2-m), (b+8, 2-m), (b+8, 0), (m, 0)]
    else:
        sign = 1 if target == N else -1
        bend = [(x, sign*y) for x, y in [
            (0, 0), (0, -a), (-a, -a), (-a, 2-m), (m-2, 2-m),
            (m-2, b), (0, b), (0, m)]]
    mark = [(-m, 0)]
    x = -m+5
    for w in [2, 3, 8+entry, *(4+v for v in bits(label, width))]:
        mark.extend([(x, 0), (x, 1), (x+w, 1), (x+w, 0)])
        x += w+7
    assert x < -b
    path = [rotate(u, v, rot) for u, v in mark]
    sides = set(range(4)) - {entry, exit_side}
    base = [path[-1]] + [rotate(u, v, rot) for u, v in bend]
    for p, q in pairwise(base):
        for i in tuple(sides):
            axis = i % 2
            other = 1-axis
            wall = m if i in (E, N) else -m
            if p[axis] != q[axis] or p[axis] != wall-2*DIR[i][axis]:
                continue
            lo, hi = sorted([p[other], q[other]])
            assert lo <= -a and a <= hi
            detours = []
            for t in slots(i, colors[i], depth):
                assert t+2 < a
                for h, z in [(p[axis], t), (wall, t), (wall, t+2), (p[axis], t+2)]:
                    detours.append((h, z) if axis == 0 else (z, h))
            path.extend(detours if p[other] < q[other] else reversed(detours))
            sides.remove(i)
        path.append(q)
    assert not sides
    return m, path


def runs(corners):
    for (x, y), (a, b) in pairwise(corners):
        assert (x == a) != (y == b)
        side = (E if a > x else W) if y == b else (N if b > y else S)
        yield side, abs(a-x)+abs(b-y)


def cells(corners):
    x, y = corners[0]
    yield x, y
    for i, size in runs(corners):
        dx, dy = DIR[i]
        for _ in range(size):
            x, y = x+dx, y+dy
            yield x, y


def encode(rules, d, w):
    """Full codes for the structural system without an additional layer."""
    assert rules.valid(d, w)
    base = rules.limit+1
    v = d-1
    for z in w:
        v = v*base+z
    color = [rules.side(d, i)*base+w[i] for i in range(4)]
    return outline(*rules.child_info(d)[0], v, color,
                   (rules.end*base**4-1).bit_length(), (base**2-1).bit_length())
