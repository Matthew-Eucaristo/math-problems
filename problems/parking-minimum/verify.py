"""Independent checks, including forward parking and enumerating all preimages of each witness."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path


TABLE = [
    (1,['']), (1,['1']), (2,['12','21']), (4,['213','231','321']),
    (8,['3214','3241']), (17,['43215','43251','43521']), (36,['435216','435261']),
    (75,['5463217','5463271']), (160,['65473218','65473281']),
    (351,['654873219','654873291']), (726,['765984321A','76598432A1']),
    (1600,['876A954321B','876A95432B1']), (3365,['876A954B3C21']),
    (7326,['987BA654C3D21']), (15731,['987BA65DC2E431']),
    (33817,['A98CB765ED2F431']), (73305,['BA98DC765FE2G431'])]


def forward(prefs):
    street = [0]*len(prefs)
    for car,p in enumerate(prefs,1):
        if street[p]:
            street[street.index(0)] = street[p]
        street[p] = car
    return tuple(street)


def predecessors(street, last):
    """Physically remove a car. Use actual vacancies, without prefix compression."""
    if not last:
        yield ()
        return
    i = street.index(last)
    first = street.index(0) if 0 in street else len(street)
    for j in {i} | set(range(first)):
        prev = list(street)
        prev[i] = prev[j]
        prev[j] = 0
        for w in predecessors(tuple(prev),last-1):
            yield w+(i,)


@lru_cache(None)
def count(n,p):
    if not p:
        return 1
    v = 0
    for i,label in enumerate(p):
        v += count(n-1,tuple(label if x == n else x for x in p[:i]))
    return v + (count(n-1,p) if n not in p else 0)


def average(n):
    r = n//2
    s = n-r
    # A[k] = k! times coefficient k of exp(s(z+exp(z)-1)).
    A = [1]
    for i in range(r):
        A.append(s*(A[i]+sum(comb(i,j)*A[j] for j in range(i+1))))
    return Fraction(A[r]*s**(s-r),factorial(s))


def exhaustive(n):
    seen = Counter(forward(p) for p in product(range(n), repeat=n)) if n<=7 else None
    r = n//2
    total = restricted = 0
    best, winners = n**n+1, set()
    for p in permutations(range(1,n+1)):
        v = count(n,p)
        if seen is not None:
            assert v == seen[p]
        total += v
        if all(i<=r for i in p[n-r:]):
            restricted += v
        if v < best:
            best, winners = v,set()
        if v == best:
            winners.add(p)
    assert total == n**n
    assert restricted == average(n)*factorial(r)*factorial(n-r)
    assert (best,winners) == (TABLE[n][0],{tuple(int(c,17) for c in w) for w in TABLE[n][1]})
    count.cache_clear()


def exp_upper(x):
    """Truncate a positive series and dominate the tail by a geometric series."""
    assert 0 < x < 1
    return (sum(x**i/factorial(i) for i in range(15))
            + x**15/factorial(15)/(1-x/16))


def check_log():
    """Check the saved partition and witness. Replay the C++ search for pruning."""
    lines = iter(Path(__file__).with_name('search16.txt').read_text().splitlines())
    cap, words = TABLE[16]
    found = []
    nodes = 0
    for pos in range(1,17):
        prefix, size = next(lines).split(' nodes ')
        head, ties = prefix.split(' count ')
        assert head == f'16 place {pos} bound {cap}'
        assert int(size) > 0 and int(ties) >= 0
        nodes += int(size)
        for _ in range(int(ties)):
            labels = list(map(int,next(lines).split()))
            assert labels[pos-1] == 16
            found.append(''.join('0123456789ABCDEFG'[i] for i in labels))
    assert not list(lines) and found == words and nodes == 10_396_725_676


def main():
    z = Fraction(2,5)
    assert exp_upper(z+exp_upper(z)-1)/z < Fraction(247,100)**2
    assert sum(v for v,_ in TABLE) == 136525
    check_log()
    for n,(v,words) in enumerate(TABLE[1:],1):
        if n<=8:
            exhaustive(n)
        for w in words:
            p = tuple(int(c,17) for c in w)
            assert sorted(p) == list(range(1,n+1))
            histories = set(predecessors(p,n))
            assert len(histories) == count(n,p) == v
            assert all(forward(x)==p for x in histories)
        assert v <= average(n) < Fraction(247,100)**n
        print(n,v,' '.join(words))
    print('All outcomes to 8, direct simulation to 7, each listed witness to 16. Run C++ for larger lower bounds.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    main()
