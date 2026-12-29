"""Exact tests for the creation-word formula and prefix replacement."""
from itertools import product


def direct(word):
    # Construct by appending each vertex. Compute shortest paths from scratch.
    n = len(word)
    d = [[0 if i == j else n+1 for i in range(n)] for j in range(n)]
    for j, v in enumerate(word):
        if v == "1":
            for i in range(j):
                d[i][j] = d[j][i] = 1
    degree = sorted(row.count(1) for row in d)
    for k, i, j in product(range(n), repeat=3):
        d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    for i in range(n):
        d[i][i] = sum(d[i])
    return d, degree


def char(m):
    # Faddeev-LeVerrier. Return coefficients in descending powers.
    n = len(m)
    rows = [[int(i == j) for j in range(n)] for i in range(n)]
    coefficients = [1]
    for k in range(1, n+1):
        cols = list(zip(*rows))
        rows = [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in m]
        q, r = divmod(-sum(row[i] for i, row in enumerate(rows)), k)
        assert r == 0
        for i in range(n):
            rows[i][i] += q
        coefficients.append(q)
    return coefficients


def eval_poly(p, x):
    y = 0
    for c in p:
        y = y*x+c
    return y


def path(word, x):
    b = [2-int(bit) for bit in word]+[0]
    e = [(i-1)*b[i]+sum(b[i+1:])-x for i in range(len(word))]+[0]
    prev, value = 0, 1
    for i in range(len(word)):
        f = e[i]+e[i+1]+b[i]-b[i+1]
        prev, value = value, value*f-prev*e[i]**2
    return (-1)**len(word)*value


def paired(suffix):
    m, first = direct("0001"+suffix)
    n, second = direct("0110"+suffix)
    assert first != second
    # Check (2R) M = N (2R) without division.
    for i, j in product(range(len(m)), repeat=2):
        lhs = (sum(row[j] for row in m[:4])-2*m[i][j]) if i < 4 else 2*m[i][j]
        rhs = (sum(n[i][:4])-2*n[i][j]) if j < 4 else 2*n[i][j]
        assert lhs == rhs


def prime_checks():
    f = [1, -55, 1139, -11261, 53580, -98676]
    assert [x % 5 for x in f] == [1, 0, 4, 4, 0, 4]
    assert all(eval_poly(f, i) % 5 for i in range(5))
    for a, b in product(range(5), repeat=2):
        # Remainder ux+v after substituting x^2 = -ax-b.
        u, v = 0, 0
        for c in f:
            u, v = (v-a*u) % 5, (c-b*u) % 5
        assert (u, v) != (0, 0)
    for i in range(29):
        a = i*i+6*i-8
        b = i**3-3*i*i+5*i-5
        assert a % 29 and b % 29 and (a*b-eval_poly(f, i)) % 29 == 0
    for x in range(9):
        assert path("01010101", x) == (x-9)*(x-8)**2*eval_poly(f, x)


def main():
    prime_checks()
    for x in range(6):
        assert path("00011", x) == (x-11)*(x-4)**3*(x-3)
    total, pairs = 0, 0
    for size in range(2, 11):
        for middle in product("01", repeat=size-2):
            word = "0"+"".join(middle)+"1"
            polynomial = char(direct(word)[0])
            assert all(path(word, x) == eval_poly(polynomial, x) for x in range(size+1))
            total += 1
    for size in range(5, 14):
        for middle in product("01", repeat=size-5):
            paired("".join(middle)+"1")
            pairs += 1
    print(f"Verified {total} characteristic polynomials and {pairs} cospectral pairs")
    print("Small-prime factorizations and the eight-vertex quintic agree")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
