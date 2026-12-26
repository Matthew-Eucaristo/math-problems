"""Exact order certificates for the two four-step tails. No game simplification."""
from functools import cache


@cache
def plus(a, b):
    if not a or not b:
        return a + b
    if a > b:
        return plus(b, a)
    return game(*([plus(x, b) for x in nodes[a][k]] +
                  [plus(a, x) for x in nodes[b][k]] for k in (0, 1)))


@cache
def minus(a):
    l, r = nodes[a]
    return game([minus(x) for x in r], [minus(x) for x in l])


@cache
def le(a, b):
    return (all(not le(b, x) for x in nodes[a][0]) and
            all(not le(y, a) for y in nodes[b][1]))


def equal(a, b):
    return le(a, b) and le(b, a)


def positive(a):
    return le(0, a) and not le(a, 0)


def times(n, a):
    return plus(a, times(n-1, a)) if n else 0


nodes = []
ids = {}


def game(l=(), r=()):
    key = (tuple(sorted(set(l))), tuple(sorted(set(r))))
    if key not in ids:
        ids[key] = len(nodes)
        nodes.append(key)
    return ids[key]


zero = game()
assert zero == 0
star = game([0], [0])
two = game([0, star], [0, star])
up = game([0], [star])
v = plus(up, star)
assert positive(up) and equal(plus(star, star), zero)


def heaps(left, onset):
    g = [0]
    if left == (5, 5):
        a = game([0], [minus(v)])
        b = game([0], [minus(v), a])
        c = game([0, star], [minus(up)])
        low = [0, star, minus(v), a, b, 0, minus(up), c,
               game([0, star], [minus(up), c])]
    else:
        f = game([0, star], [0, two])
        t = game([0, star], [0, f])
        low = [0, star, minus(up), game([0, star], [star, minus(up)]),
               star, 0, two, f, 0, t, game([0, star], [0, t])]
    assert len(low) == onset
    for h in range(1, 26):
        opts = []
        for digits in (left, (3, 3)):
            moves = []
            for k, d in enumerate(digits, 1):
                if d & 1 and h == k:
                    moves.append(0)
                if d & 2 and h > k:
                    moves.append(g[h-k])
                if d & 4:
                    moves.extend(plus(g[a], g[h-k-a]) for a in range(1, h-k))
            opts.append(moves)
        actual = game(*opts)
        # Substitute only after checking equality by the raw order.
        short = low[h] if h < onset else game([0], [g[h-1], g[h-2]])
        assert equal(actual, short), (left, h)
        g.append(short)
    return g


def barriers(f, size):
    # At step n, for every b in the list we want nD < b.
    # Each reply is justified by a comparison at step n-1.
    bs = [up]
    for b in bs:
        for t in (b, *nodes[b][1]):
            q = plus(t, f)
            if not any(le(a, q) for a in bs):
                bs.append(q)
                assert len(bs) <= size
    assert len(bs) == size and all(positive(b) for b in bs)
    for b in bs:
        for t in (b, *nodes[b][1]):
            assert any(le(a, plus(t, f)) for a in bs)


def check(left):
    first = left == (5, 5)
    if first:
        f = v
        t = game([0, v], [0])
        x = game([0, v], [0, t])
        onset, negative = 9, 6
    else:
        f = game([0, star], [0, two])
        t = game([0, star], [0, f])
        x = game([0, star], [0, t])
        onset, negative = 11, 2
    g = heaps(left, onset)
    d = game([0], [minus(f)])
    step = game([0], [x, plus(x, t)])
    assert positive(d) and positive(step) and equal(step, plus(x, x))
    assert all(not positive(a) for a in nodes[x][0])
    barriers(f, 2 if first else 6)
    assert equal(g[negative], minus(up))
    assert [h for h in range(1, 26) if positive(minus(g[h]))] == [negative]
    expected = ([3, 4] if first else []) + list(range(onset, 26))
    assert [h for h in range(1, 26) if positive(g[h])] == expected
    for h in range(8, 22):
        assert equal(g[h+4], plus(g[h], step)), h
    for h in range(onset, 26):
        assert equal(g[h], game([0], [g[h-1], g[h-2]])), h
    for h in range(18, 22):
        k = plus(g[h], step)
        assert le(g[h+2], plus(g[h], x))
        assert le(g[h+3], plus(g[h], plus(x, t)))
        assert le(g[h-2], k) and le(x, k)
    for h in ([3, 4] if first else []) + list(range(onset, onset+4)):
        p = max(0, (h-7)//2)
        r = plus(times(2, g[h]), minus(times(2*p, up)))
        if not first:
            r = minus(r)
        assert positive(r) and le(r, times(2*(p+1), d)), h
    err = plus(step, minus(times(2, up)))
    if not first:
        err = minus(err)
    assert positive(err) and le(err, times(2, d))
    print(left, 'checked heaps through 25, shift, signs, barriers and error bounds passed.')


if __name__ == '__main__':
    check((5, 5))
    check((7, 6))
