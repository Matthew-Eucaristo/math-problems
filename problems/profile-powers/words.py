"""Exercise the two-sided insertion on explicit permutations."""
from itertools import combinations


def rectangles(X, sizes):
    return [(X % h, -X % h) for h in sizes]


def word(n, sizes):
    L = max(sizes)
    order = list(range(L))
    for X in range(L, n, L):
        boxes = rectangles(X, sizes)
        for t in range(L, 0, -1):
            f = max((a for a, b in boxes if t > L - b), default=0)
            where = order.index(X - L + f - 1) + 1 if f else 0
            order.insert(where, X + t - 1)
    w = [0] * n
    for v, t in enumerate(order, start=1):
        w[t] = v
    assert sorted(w) == list(range(1, n + 1))
    for X in range(L, n, L):
        assert w[X] < w[X - L]
    return w


def positive(w, sizes):
    L = max(sizes)
    for h in sizes:
        parts = []
        for t in range(0, len(w), L):
            X = t + L
            a, b = X % h, -X % h
            if a:
                parts.append(w[t:t + a] + w[X + L - b:X + L])
            end = X - (-t % h)
            assert t + a <= end and (end - t - a) % h == 0
            parts.extend(w[i:i + h] for i in range(t + a, end, h))
        assert sorted(v for part in parts for v in part) == sorted(w)
        assert all(len(part) == h and part == sorted(part) for part in parts)


def boundary(w, sizes):
    L = max(sizes)
    overlap = isolated = 0
    for X in range(L, len(w), L):
        boxes = rectangles(X, sizes)
        A, B = (max(side) for side in zip(*boxes))
        if A + max((-X + L) % h for h in sizes) > L:
            overlap += 1
            continue
        if B + max((X + L) % h for h in sizes) > L:
            continue
        isolated += 1
        assert not w[:X-L] or min(w[:X-L]) > max(w[X:])
        assert not w[X+L:] or max(w[X+L:]) < min(w[:X])
        for s in range(1, L + 1):
            for t in range(1, L + 1):
                assert (w[X-L+s-1] < w[X+t-1]) == any(
                    s <= a and t > L - b for a, b in boxes
                )
    return overlap, isolated


def check_omission(w, sizes, d, method):
    """Check cut deletions against the actual order using longest paths.

    An H-chain meeting both surviving sides must start in the surviving
    left set or have an earlier start. Allow all preceding entries and
    remember whether the chain visited the left set, then the right set.
    """
    L, H = max(sizes), len(w) // d
    active = [h for h in sizes if h > H]
    if not active or H >= L or any(h % H == 0 for h in sizes):
        return 0
    if len(active) == len(sizes):
        return 0
    for i in range(1, len(w) // L):
        label = method(L, H, active, i)
        if label:
            break
    else:
        return 0
    X = i * L
    s = X % H
    erase = H - s - 1 if label == "both" else 0
    # Longest increasing subsequence after passing the successive tests.
    states = []
    for j, v in enumerate(w):
        best = [1, 0, 0]
        for u, prev in zip(w, states):
            if u < v:
                for a, length in enumerate(prev):
                    if length:
                        best[a] = max(best[a], length + 1)
        if j < X and not (X - L <= j < X - L + s - 1):
            best[1] = best[0]
        if j >= X and not (X + L - erase <= j < X + L):
            best[2] = best[1]
        states.append(best)
    assert max(row[2] for row in states) < H
    return 1


def direct():
    import runpy
    from pathlib import Path

    home = Path(__file__).resolve().parent
    possible = runpy.run_path(str(home.parent / "profile-sums/independent.py"))["possible"]
    tests = cases = 0
    for n in (18, 24, 30, 36, 42, 48, 54, 72, 105):
        ds = [k for k in range(2, n) if n % k == 0]
        for count in range(len(ds) + 1):
            for ks in combinations(ds, count):
                if any(b % a == 0 for a, b in combinations(ks, 2)):
                    continue
                w = word(n, [n // k for k in ks]) if ks else list(range(n, 0, -1))
                reachable = {0}
                for t in range(1, n):
                    if any(t - j in reachable for j in ks):
                        reachable.add(t)
                assert {k for k in ds if possible(w, k)} == reachable.intersection(ds)
                tests += len(ds)
                cases += 1
    print(cases, "direct profiles,", tests, "decisions")


def run():
    import runpy
    from pathlib import Path

    method = runpy.run_path(str(Path(__file__).with_name("verify.py")))["method"]
    total = overlaps = boundaries = omitted = 0
    for n in (30, 36, 60, 72, 90, 105, 120, 144, 180, 210, 216, 315, 432):
        ds = [j for j in range(2, n) if n % j == 0]
        for m in (2, 3, 4):
            for ks in combinations(ds, m):
                if any(b % a == 0 for a, b in combinations(ks, 2)):
                    continue
                sizes = [n // k for k in ks]
                w = word(n, sizes)
                positive(w, sizes)
                o, b = boundary(w, sizes)
                total += 1
                overlaps += bool(o)
                boundaries += b
                if n <= 120 or o:
                    omitted += sum(check_omission(w, sizes, d, method) for d in ds)
    print(total, "permutations,", overlaps, "with overlap,", boundaries, "isolated boundaries")
    print(omitted, "cut checks after ignoring smaller class sizes")
    direct()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
