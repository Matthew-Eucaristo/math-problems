"""Compare the closed form with literal Seidel switches of labelled graphs."""
from collections import Counter
from math import isqrt

# Preperiods for n=3,5,...,31. Of these, only n=5 has period other than one.
SMALL_ODD = (1, 1, 1, 2, 3, 6, 4, 2, 3, 4, 4, 4, 4, 6, 3)


def formula(n):
    assert n >= 2
    m = n // 2
    k = isqrt(m)
    r = m - k*k
    if n % 2:
        if k < 4:
            return SMALL_ODD[m-1], 2 if n == 5 else 1
        return k + (r not in (0, 2*k)) + (r == 2*k - 1), 1
    if r < 4:
        return k-1, max(1, 2*r)
    u, d = r//2, 1 + r%2
    h = (u-2)//2
    if h % 2:
        d = 3-d
    p = {(2, 1): 2, (2, 2): 1, (3, 1): 6, (3, 2): 4}
    return k + (r+1)//2 + 1 + 2*h, p[u-2*h, d]


def graph(n):
    # One integer bitset per row. Number the vertices from 0.
    all_bits = (1 << n) - 1
    return tuple((all_bits ^ ((1 << (n-1-i)) - 1)) & ~(1 << i)
                 for i in range(n))


def switch(rows):
    degree = [row.bit_count() for row in rows]
    freq = Counter(degree)
    chosen = sum(1 << i for i, d in enumerate(degree) if freq[d] > 1)
    other = ((1 << len(rows)) - 1) ^ chosen
    return tuple(row ^ (other if (chosen >> i) & 1 else chosen)
                 for i, row in enumerate(rows))


def direct(n):
    state = graph(n)
    first = {}
    while state not in first:
        first[state] = len(first)
        state = switch(state)
    return first[state], len(first) - first[state]


if __name__ == "__main__":
    for n in range(2, 513):
        data = direct(n)
        assert data == formula(n), (n, data, formula(n))
        if n <= 31 and n % 2:
            print(n, *data)
    print("All 511 labelled graphs from order 2 through 512 agree")
