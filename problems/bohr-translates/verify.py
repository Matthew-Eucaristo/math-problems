"""Compare pullbacks and direct return calendars on every permutation up to order 6."""
from itertools import permutations


def cycle(p, x):
    row = [x]
    while p[row[-1]] != x:
        row.append(p[row[-1]])
    return row


def test(p):
    n = len(p)
    count = 0
    for x in range(n):
        orbit = cycle(p, x)
        m = len(orbit)
        full = (1 << m)-1
        for offset, y in enumerate(orbit):
            shifted = cycle(p, y)
            assert shifted == orbit[offset:]+orbit[:offset]
            # Compute the pullback on the full space by iterated inverse images.
            for target in range(1 << n):
                if not (target >> y) & 1:
                    continue
                preimage = target
                for _ in range(offset):
                    preimage = sum(1 << v for v in range(n) if preimage >> p[v] & 1)
                assert preimage >> x & 1
                lhs = sum(1 << j for j, v in enumerate(shifted) if target >> v & 1)
                rhs = sum(1 << j for j, v in enumerate(orbit) if preimage >> v & 1)
                assert lhs == rhs
                full &= lhs
                count += 1
        # One exact period works for every translate and every neighborhood.
        assert full == 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    cases = sum(test(p) for size in range(1, 7) for p in permutations(range(size)))
    print('Checked', cases, 'point, translate and neighborhood choices.')
