#!/usr/bin/env python3
"""Exact verification of a counterexample to Conjecture 5.2 (label `conj-odd`)
of C.-L. Chung, arXiv:2612.11603.

Claim:  n = 3^14 + 6 = 4782975 is odd, not a prime power, has p(n) = 4782971,
b(n) = 4, and  gcd B_1(n) = 3 n p  (in particular 9 | gcd B_1(n), 9 ∤ n p).

Only the Python standard library is used.  All arithmetic is exact integer
arithmetic.  Run:  python3 verify.py        (about a minute)
               python3 verify.py --quick  (skips the all-primes sweep)
"""
from __future__ import annotations

import sys
from array import array
from math import gcd, isqrt

N = 3**14 + 6          # the candidate n
P = 4782971            # claimed p(n)
B = 4                  # claimed b(n)


# ---------------------------------------------------------------- primality
def is_prime_trial(m: int) -> bool:
    """Trial division by every integer up to sqrt(m). A complete proof."""
    if m < 2:
        return False
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            return False
    return True


def is_prime_mr(m: int) -> bool:
    """Deterministic Miller-Rabin, valid for m < 3317044064679887385961981
    (bases = first 13 primes; Sorenson-Webster 2015)."""
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    if m < 2:
        return False
    for q in bases:
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def factorize(m: int) -> dict[int, int]:
    """Full factorization by trial division."""
    out: dict[int, int] = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            out[d] = out.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def is_prime_power(m: int) -> bool:
    return m >= 2 and len(factorize(m)) == 1


def largest_prime_power_le(n: int) -> tuple[int, int]:
    """(p, e) with p^e the largest prime power <= n."""
    m = n
    while not is_prime_power(m):
        m -= 1
    (p, e), = factorize(m).items()
    return p, e


# ------------------------------------------------------------- valuations
def digits(m: int, q: int) -> list[int]:
    """Base-q digits of m, least significant first."""
    out = []
    while m:
        out.append(m % q)
        m //= q
    return out


def nu(q: int, m: int) -> int:
    """q-adic valuation of a positive integer m."""
    c = 0
    while m % q == 0:
        m //= q
        c += 1
    return c


def legendre(q: int, m: int) -> int:
    """nu_q(m!) by Legendre's formula."""
    s = 0
    while m:
        m //= q
        s += m
    return s


def nu_binom_legendre(q: int, n: int, k: int) -> int:
    """nu_q C(n,k) from Legendre's formula (implementation A)."""
    return legendre(q, n) - legendre(q, k) - legendre(q, n - k)


def nu_binom_kummer(q: int, n: int, k: int) -> int:
    """nu_q C(n,k) as the number of carries in k + (n-k) in base q
    (Kummer's theorem; implementation B)."""
    a, b, carry, count = k, n - k, 0, 0
    while a or b or carry:
        carry = 1 if a % q + b % q + carry >= q else 0
        count += carry
        a //= q
        b //= q
    return count


def dominated(x: int, y: int, q: int) -> bool:
    """x ≼_q y : every base-q digit of x is <= the corresponding digit of y."""
    while x:
        if x % q > y % q:
            return False
        x //= q
        y //= q
    return True


def band(n: int, b: int):
    """Admissible indices: b < k < n-b with gcd(n,k) = 1."""
    return (k for k in range(b + 1, n - b) if gcd(n, k) == 1)


# ------------------------------------------------- min valuation over B_1(n)
def min_nu_prefix(q: int, n: int, b: int) -> tuple[int, int, int]:
    """Implementation A': a table of nu_q(m!) built by direct accumulation
    of nu_q(1), ..., nu_q(n) (no Legendre formula, no Kummer).
    Returns (min valuation, smallest minimising k, number of admissible k)."""
    f = array("l", [0]) * (n + 1)
    pw = q
    while pw <= n:
        for m in range(pw, n + 1, pw):
            f[m] += 1
        pw *= q
    acc = 0
    for m in range(n + 1):
        acc += f[m]
        f[m] = acc
    best, arg, cnt = None, None, 0
    fn = f[n]
    for k in band(n, b):
        cnt += 1
        v = fn - f[k] - f[n - k]
        if best is None or v < best:
            best, arg = v, k
    return best, arg, cnt


def min_nu_kummer(q: int, n: int, b: int) -> tuple[int, int, int]:
    """Implementation B: Kummer carry count for every admissible k."""
    best, arg, cnt = None, None, 0
    for k in band(n, b):
        cnt += 1
        v = nu_binom_kummer(q, n, k)
        if best is None or v < best:
            best, arg = v, k
    return best, arg, cnt


def dominated_candidates(n: int, q: int) -> list[int]:
    """Implementation C: all k in [1, n] with k-1 ≼_q n-1, by enumerating
    digit vectors (no loop over the band)."""
    ds = digits(n - 1, q)
    xs = [0]
    for i, d in enumerate(ds):
        xs = [x + c * q**i for x in xs for c in range(d + 1)]
    return sorted(x + 1 for x in xs)


def sieve(n: int) -> list[int]:
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]


def witness_other_prime(q: int, n: int, b: int) -> int | None:
    """For a prime q not dividing n*p: an admissible k with nu_q C(n,k) = 0.
    First tries k = 2^a q^s (the choice in Lemma 3.3 of the paper), then a short search."""
    qs = q
    while qs * q <= n:
        qs *= q
    k = qs
    while k <= b:
        k *= 2
    cands = [k] + list(range(b + 1, b + 2000))
    for k in cands:
        if b < k < n - b and gcd(n, k) == 1 and nu_binom_legendre(q, n, k) == 0:
            return k
    return None


# ------------------------------------------- brute force (small n, for tests)
def soule_b(n: int) -> int:
    """b(n) straight from Soulé's definition: the least b >= 0 such that
    gcd{C(n,k): b < k < n-b} > 1 (exact big-integer gcd; small n only)."""
    b = 0
    while True:
        g = 0
        for k in range(b + 1, n - b):
            g = gcd(g, comb_exact(n, k))
        if g != 1:          # g > 1, or g == 0 for an empty band
            return b
        b += 1


def gcd_B1_exact(n: int) -> int:
    """gcd B_1(n) by exact big-integer arithmetic (small n only)."""
    p, e = largest_prime_power_le(n)
    b = n - p**e
    g = 0
    for k in band(n, b):
        g = gcd(g, comb_exact(n, k))
    return g


# ------------------------------------------------------------------ driver
def check(cond: bool, msg: str) -> None:
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        raise SystemExit(1)


def main(quick: bool = False) -> None:
    n, p, b = N, P, B
    print(f"n = 3^14 + 6 = {n}")

    # 1. hypotheses of the conjecture
    fac = factorize(n)
    check(n == 4782975 and n % 2 == 1 and n > 2, "n is odd and > 2")
    check(fac == {3: 1, 5: 2, 63773: 1}, f"n = 3 * 5^2 * 63773   (factorization {fac})")
    check(all(is_prime_trial(q) and is_prime_mr(q) for q in fac), "3, 5, 63773 are prime (trial division and Miller-Rabin)")
    check(not is_prime_power(n), "n is not a prime power")

    # 2. p(n), e(n), b(n)
    check(is_prime_trial(p) and is_prime_mr(p), f"{p} is prime (trial division and Miller-Rabin)")
    for m in range(p + 1, n + 1):
        check(not is_prime_power(m), f"{m} = {factorize(m)} is not a prime power")
    check(largest_prime_power_le(n) == (p, 1), f"largest prime power <= n is {p}^1, so p = {p}, e = 1")
    check(n - p == b, f"b(n) = n - p^e = {b}")
    # b(n) straight from Soulé's definition (first few terms already force it)
    c4 = comb_exact(n, 4)
    wit = {}
    for q in sorted(set().union(*(factorize(n - i) for i in range(4)))):
        if c4 % q == 0:
            wit[q] = next(k for k in range(4, n - 3) if nu_binom_kummer(q, n, k) == 0)
    check(all(nu_binom_legendre(q, n, k) == 0 for q, k in wit.items())
          and all(comb_exact(n, k) % q != 0 for q, k in wit.items() if k <= 5000),
          f"each prime q | C(n,4) has 4 <= k <= n-4 with q ∤ C(n,k) (q: k) {wit}")
    check(True, "hence gcd{C(n,k): 3 < k < n-3} = 1 and b(n) > 3 by Soulé's definition")
    check(all(nu_binom_kummer(p, n, k) >= 1 for k in range(5, n - 4)), "p | C(n,k) for all 4 < k < n-4 (b(n) <= 4)")

    # 3. the prime 3: three independent computations
    d = digits(n - 1, 3)
    check(d == [2, 1] + [0] * 12 + [1], f"base-3 digits of n-1 (least significant first): {d}")
    cands = dominated_candidates(n, 3)
    expected = [1, 2, 3, 4, 5, 6] + [3**14 + c for c in range(1, 7)]
    check(cands == expected, f"k with k-1 ≼_3 n-1: {cands}")
    print("     k, in band?, gcd(n,k):")
    admissible = []
    for k in cands:
        inb = b < k < n - b
        g = gcd(n, k)
        print(f"       {k:>8}  {'yes' if inb else 'no ':3}  {g}")
        if inb and g == 1:
            admissible.append(k)
    check(admissible == [], "no admissible k has k-1 ≼_3 n-1  (implementation C)")
    check(all(dominated(k - 1, n - 1, 3) for k in cands), "digit-domination test agrees on the 12 candidates")

    ma, ka, ca = min_nu_prefix(3, n, b)
    check(ma == 2, f"min nu_3 C(n,k) over B_1(n) = {ma} at k = {ka}; {ca} admissible k  (implementation A', factorial table)")
    mb, kb, cb = min_nu_kummer(3, n, b)
    check((mb, kb, cb) == (ma, ka, ca), f"min nu_3 C(n,k) over B_1(n) = {mb} at k = {kb}; {cb} admissible k  (implementation B, Kummer carries)")
    check(nu_binom_legendre(3, n, ka) == 2, f"Legendre formula: nu_3 C(n,{ka}) = 2  (implementation A)")
    check(nu(3, n * p) == 1, "nu_3(n p) = 1")
    print("=>   9 | gcd B_1(n) and 9 ∤ n p, hence gcd B_1(n) != n p.")

    # 4. the exact value of gcd B_1(n)
    exps = {}
    for q in sorted(set(fac) | {p}):
        if q == 3:
            exps[q] = ma
            continue
        m1, k1, _ = min_nu_prefix(q, n, b)
        check(nu_binom_kummer(q, n, k1) == m1, f"min nu_{q} C(n,k) over B_1(n) = {m1} at k = {k1}")
        exps[q] = m1
    check(exps == {3: 2, 5: 2, 63773: 1, p: 1}, f"exponents of the primes dividing n p: {exps}")
    if not quick:
        bad = [q for q in sieve(n) if q not in exps and witness_other_prime(q, n, b) is None]
        check(bad == [], "every prime q <= n with q ∤ n p has an admissible k with q ∤ C(n,k)")
        g = 1
        for q, e in exps.items():
            g *= q**e
        check(g == 3 * n * p, f"gcd B_1(n) = 3 n p = {g}   (n p = {n * p})")
    print("ALL CHECKS PASSED")


def comb_exact(n: int, k: int) -> int:
    """Exact binomial coefficient by the multiplicative formula."""
    r = 1
    for i in range(1, k + 1):
        r = r * (n - k + i) // i
    return r


if __name__ == "__main__":
    main(quick="--quick" in sys.argv[1:])
