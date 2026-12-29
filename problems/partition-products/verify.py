"""Test intermediate partitions and overlapping covers for two matrix factors."""
from functools import lru_cache
from itertools import product


def hit(s, rows):
    return all(s & x for x in rows)


def count(rows, columns, n):
    """Input as bit masks on the same n intermediate positions."""
    top = (1 << n)-1
    good = {s: sum(1 << j for j, c in enumerate(columns) if s & c == s)
            for s in range(1, top+1) if hit(s, rows)}

    @lru_cache(None)
    def fill(left, needed):
        if not left:
            return int(not needed)
        answer, s = 0, left
        while s:
            if s & (left & -left) and s in good:
                answer += fill(left ^ s, needed & ~good[s])
            s = (s-1) & left
        return answer

    return fill(top, (1 << len(columns))-1)


def universal(rows, n):
    """Test whether the minimal transversals partition all positions."""
    top = (1 << n)-1
    used = 0
    for s in range(1, top+1):
        if hit(s, rows) and all(not hit(s ^ (1 << i), rows)
                               for i in range(n) if (1 << i) & s):
            if s & used:
                return False
            used |= s
    return used == top


def universal_right(columns, n):
    smallest = [s for s in columns if not any(x != s and x & s == x for x in columns)]
    return all(sum(bool(x & (1 << i)) for x in smallest) == 1 for i in range(n))


def anchor(rows, n, k):
    variables = (1 << n)-1
    a = [1 << (n+j) for j in range(k)]
    return count([*rows, sum(a)], [variables | bit for bit in a], n+k)


def rainbow(rows, n, k):
    def valid(xs):
        return all(len({xs[i] for i in range(n) if e & (1 << i)}) == k for e in rows)
    return sum(valid(xs) for xs in product(range(k), repeat=n))


def families(n):
    for bits in range(1, 1 << ((1 << n)-1)):
        yield tuple(x+1 for x in range((1 << n)-1) if bits & (1 << x))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for n in range(3, 10):
        both = tuple(((1 << n)-1) ^ (1 << i) for i in range(n))
        assert all(hit(c, both) for c in both)
        assert bool(count(both, both, n)) == (n >= 4)
        tripartite = (3, (1 << n)-2, (1 << n)-3)
        assert all(hit(c, tripartite) for c in tripartite)
        assert count(tripartite, tripartite, n) == 0
    print('All off-diagonal and tripartite examples through order nine passed.')

    for n in range(1, 4):
        all_rows = list(families(n))
        covers = [c for c in all_rows if all(any(t & (1 << i) for t in c)
                                             for i in range(n))]
        left = {r: True for r in all_rows}
        right = {c: True for c in covers}
        for rows in all_rows:
            for columns in covers:
                positive = all(hit(c, rows) for c in columns)
                exists = bool(count(rows, columns, n))
                assert positive or not exists
                if positive and not exists:
                    left[rows] = right[columns] = False
            for k in (2, 3):
                assert anchor(rows, n, k) == rainbow(rows, n, k)
        assert all(v == universal(r, n) for r, v in left.items())
        assert all(v == universal_right(c, n) for c, v in right.items())
        print(n, 'positions,', sum(left.values()), 'universal left,',
              sum(right.values()), 'universal right,', len(all_rows)*len(covers), 'pairs')
    for rows in families(4):
        assert anchor(rows, 4, 2) == rainbow(rows, 4, 2)
    print('All 32,767 nonempty simple four-point hypergraphs passed.')
