#!/usr/bin/env python3
"""Independent verification for Problem 1 of arXiv:2611.38607 (double-star Cayley hosts)."""

import math


def ceil_div(x: int, y: int) -> int:
    return (x + y - 1) // y


def f_bound(a: int, b: int) -> int:
    return min(3 * (a + b) - math.gcd(a, b), 5 * max(a, b))


def F_h(a: int, b: int, h: int) -> int:
    return h * (2 * ceil_div(a + b, h) - 1 + ceil_div(a, h) + ceil_div(b, h))


def L_star_bruteforce(a: int, b: int) -> tuple[int, list[int]]:
    best = None
    mins = []
    for h in range(1, a + b):
        val = F_h(a, b, h)
        if best is None or val < best:
            best = val
            mins = [h]
        elif val == best:
            mins.append(h)
    return best, mins


def L_star_fast(a: int, b: int) -> int:
    """Exact O(sqrt(a+b)) evaluation using ceiling-breakpoint intervals."""
    k = a + b
    best = F_h(a, b, 1)
    h = 1
    while h < k:
        pa = ceil_div(a, h)
        pb = ceil_div(b, h)
        pk = ceil_div(k, h)
        val = h * (2 * pk - 1 + pa + pb)
        if val < best:
            best = val
        # Largest h' where ceil(n/h') >= c is (n - 1) // (c - 1) for c > 1, else infinity
        next_h = k
        for n, c in ((a, pa), (b, pb), (k, pk)):
            if c > 1:
                bound = (n - 1) // (c - 1)
                if bound < next_h:
                    next_h = bound
        h = next_h + 1
    return best


def U_envelope(a: int, b: int) -> int:
    """Compute U(a,b) = min_{A>=a, B>=b} f(A,B) over a provably sufficient box."""
    upper = f_bound(a, b)
    # Any (A, B) with f(A,B) <= upper satisfies 3(A+B) - min(A,B) <= upper or 5*max(A,B) <= upper.
    # In particular max(A,B) <= upper // 2 + 1 is strictly sufficient.
    lim = upper // 2 + 2
    best = upper
    for A in range(a, lim + 1):
        for B in range(b, lim + 1):
            val = f_bound(A, B)
            if val < best:
                best = val
    return best


def main() -> None:
    # 1. Exhaustive check for all 1 <= b <= a <= 200 (20,100 pairs)
    checked = 0
    for a in range(1, 201):
        for b in range(1, a + 1):
            l_val, mins = L_star_bruteforce(a, b)
            l_fast = L_star_fast(a, b)
            assert l_val == l_fast, f"Fast mismatch at ({a},{b}): {l_val} vs {l_fast}"
            # Verify every minimizer lies in Case 1: ceil((a+b)/h) == ceil(a/h) + ceil(b/h)
            for h in mins:
                assert ceil_div(a + b, h) == ceil_div(a, h) + ceil_div(b, h), (
                    f"Case 2 minimizer at ({a},{b}), h={h}"
                )
            # Also check U(a,b) = L_*(a,b) for a <= 60 (1,830 pairs)
            if a <= 60:
                u_val = U_envelope(a, b)
                assert l_val == u_val, f"L_* != U at ({a},{b}): {l_val} vs {u_val}"
            checked += 1
    print(f"[OK] Checked L_* = L_*_fast and Case-1 rigidity on {checked} pairs (1 <= b <= a <= 200),")
    print("     and direct U(a,b) = L_*(a,b) on all 1,830 pairs with 1 <= b <= a <= 60.")

    # 2. Verify Theorem 3 unbounded gap family: a = 3h - 1, b = 2h - 1 for h = 4..500
    for h in range(4, 501):
        a, b = 3 * h - 1, 2 * h - 1
        assert math.gcd(a, b) == 1
        fb = f_bound(a, b)
        assert fb == 15 * h - 7
        eta = L_star_fast(a, b)
        assert eta <= 14 * h
        assert fb - eta >= h - 7
    print("[OK] Verified unbounded gap family a=3h-1, b=2h-1 for h=4..500 (gap >= h-7).")

    # 3. Verify large pairs against O(sqrt(a+b))
    for a, b in [(100003, 66667), (999983, 500009), (10**7 + 19, 6 * 10**6 + 7)]:
        val = L_star_fast(a, b)
        assert val <= f_bound(a, b)
    print("[OK] Verified large-instance O(sqrt(a+b)) evaluation up to 10^7.")


if __name__ == "__main__":
    main()
