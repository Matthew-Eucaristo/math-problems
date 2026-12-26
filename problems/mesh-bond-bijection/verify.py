"""Test the direct map against actual permutations and independent statistics."""
from collections import Counter
from itertools import permutations
from math import comb


def avoid(p):
    small = second = len(p)+1
    for x in p:
        if x < small:
            small = x
        elif x < second:
            second = x
        else:
            return False
    return True


def code(p):
    n = len(p)
    small = n+1
    prev = True
    run = 0
    cells = {}
    for x in p:
        upper = x > small
        run += upper and not prev
        cells.setdefault((run, upper), []).append(x)
        small = min(x, small)
        prev = upper
    symbols = [None]*n
    for (_, upper), xs in cells.items():
        for x in xs:
            symbols[n-x] = upper, x == xs[-1]
    return symbols


def read(symbols):
    n = len(symbols)
    cells = {}
    current = [0, 1]
    for x, (upper, mark) in zip(range(n, 0, -1), symbols):
        cells.setdefault((current[upper], not upper), []).append(x)
        current[upper] += mark
    return tuple(x for key in sorted(cells) for x in cells[key])


def transform(p, reverse=False):
    out = []
    prev = False
    for upper, mark in reversed(code(p)):
        new = upper if mark else upper != prev
        out.append((new, mark))
        prev = new if reverse else upper
    return read(out[::-1])


def stats(p):
    desc = sum(x > y for x, y in zip(p, p[1:]))
    end = int(bool(p) and p[-1] != 1)
    minima = {x for k, x in enumerate(p) if min(p[:k+1]) == x}
    adj = {x for x, y in zip(p, p[1:]) if x in minima and y in minima}
    bonds = {x for x, y in zip(p, p[1:]) if x == y+1}
    right_big = sum(x > y+1 for x, y in zip(p, p[1:])) + end
    return desc, end, adj, bonds, right_big, len(p)-len(minima)


def main():
    total = 0
    for n in range(10):
        domain = {p for p in permutations(range(1, n+1)) if avoid(p)}
        assert len(domain) == comb(2*n, n)//(n+1)
        images = set()
        right, ordinary = Counter(), Counter()
        for p in domain:
            q = transform(p)
            assert q in domain and transform(q, True) == p
            assert read(code(p)) == p
            assert q not in images
            images.add(q)
            d, e, _, b, r, _ = stats(p)
            right[r] += 1
            ordinary[r-e] += 1
            d2, e2, a, _, _, m = stats(q)
            assert (d, e, b, r) == (d2, e2, a, m)
        assert images == domain
        for k in range(n+1):
            if n:
                assert right[k]*(k+1) == comb(n-1,k)*comb(n,k)
            if n >= 2:
                assert ordinary[k]*(n+1) == 2*comb(n+1,k+2)*comb(n-2,k)
        total += len(images)
    print(f"Both directions and the label sets agree on {total:,} avoiders through n=9.")


if __name__ == "__main__":
    main()
