"""Independent minimax for the two new classifications, generated from permissions."""
from functools import cache


def verify(left, onset, negative):
    @cache
    def win(position, side):
        for i, n in enumerate(position):
            if i and position[i-1] == n:
                continue
            rest = position[:i] + position[i+1:]
            for take, digit in enumerate(((left, (3, 3))[side]), 1):
                if n < take:
                    continue
                k = n-take
                options = [()] if k == 0 and digit & 1 else []
                if k and digit & 2:
                    options.append((k,))
                if digit & 4:
                    options.extend((a, k-a) for a in range(1, k//2+1))
                for option in options:
                    if not win(tuple(sorted(rest+option)), 1-side):
                        return True
        return False

    def sign(position):
        p = tuple(sorted(position))
        return int(win(p, 0))-int(win(p, 1))

    for h in range(1, 26):
        assert sign((h,)) == (1 if h >= onset or (onset == 9 and h in (3, 4))
                              else -1 if h == negative else 0)
    diff = (11, 11) + (negative,) * 4
    assert sign(diff) == (1 if onset == 9 else -1)
    assert sign(diff+(negative,)) == -1
    assert sign(diff[0:-1]) == 1
    print(left, 'single-heap signs to 25 and both sides of cancellation for one batch passed.')


if __name__ == '__main__':
    verify((5, 5), 9, 6)
    verify((7, 6), 11, 2)
