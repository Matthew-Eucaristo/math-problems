"""A347855. GCD splitting, reversible code and independent enriched-tree counts."""
from collections import Counter
from itertools import product, permutations
from math import comb, factorial, gcd, prod
from random import Random


def board(n):
    # Ordinary columns in increasing order, then n marked columns.
    ordinary = [n+i for i in range(1, 3*n+1) if i % 3]
    sizes = ordinary+[3]*n
    live = sizes.copy()
    steps = []
    for j in range(1, 2*n+1):
        need = j
        chunk = []
        for i, radix in enumerate(live):
            g = gcd(radix, need)
            if g > 1:
                live[i] //= g
                need //= g
                chunk.append((i, g))
            if need == 1:
                break
        assert need == 1
        steps.append(chunk)
    return sizes, steps, live


def decode(spec, dials):
    sizes, steps, live = spec
    assert len(dials) == len(sizes) and all(0 <= x < r for x, r in zip(dials, sizes))
    heights = list(dials)
    cards = []
    for j, chunk in enumerate(steps, 1):
        gap = 0
        for i, g in chunk:
            heights[i], digit = divmod(heights[i], g)
            gap = gap*g+digit
        assert 0 <= gap < j
        cards.insert(gap, j)
    assert all(0 <= x < r for x, r in zip(heights, live))
    return tuple(heights), tuple(cards)


def encode(spec, heights, cards):
    _, steps, live = spec
    assert len(heights) == len(live) and all(0 <= x < r for x, r in zip(heights, live))
    assert sorted(cards) == list(range(1, len(steps)+1))
    dials = list(heights)
    deck = list(cards)
    for j in reversed(range(1, len(steps)+1)):
        gap = deck.index(j)
        deck.pop(gap)
        for i, g in reversed(steps[j-1]):
            gap, digit = divmod(gap, g)
            dials[i] = g*dials[i]+digit
        assert gap == 0
    return tuple(dials)


def all_states(radices):
    return product(*(range(r) for r in radices))


def exhaustive(n):
    spec = board(n)
    counts = Counter()
    for dials in all_states(spec[0]):
        heights, cards = decode(spec, dials)
        assert encode(spec, heights, cards) == dials
        counts[heights] += 1
    assert set(counts) == set(all_states(spec[2]))
    assert set(counts.values()) == {factorial(2*n)}
    return sum(counts.values())


def convolve(a, b, limit):
    c = [0]*(limit+1)
    for i, v in enumerate(a):
        for j, w in enumerate(b[:limit+1-i]):
            c[i+j] += v*w
    return c


def tree_counts(limit):
    # Equations (9), (11), (15), then balanced words from Theorem 17.
    # W = 1 / (1 - 4z + z^2), C = W + z C^2 + 3 z^2 W C^2.
    w = [1, 4]
    for i in range(2, limit+1):
        w.append(4*w[-1]-w[-2])
    c = [1]
    for i in range(1, limit+1):
        sq = convolve(c, c, i-1)
        c.append(w[i]+sq[i-1]+3*sum(w[j]*sq[i-2-j] for j in range(i-1)))
    a = convolve(c, [1, 4, 6, 4, 1], limit)
    assert a[:6] == [1, 9, 54, 325, 2160, 15579]
    p = [1]
    out = [1]
    for i in range(1, limit+1):
        p = convolve(p, a, limit)
        out.append(p[i])
    return out


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    assert [exhaustive(n) for n in range(3)] == [1, 18, 4536]
    counts = tree_counts(80)
    rng = Random(312)
    for n in range(301):
        spec = board(n)
        live = spec[2]
        a = prod(live)
        assert a*factorial(2*n)*factorial(n)*prod(n+3*i for i in range(1, n+1)) == (
            3**n * factorial(4*n))
        if n < len(counts):
            assert counts[n] == a
        if n % 3:
            assert live[2*n:] == [3]*n
            m, r = divmod(n, 3)
            if m:
                hist = n*comb(n-1, m)*325**m*([1, 9, 54][r])
                assert hist % 3**n and hist <= a
        elif n:
            used = sum(live[2*n+i] == 1 for i in range(n))
            q, expected = 2*n, 0
            while q:
                q //= 3
                expected += q
            assert used == expected
        dials = tuple(rng.randrange(r) for r in spec[0])
        h, cards = decode(spec, dials)
        assert encode(spec, h, cards) == dials
        shuffled = list(cards)
        rng.shuffle(shuffled)
        assert decode(spec, encode(spec, h, shuffled)) == (h, tuple(shuffled))
    assert [counts[n]//3**n for n in (1, 2, 4, 5)] == [3, 21, 1485, 13338]
    # Check the independence of permutations and marked colors in the n = 2 example.
    spec = board(2)
    for h in all_states(spec[2][:4]):
        lifts = {encode(spec, h+colors, deck)
                 for colors in all_states([3, 3]) for deck in permutations(range(1, 5))}
        assert len(lifts) == 9*24
    print('4,555 full dial settings round-tripped exhaustively through n=2.')
    print('Exact board counts and randomized inverses through n=300, tree counts through n=80.')
    print('All 198 eligible histogram obstructions through n=300 checked.')


if __name__ == '__main__':
    main()
