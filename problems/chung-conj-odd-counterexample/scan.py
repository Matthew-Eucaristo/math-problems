#!/usr/bin/env python3
"""Scan odd n for failures of Conjecture 5.2 of arXiv:2612.11603.

For each odd n in [3, LIMIT] that is not a prime power, and each prime q | n:
  * q != p(n):  delta_q(n) > 0  iff  no admissible k (b(n) < k < n - b(n),
    gcd(n, k) = 1) has k-1 ≼_q n-1          (Lemma 3 of the paper + Kummer);
  * q == p(n):  min nu_p C(n,k) over admissible k is computed by Kummer carry
    counts and compared with nu_p(n) + 1.
Every n printed is a counterexample.  That no other odd n in the range is a
counterexample additionally uses Lemma 3.3 and Proposition 4.2(ii) of the paper
(primes q ∤ n, and the prime p when p ∤ n), which this script does not re-check.

Usage: python3 scan.py [LIMIT]      (default 5000000; standard library only)
       python3 scan.py --full [LIMIT]   (default 3000)

--full makes no use of any result of the paper: for every odd non-prime-power
n <= LIMIT it determines nu_q(gcd B_1(n)) for EVERY prime q <= n (primes q > n
divide no C(n,k)) by Kummer carry counts over the whole band, and compares the
resulting exact value of gcd B_1(n) with n*p.  It also checks, for each such n,
that the fast criterion used by the default mode gives the same verdict.
"""
import sys
from array import array
from math import gcd

from verify import nu, nu_binom_kummer


def spf_table(limit):
    spf = array("l", range(limit + 1))
    i = 2
    while i * i <= limit:
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def dominated_increasing(ds, q):
    """All x ≼_q (number with digits ds, least significant first), increasing."""
    def gen(level):
        if level < 0:
            yield 0
            return
        w = q**level
        for c in range(ds[level] + 1):
            for x in gen(level - 1):
                yield c * w + x
    return gen(len(ds) - 1)


def has_dominated_admissible(n, q, b):
    ds, m = [], n - 1
    while m:
        ds.append(m % q)
        m //= q
    for x in dominated_increasing(ds, q):
        k = x + 1
        if k >= n - b:
            return False
        if k > b and gcd(n, k) == 1:
            return True
    return False


def scan(limit):
    spf = spf_table(limit)
    found = []
    pp, pp_prime = 2, 2            # largest prime power <= current m, and its prime
    for m in range(3, limit + 1):
        q = spf[m]
        r = m
        while r % q == 0:
            r //= q
        is_pp = r == 1
        if is_pp:
            pp, pp_prime = m, q
        if m % 2 == 0 or is_pp:
            continue
        n, p, b = m, pp_prime, m - pp
        bad = []
        r = n
        while r > 1:
            q = spf[r]
            while r % q == 0:
                r //= q
            if q != p:
                if not has_dominated_admissible(n, q, b):
                    bad.append(q)
            else:
                mn = min(nu_binom_kummer(p, n, k) for k in range(b + 1, n - b) if gcd(n, k) == 1)
                if mn != nu(p, n) + 1:
                    bad.append(q)
        if bad:
            found.append((n, p, b, bad))
            print(f"COUNTEREXAMPLE n = {n}  p = {p}  b = {b}  primes with extra exponent: {bad}", flush=True)
    return found


def fast_verdict(n, p, b, spf):
    """Primes q | n flagged by the default-mode criterion."""
    bad, r = [], n
    while r > 1:
        q = spf[r]
        while r % q == 0:
            r //= q
        if q != p:
            if not has_dominated_admissible(n, q, b):
                bad.append(q)
        else:
            mn = min(nu_binom_kummer(p, n, k) for k in range(b + 1, n - b) if gcd(n, k) == 1)
            if mn != nu(p, n) + 1:
                bad.append(q)
    return bad


def full_scan(limit):
    """Paper-independent check of gcd B_1(n) = n p for odd non-prime-power n <= limit."""
    spf = spf_table(limit)
    primes = [q for q in range(2, limit + 1) if spf[q] == q]
    pp, pp_prime, found, checked = 2, 2, [], 0
    for m in range(3, limit + 1):
        q = spf[m]
        r = m
        while r % q == 0:
            r //= q
        if r == 1:
            pp, pp_prime = m, q
            continue
        if m % 2 == 0:
            continue
        n, p, b = m, pp_prime, m - pp
        ks = [k for k in range(b + 1, n - b) if gcd(n, k) == 1]
        assert ks, n
        g = 1
        for q in primes:
            if q > n:
                break
            if n % q == 0 or q == p:
                e = min(nu_binom_kummer(q, n, k) for k in ks)
            else:
                e = 0 if any(nu_binom_kummer(q, n, k) == 0 for k in ks) else \
                    min(nu_binom_kummer(q, n, k) for k in ks)
            g *= q**e
        checked += 1
        fast = fast_verdict(n, p, b, spf)
        if (g != n * p) != bool(fast):
            raise SystemExit(f"MISMATCH between full and fast criteria at n = {n}")
        if g != n * p:
            found.append(n)
            print(f"COUNTEREXAMPLE n = {n}  gcd B_1(n) = {g}  n p = {n * p}", flush=True)
    print(f"full check of {checked} odd non-prime-power n <= {limit}: "
          f"{len(found)} counterexample(s); fast criterion agrees on all")
    return found


if __name__ == "__main__":
    if "--full" in sys.argv[1:]:
        rest = [a for a in sys.argv[1:] if a != "--full"]
        full_scan(int(rest[0]) if rest else 3000)
        raise SystemExit(0)
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5_000_000
    res = scan(limit)
    print(f"scanned odd non-prime-power n <= {limit}: {len(res)} counterexample(s)")
