"""Hall versus direct extension, plus an independent audit of the constants."""
from itertools import combinations, product
from math import exp, log, e


def masks(bits):
    a = bits
    while True:
        yield a
        if not a:
            break
        a = (a-1) & bits


def match(rows, used=0):
    if not rows:
        return True
    a = rows[0] & ~used
    while a:
        col = a & -a
        if match(rows[1:], used | col):
            return True
        a -= col
    return False


def guaranteed(rows, k, incident, external):
    """The bad-event test by direct subset union, without constructing C."""
    for size in range(1, len(rows)+1):
        for subset in combinations(range(len(rows)), size):
            available = 0
            for i in subset:
                available |= rows[i] & ~external[i]
            if size <= k:
                for color_set in incident:
                    available &= ~color_set
                if available.bit_count() < size:
                    return False
            elif available.bit_count() < size + len(incident):
                return False
    return True


def test(lists, incident, nonincident):
    # Each nonincident pair specifies the rows it hits and the colors it kept.
    d = len(lists)
    assert all(mask.bit_count() == d+len(incident) for mask in lists)
    possible = set()
    for through in product(*(tuple(1<<i for i in range(m.bit_length()) if m>>i & 1)
                             for m in incident)):
        if len(set(through)) != len(through):
            continue
        for other in product(*(tuple(1<<i for i in range(m.bit_length()) if m>>i & 1)
                               for hit,m in nonincident)):
            ban = [sum(through)]*d
            for (hit,_), chosen in zip(nonincident,other):
                for row in hit:
                    ban[row] |= chosen
            possible.add(tuple(ban))
    assert possible
    external = [0]*d
    for hit, colors in nonincident:
        for i in hit:
            external[i] |= colors
    total = safe = rest = 0
    for rows in product(*(masks(m) for m in lists)):
        # Some listed choices below violate the earlier owners' own constraints.
        # Checking even those is a stronger test of the extension implication.
        can = all(match(tuple(sorted((a & ~b for a,b in zip(rows,ban)),
                                     key=int.bit_count))) for ban in possible)
        for k in range(max(1,len(incident)), d+1):
            total += 1
            if guaranteed(rows,k,incident,external):
                assert can
                safe += 1
            elif can:
                rest += 1
    assert safe and safe < total
    if not incident and not nonincident:
        assert not rest
    print(total, safe, rest)
    return total, safe, rest


def constants():
    # The right sides shrink with n once n/log(n) exceeds 1024 D.
    for k,t in product((1,2,3,5,50,1000), (2,3,5,10,100,1000)):
        D = 2*k*(t-1)
        a,b = 2,3
        while b < 1024*D*log(b):
            b *= 2
        while b-a>1:
            mid = (a+b)//2
            if mid >= 1024*D*log(mid):
                b = mid
            else:
                a = mid
        n = b
        assert n/(48*D) >= 21*log(n)
        assert n/(32*D) >= 32*log(n)
        assert n >= 6*k
        # Normalize the final geometric and large-set bounds by n^(-10).
        assert 2*n**-6/(1-n**-16) + 2*n**-17 < 1
        assert 2*e*n**-6 < 1
    assert 200000 >= 1024*12*log(200000)
    # Bound all fixed-cell events by their exponential moment.
    for j in range(1,1001):
        z = j/1000
        assert exp(z)-1 <= 2*z
    print("36 numerical thresholds and the example checked.")


if __name__ == '__main__':
    counts = [
        test([15,23,29,30], [], []),
        test([15,23,27], [3], [([0,1],32),([2],4)]),
        test([15,30,29], [5], [([0,2],8),([1],3)]),
        test([31,61,59], [3,12], [([1],16)]),
        test([31,47,55], [3,6], [([0,2],8)]),
    ]
    print("Totals (tests, guaranteed, extendible outside guarantee):",
          tuple(map(sum,zip(*counts))))
    constants()
