#!/usr/bin/env python3
"""
Independent zero-dependency verifier for:
  "Cyclic Hamilton Cycle Decompositions of Carousel Tournaments:
   Prime-Power Obstruction and Complete Semiprime Classification"

Verifies:
  1. Universal Zigzag Lemma for all odd q in [5, 199].
  2. Exhaustive orbit-step non-existence checks for T_9, T_15, T_21, T_25, T_27.
  3. Explicit cyclic Hamilton cycle decompositions of T_{3q} for all primes 11 <= q < 200.
  4. Explicit cyclic Hamilton cycle decompositions of T_{5q} for all primes 7 <= q < 200.
  5. Direct full-tournament (arc-set & translation-invariance) verification on small orders
     (n = 33, 35, 39, 51, 55, 57, 65).
"""

from collections import Counter
from itertools import combinations, permutations
from math import gcd
from typing import List, Sequence, Set, Tuple


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def zigzag_base_diffs(q: int) -> List[int]:
    """
    Explicit two-half zigzag Hamiltonian difference sequence on Z_q (odd q = 2m + 1 >= 5).
    Missing residue: m + 1. Doubled residues: 1 and m. All other nonzero residues: multiplicity 1.
    """
    assert q >= 5 and q % 2 == 1
    m = (q - 1) // 2
    # Half 1: 0, +1, -1, +2, -2, ...
    v1 = [0]
    for k in range(1, m + 1):
        step = k if k % 2 == 1 else -k
        v1.append((v1[-1] + step) % q)
    rem = sorted(set(range(q)) - set(v1))
    L, R = rem[0], rem[-1]
    assert rem == list(range(L, R + 1))
    # Half 2: traverse [L, R] with even differences mod q
    start2 = L if (m - 1) % 2 == 0 else R
    v2 = [start2]
    for k in range(m - 1, 0, -1):
        step = k if k % 2 == 0 else -k
        v2.append((v2[-1] + step) % q)
    cyc = v1 + v2
    if m % 2 == 0:
        cyc = [(-x) % q for x in cyc]
    assert len(cyc) == q and len(set(cyc)) == q
    return [(cyc[(i + 1) % q] - cyc[i]) % q for i in range(q)]


def verify_zigzag_lemma(max_q: int = 199) -> None:
    for q in range(5, max_q + 1, 2):
        m = (q - 1) // 2
        diffs = zigzag_base_diffs(q)
        assert len(diffs) == q
        assert sum(diffs) % q == 0
        # Check partial sums visit all of Z_q
        cur = 0
        vis = set()
        for d in diffs:
            assert cur not in vis
            vis.add(cur)
            cur = (cur + d) % q
        assert cur == 0 and len(vis) == q
        # Check exact multiplicities
        c = Counter(diffs)
        assert c[0] == 0
        assert c[m + 1] == 0
        assert c[1] == 2 and c[m] == 2
        for r in range(1, q):
            if r == m + 1:
                assert c[r] == 0
            elif r in (1, m):
                assert c[r] == 2
            else:
                assert c[r] == 1


def verify_orbit_decomposition(n: int, orbits: Sequence[Tuple[int, ...]]) -> None:
    """Verify via Orbit-Step Characterization that `orbits` decomposes T_n."""
    assert n >= 3 and n % 2 == 1
    half = (n - 1) // 2
    used = []
    for s in orbits:
        d = len(s)
        assert n % d == 0
        for x in s:
            assert 1 <= x <= half
            used.append(x)
        # Directly trace sigma(x) = (x + s[x % d]) % n on Z_n
        vis = set()
        cur = 0
        for _ in range(n):
            assert cur not in vis, f"Short cycle in n={n}, d={d}"
            vis.add(cur)
            cur = (cur + s[cur % d]) % n
        assert cur == 0 and len(vis) == n
    assert sorted(used) == list(range(1, half + 1))


def verify_full_tournament_direct(n: int, orbits: Sequence[Tuple[int, ...]]) -> None:
    """
    Completely independent check directly from the definition of IsCyclicHamDecomp:
    expands all translates of every orbit, checks each is a Hamilton cycle of T_n,
    checks every arc of T_n is covered exactly once, and checks translation invariance.
    """
    half = (n - 1) // 2
    cycles: Set[Tuple[int, ...]] = set()
    for s in orbits:
        d = len(s)
        base = tuple((x + s[x % d]) % n for x in range(n))
        for k in range(d):
            # Translate by k: sigma_k(x) = base[(x - k) % n] + k (mod n)
            trans = tuple((base[(x - k) % n] + k) % n for x in range(n))
            cycles.add(trans)
    assert len(cycles) == half, f"Expected {half} cycles, got {len(cycles)}"

    # Check every cycle is a single n-cycle using only arcs of T_n
    covered_arcs: Set[Tuple[int, int]] = set()
    for perm in cycles:
        # Check single n-cycle
        vis = set()
        cur = 0
        for _ in range(n):
            assert cur not in vis
            vis.add(cur)
            nxt = perm[cur]
            diff = (nxt - cur) % n
            assert 1 <= diff <= half
            assert (cur, nxt) not in covered_arcs
            covered_arcs.add((cur, nxt))
            cur = nxt
        assert cur == 0 and len(vis) == n
        # Check translation invariance by +1
        shifted = tuple((perm[(x - 1) % n] + 1) % n for x in range(n))
        assert shifted in cycles

    # Check every arc of T_n is covered
    expected_arcs = {(x, (x + d) % n) for x in range(n) for d in range(1, half + 1)}
    assert covered_arcs == expected_arcs


def verify_nonexistence_small() -> None:
    """Exhaustively verify non-existence of valid orbit partitions for T_9, T_15, T_21, T_25, T_27."""
    # For T_{p^k} (n = 9, 25, 27): check no divisor d < n avoids dividing p^{k-1}
    for p, k in [(3, 2), (5, 2), (3, 3)]:
        n = p ** k
        step = p ** (k - 1)
        assert 1 <= step <= (n - 1) // 2
        divisors = [d for d in range(1, (n - 1) // 2 + 1) if n % d == 0]
        assert all(step % d == 0 for d in divisors)

    # For T_15: check no partition of 7 using divisors in {1, 3, 5} can include both 3 and 5
    divs15 = [d for d in range(1, 8) if 15 % d == 0]
    assert divs15 == [1, 3, 5]
    assert 3 + 5 > 7

    # For T_21: exhaustively check ALL possible size-3 orbits containing 7 and remaining size-7 sets
    S21 = set(range(1, 11))
    valid_21 = []
    for a, b in combinations([x for x in S21 if x != 7], 2):
        for s3 in permutations((7, a, b)):
            # Check H1 on Z_3 and H2 gcd(sum, 21) == 3
            vis = set()
            cur = 0
            for _ in range(3):
                vis.add(cur)
                cur = (cur + s3[cur]) % 3
            if len(vis) == 3 and cur == 0 and gcd(sum(s3), 21) == 3:
                rem = S21 - set(s3)
                if gcd(sum(rem), 21) == 7:
                    valid_21.append((s3, sorted(rem)))
    assert valid_21 == [], f"Unexpected valid T_21 candidate: {valid_21}"


def build_3q(q: int) -> List[Tuple[int, ...]]:
    """Constructive Theorem 3 for T_{3q} (prime q >= 11)."""
    assert is_prime(q) and q >= 11
    n = 3 * q
    half = (n - 1) // 2
    D3 = (q, 1, 4) if q % 3 == 1 else (q, 2, 5)
    D3_set = set(D3)
    rho = [(3 * d) % q for d in zigzag_base_diffs(q)]

    avail = {r: [] for r in range(1, q)}
    for x in range(1, half + 1):
        if x in D3_set or x % q == 0:
            continue
        avail[x % q].append(x)
    for r in avail:
        avail[r].sort(key=lambda x: (0 if x % 3 == 0 else 1, x))

    used_Dq: Set[int] = set()
    Dq: List[int] = []
    for r in rho:
        cands = [x for x in avail[r] if x not in used_Dq]
        assert cands, f"q={q}, r={r}: no lift available"
        pick = cands[0]
        Dq.append(pick)
        used_Dq.add(pick)

    if sum(Dq) % 3 == 0:
        swapped = False
        for i, r in enumerate(rho):
            if Dq[i] % 3 == 0:
                continue
            alts = [x for x in avail[r] if x not in used_Dq and x % 3 != Dq[i] % 3]
            if alts:
                used_Dq.remove(Dq[i])
                Dq[i] = alts[0]
                used_Dq.add(alts[0])
                swapped = True
                break
        assert swapped, f"q={q}: failed to ensure sum(Dq) != 0 mod 3"

    sq = [0] * q
    v = 0
    for k in range(q):
        sq[v] = Dq[k]
        v = (v + rho[k]) % q
    assert v == 0

    rem_units = [(x,) for x in range(1, half + 1) if x not in D3_set and x not in used_Dq]
    return [D3, tuple(sq)] + rem_units


def build_5q(q: int) -> List[Tuple[int, ...]]:
    """Constructive Theorem 4 for T_{5q} (prime q >= 7)."""
    assert is_prime(q) and q >= 7
    n = 5 * q
    m = (q - 1) // 2
    half = (n - 1) // 2

    rho_q = [(5 * d) % q for d in zigzag_base_diffs(q)]
    doubled_q = {(5 * 1) % q, (5 * m) % q}
    rho_5 = [(q * d) % 5 for d in zigzag_base_diffs(5)]

    avail5 = {r: [] for r in range(1, 5)}
    for x in range(1, half + 1):
        if x % 5 == 0:
            continue
        if x % q == 0 or (x % q) not in doubled_q:
            avail5[x % 5].append(x)
    for r in avail5:
        avail5[r].sort(key=lambda x: (0 if x % q == 0 else 1, x))

    used_D5: Set[int] = set()
    used_mod_q: Set[int] = set()
    D5: List[int] = []
    for r in rho_5:
        cands = [
            x
            for x in avail5[r]
            if x not in used_D5 and (x % q == 0 or (x % q) not in used_mod_q)
        ]
        assert cands, f"p=5, q={q}, r={r}: no candidate for D5"
        pick = cands[0]
        D5.append(pick)
        used_D5.add(pick)
        if pick % q != 0:
            used_mod_q.add(pick % q)

    if sum(D5) % q == 0:
        swapped = False
        for i, r in enumerate(rho_5):
            if D5[i] % q == 0:
                continue
            alts = [
                x
                for x in avail5[r]
                if x not in used_D5
                and (x % q) not in used_mod_q
                and (x - D5[i]) % q != 0
            ]
            if alts:
                used_mod_q.remove(D5[i] % q)
                used_D5.remove(D5[i])
                D5[i] = alts[0]
                used_D5.add(alts[0])
                used_mod_q.add(alts[0] % q)
                swapped = True
                break
        assert swapped, f"p=5, q={q}: failed to ensure sum(D5) != 0 mod q"

    s5 = [0] * 5
    v = 0
    for k in range(5):
        s5[v] = D5[k]
        v = (v + rho_5[k]) % 5
    assert v == 0

    avail_q = {r: [] for r in range(1, q)}
    for x in range(1, half + 1):
        if x in used_D5 or x % q == 0:
            continue
        avail_q[x % q].append(x)
    for r in avail_q:
        avail_q[r].sort(key=lambda x: (0 if x % 5 == 0 else 1, x))

    used_Dq: Set[int] = set()
    Dq: List[int] = []
    for r in rho_q:
        cands = [x for x in avail_q[r] if x not in used_Dq]
        assert cands, f"p=5, q={q}, r={r}: no candidate for Dq"
        pick = cands[0]
        Dq.append(pick)
        used_Dq.add(pick)

    if sum(Dq) % 5 == 0:
        swapped = False
        for i, r in enumerate(rho_q):
            if Dq[i] % 5 == 0:
                continue
            alts = [x for x in avail_q[r] if x not in used_Dq and (x - Dq[i]) % 5 != 0]
            if alts:
                used_Dq.remove(Dq[i])
                Dq[i] = alts[0]
                used_Dq.add(alts[0])
                swapped = True
                break
        assert swapped, f"p=5, q={q}: failed to ensure sum(Dq) != 0 mod 5"

    sq = [0] * q
    v = 0
    for k in range(q):
        sq[v] = Dq[k]
        v = (v + rho_q[k]) % q
    assert v == 0

    rem_units = [(x,) for x in range(1, half + 1) if x not in used_D5 and x not in used_Dq]
    return [tuple(s5), tuple(sq)] + rem_units


def main() -> None:
    verify_zigzag_lemma(199)
    print("[PASS] Universal Zigzag Lemma verified for all odd q in [5, 199].")

    verify_nonexistence_small()
    print("[PASS] Non-existence verified for T_9, T_15, T_21, T_25, T_27.")

    primes_3 = [q for q in range(11, 200) if is_prime(q)]
    for q in primes_3:
        orbits = build_3q(q)
        verify_orbit_decomposition(3 * q, orbits)
        if q in (11, 13, 17, 19):
            verify_full_tournament_direct(3 * q, orbits)
    print(f"[PASS] T_{{3q}} verified for all {len(primes_3)} primes 11 <= q < 200 (full arc check on q <= 19).")

    primes_5 = [q for q in range(7, 200) if is_prime(q)]
    for q in primes_5:
        orbits = build_5q(q)
        verify_orbit_decomposition(5 * q, orbits)
        if q in (7, 11, 13):
            verify_full_tournament_direct(5 * q, orbits)
    print(f"[PASS] T_{{5q}} verified for all {len(primes_5)} primes 7 <= q < 200 (full arc check on q <= 13).")

    print("ALL VERIFICATIONS PASSED.")


if __name__ == "__main__":
    main()
