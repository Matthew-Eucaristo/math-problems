from itertools import permutations, product
from math import comb, factorial


def derangements(n):
    d = [1, 0]
    for k in range(2, n+1):
        d.append((k-1)*(d[-1]+d[-2]))
    return d


def gaps(n):
    d = derangements(n)
    a = [0]
    for c in range(1, n-1):
        k = n-c
        q = c**3 - 6*c**2 + 8*c - 1
        exact = ((n*(n-5)*(c-1)-q)*d[k] - (-1)**k*(k-1)*(5*c-2*n-1))
        first = n*(n-5)*(c-1)*d[k]
        third = c*(c-1)*(c-5)*d[k] + 3*(c-1)*k*(k-1)*d[k-2]
        if k >= 3:
            third += 2*k*(k-1)*(k-2)*d[k-3]
        assert exact == first-third
        a.append(comb(n, c)*exact)
    return a


def boundary(a, w):
    credit = a + sum(max(x, 0) for x in w)
    if credit < 0:
        return None
    digits = []
    for x in w:
        credit -= max(x, 0)
        bit = credit < 0
        digits.append(int(bit))
        credit += bit*x
    return tuple(digits)


def evaluate(a, w, b):
    return a + sum(v*x for v, x in zip(b, w, strict=True))


def check_characters(n):
    totals = [0]*n
    for p in permutations(range(n)):
        c = sum(i == p[i] for i in range(n))
        if not 1 <= c <= n-2:
            continue
        twos = sum(p[i] != i and p[p[i]] == i for i in range(n)) // 2
        threes = sum(p[i] != i and p[p[p[i]]] == i for i in range(n)) // 3
        chi = comb(c, 3) + c*twos + threes - comb(c, 2) - twos
        totals[c] += n*(n-5)*(c-1) - 6*chi
    assert gaps(n) == totals[:-1]


if __name__ == "__main__":
    for n in range(6, 10):
        check_characters(n)
    for n in range(6, 22):
        g = gaps(n)
        for t in range(2, n-1):
            a, w = g[1] + g[t], g[t+1:]
            expected = next((b for b in product((0, 1), repeat=len(w))
                             if evaluate(a, w, b) >= 0), None)
            assert boundary(a, w) == expected
    tested = 0
    for n in range(6, 801):
        t = 1
        while 2*factorial(t) <= n*(n-5):
            t += 1
        q = t**3-6*t**2+8*t-1
        r = n*(n-5)-2*factorial(t-1)
        if not (t**2-5*t+5 < r and r*(t-1) < 2*factorial(t-1)+q):
            continue
        g = gaps(n)
        a, w = g[1] + g[t], g[t+1:]
        tail = 0
        for x in reversed(w):
            assert x > tail, (n, t)
            tail += x
        b = boundary(a, w)
        if n == 7:
            assert (a, tail, b) == (0, 672, (0,))
            assert evaluate(a, w, b) == 0 < evaluate(a, w, (1,))
            print("n = 7 ties at the first word")
            continue
        assert b is not None and a < 0 < a+tail, (n,t)
        j = int("".join(map(str, b)), 2)
        prev = map(int, format(j-1, f"0{len(w)}b"))
        assert evaluate(a, w, prev) < 0 <= evaluate(a, w, b)
        tested += 1
        if n <= 43:
            print(n, t, j, "".join(map(str, b)), evaluate(a, w, b) == 0)
    print(tested, "transition cases through n = 800")
