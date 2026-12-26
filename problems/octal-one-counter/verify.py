"""Solve the physical games directly from their octal digits, in normal play."""

from functools import cache


def moves(pos, code):
    for i, h in enumerate(pos):
        if i and h == pos[i-1]:
            continue
        rest = pos[:i] + pos[i+1:]
        for removed, digit in enumerate(code, start=1):
            n = h - removed
            if n == 0 and digit & 1:
                yield rest
            if n > 0 and digit & 2:
                yield tuple(sorted(rest + (n,)))
            if digit & 4:
                for a in range(1, n // 2 + 1):
                    yield tuple(sorted(rest + (a, n-a)))


def partitions(n, low=1):
    if n == 0:
        yield ()
    for h in range(low, n+1):
        for tail in partitions(n-h, h):
            yield (h,) + tail


def predict(pos, shift):
    heaps = tuple(h + shift for h in pos)
    p = heaps.count(2) % 2
    q = heaps.count(3)
    large = [h for h in heaps if h >= 4]
    if not large and not (p or q):
        return 'P'
    w = sum((h - 4) // 2 for h in large) - p - q
    return 'L' if w >= 0 else 'N' if w == -1 else 'R'


def check(left, right, limit):
    codes = [tuple(map(int, f'{code}')) for code in (left, right)]

    @cache
    def wins(pos, side):
        return any(not wins(t, 1-side) for t in moves(pos, codes[side]))

    count = 0
    for size in range(limit+1):
        for pos in partitions(size):
            value = 'PRLN'[2*wins(pos, 0) + wins(pos, 1)]
            assert value == predict(pos, int(left == 57)), (left, right, pos, value)
            count += 1
    print(f'0.{left}:0.{right}  {count:,} positions through total size {limit}')


if __name__ == '__main__':
    for a, b in [(45, 22), (45, 23), (47, 22), (47, 23), (57, 33)]:
        check(a, b, 30)
