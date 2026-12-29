"""Exact local checks for the discharging proof. One unit is half a degree."""
from collections import Counter
from itertools import product


def requests(high):
    """Output what each neighbor contributes around a degree 3, 4 or 5 vertex."""
    d = len(high)
    h = sum(high)
    indices = range(d)
    if d == 3:
        assert h == 3
        return [2]*d
    if d == 4:
        assert h >= 3
        payments = list(high)
        if h == 3:
            payments[(high.index(0)+2) % d] += 1
        return payments
    assert d == 5 and h >= 2
    pair = next(((i, (i+1) % d) for i in indices if high[i] and high[(i+1) % d]),
                tuple(i for i in indices if high[i]))
    assert len(pair) == 2
    return [int(i in pair) for i in indices]


def low_words():
    total = 0
    for d in (3, 4, 5):
        for high in product((0, 1), repeat=d):
            if sum(high) < (2 if d == 5 else 3):
                continue
            pay = requests(high)
            total += 1
            assert sum(pay) == 2*(6-d)
            for i, t in enumerate(pay):
                if t:
                    assert high[i]
                left, right = high[i-1], high[(i+1) % d]
                if t == 2:
                    assert left and right
                if t == 1 and not (left or right):
                    assert d == 5 and sum(high) == 2
                    assert high[(i+2) % d]+high[(i-2) % d] == 1
    return total


def hub_words(d):
    # F asks two, S one, H is high. Replacing a zero request from a
    # nonhigh vertex by S gives an upper bound on the cost.
    count = Counter()
    for word in product('FSH', repeat=d):
        a, e = word.count('F'), word.count('H')
        required = 2*a+word.count('S')-2*(d-6)
        if required <= 0:
            count['covered'] += 1
            continue
        if not a and not e:
            assert d == 11 and required == 1 and set(word) == {'S'}
            count['parity'] += 1
            continue
        sides = sum(int(word[i-1] != 'H')+int(word[(i+1) % d] != 'H')
                    for i, c in enumerate(word) if c == 'F')
        assert sides >= required
        count['direct'] += 1
    return dict(count)


def faces():
    total = 0
    for d in range(4, 9):
        for word in product((0, 1), repeat=d):
            # A mixed side can pay a second unit only at a low corner
            # with one low and one high vertex on the two sides.
            load = 0
            for i, value in enumerate(word):
                if not value:
                    h = word[i-1]+word[(i+1) % d]
                    load += h+int(h == 1)
            assert load <= 4*(d-3)
            total += 1
    return total


def extension():
    for d, large in [(1, 1), (2, 2), (3, 3), (4, 2), (5, 1)]:
        for i in range(1, d+1):
            for delta in range(d, 101):
                a = delta if i <= large else min(delta, 10)
                conflicts = a-1 if d == 1 else 2*a+2*d+d//2-6
                colored = conflicts-(d-i)
                assert colored < max(2*delta+3, 27)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    print('Low rotations:', low_words())
    for d in (11, 12):
        print('High degree', d, hub_words(d))
    print('Facial words:', faces())
    extension()
    print('Greedy list counts through degree 100 passed.')
