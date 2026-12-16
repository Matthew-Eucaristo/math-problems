import itertools, json, math, os, random
from fractions import Fraction
import pytest
from picf import (M, mul, word, check_certificate, nondegenerate, numeric_value, is_square, construct,
                  lengthen_by_two, remove_zero, farey_dist, geodesic, path_to_cf, pell_solutions)

def neg(X):
    return tuple(tuple(-x for x in r) for r in X)

def test_examples_from_paper():
    # sqrt(2) = [1; 2] = [3,-1,2 periodic from the start] = [1,4,-1,2 periodic]; the latter two are (N=l)-type
    assert check_certificate(2, 1, [2]) == (1, 1)
    x = numeric_value(1, [2], 30)
    assert abs(float(x)**2 - 2) < 1e-12

def test_rejects_bad_certificates():
    with pytest.raises(ValueError):
        check_certificate(2, 1, [3])
    with pytest.raises(ValueError):
        check_certificate(2, -1, [-2])          # converges to -sqrt(2)
    with pytest.raises(ValueError):
        check_certificate(4, 2, [4])            # square
    with pytest.raises(ValueError):
        check_certificate(2, 1, [1, 0])         # parabolic, divergent

def test_matrix_identities_randomised():
    rnd = random.Random(1)
    for _ in range(2000):
        x, y = rnd.randint(-50, 50), rnd.randint(-50, 50)
        target = neg(mul(M(x), M(y)))
        assert word([x - 1, 2, -1, y + 2]) == target
        assert word([x + 1, -2, 1, y - 2]) == target
        assert word([x + 2, -1, 2, y - 1]) == target
        assert word([x - 2, 1, -2, y + 1]) == target
        assert word([x, 0, y]) == M(x + y)

def test_lengthen_never_creates_zero():
    for x in range(-6, 7):
        for y in range(-6, 7):
            for z in range(-3, 4):
                a = [x, y, z]
                if not nondegenerate(a):
                    continue
                out = lengthen_by_two(a)
                assert len(out) == 5 and nondegenerate(out)
                assert word(out) in (word(a), neg(word(a)))

def brute_definitional(l, R, mmax):
    """Tiny, slow, theory-free search: all (b, a_1..a_l) in a box."""
    found, found_nd = set(), set()
    for a in itertools.product(range(-R, R + 1), repeat=l):
        A = word(list(a))
        v = A[0][1]
        if v == 0 or (A[0][0] - A[1][1]) % (2*v) or A[1][0] % v:
            continue
        b = (A[0][0] - A[1][1]) // (2*v)
        m = A[1][0] // v + b*b
        if m < 2 or m > mmax or is_square(m):
            continue
        try:
            check_certificate(m, b, list(a))
        except ValueError:
            # value is -sqrt(m): negate everything
            check_certificate(m, -b, [-x for x in a])
        found.add(m)
        if all(a):
            found_nd.add(m)
    return found, found_nd

@pytest.mark.parametrize("l,R", [(2, 30), (3, 14), (4, 9)])
def test_bruteforce_agrees_with_construction(l, R):
    mmax = 60
    found, found_nd = brute_definitional(l, R, mmax)
    for m in found:
        res = construct(m, l)
        assert res is not None, (m, l)
        b, a = res
        check_certificate(m, b, a)
        assert nondegenerate(a) and len(a) == l

def test_farey_geodesic_is_path_and_shortest_small():
    # compare the parent recursion with a BFS on the Farey graph restricted to small denominators
    for q in range(1, 14):
        for p in range(0, 3*q):
            if math.gcd(p, q) != 1:
                continue
            path = geodesic(p, q)
            assert path[0] == (1, 0) and path[-1] == (p, q)
            for (a, b), (c, d) in zip(path, path[1:]):
                assert abs(a*d - b*c) == 1
            cs = path_to_cf(path)
            assert len(cs) == farey_dist(p, q)
            W = word(cs)
            assert Fraction(W[0][0], W[1][0]) == Fraction(p, q)
    # exhaustive minimality check for short expansions: no ICF of length < dist with small entries
    for (p, q) in [(7, 5), (13, 8), (17, 12), (19, 7), (41, 29)]:
        d = farey_dist(p, q)
        for n in range(1, d):
            for cs in itertools.product(range(-8, 9), repeat=n):
                W = word(list(cs))
                assert W[1][0] == 0 or Fraction(W[0][0], W[1][0]) != Fraction(p, q)

def test_construct_all_small():
    for l in range(1, 9):
        for m in range(2, 400):
            if is_square(m):
                continue
            res = construct(m, l)
            if res is None:
                continue
            b, a = res
            u, v = check_certificate(m, b, a)
            assert u*u - m*v*v == (-1)**l and nondegenerate(a) and len(a) == l
            x = numeric_value(b, a, 25)
            assert abs(float(x*x - m)) < 1e-6

def test_certificate_file_if_present():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "certificates.json")
    if not os.path.exists(path):
        pytest.skip("run verify.py first")
    data = json.load(open(path))
    assert len(data["certificates"]) > 0
    for c in data["certificates"]:
        check_certificate(c["m"], c["b"], c["a"])
        assert nondegenerate(c["a"]) and len(c["a"]) == c["l"]
