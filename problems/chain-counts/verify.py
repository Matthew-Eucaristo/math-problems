"""Count unordered equitable increasing partitions with exact integer arithmetic."""

from functools import cache
from itertools import combinations, pairwise, permutations
from math import factorial


def normalize(w, k):
    w = tuple(w)
    if not w or sorted(w) != list(range(1, len(w) + 1)) or not 1 <= k <= len(w):
        raise ValueError("Use a nonempty permutation and 1 <= k <= n")
    return w


def weighted(w, k):
    """Polynomial on Av(132) union Av(213). Reject other patterns."""
    w = normalize(w, k)
    n = len(w)
    if n % k:
        return 0
    m = n // k

    def combine(left, right, s, length):
        after = [0] * (min(s + 1, k) + 1)
        for j, v in enumerate(left):
            if not v:
                continue
            assert j * m >= s
            after[j] += v * (j * m - s)
            if j < k:
                after[j + 1] += v * m
        out = [0] * (min(length, k) + 1)
        for i, x in enumerate(after):
            for j, y in enumerate(right[: k - i + 1]):
                out[i + j] += x * y
        return out

    def visit(seq):
        # Postorder traversal. Each pending frame stores a half-open interval.
        stack = [(0, n, None)]
        results = []
        while stack:
            lo, hi, mid = stack.pop()
            if lo == hi:
                results.append([1])
            elif mid is None:
                mid = seq.index(max(seq[lo:hi]), lo, hi)
                if lo < mid < hi - 1 and min(seq[lo:mid]) < max(seq[mid + 1 : hi]):
                    raise ValueError("Contains a 132 pattern")
                stack.extend(((lo, hi, mid), (mid + 1, hi, None), (lo, mid, None)))
            else:
                right = results.pop()
                left = results.pop()
                results.append(combine(left, right, mid - lo, hi - lo))
        assert len(results) == 1
        return results[0]

    try:
        values = visit(w)
    except ValueError:
        values = visit(tuple(n + 1 - x for x in reversed(w)))
    count, rem = divmod(values[k], factorial(m) ** k)
    assert rem == 0
    return count


def general(w, k):
    """Any permutation. Record chains in order of creation."""
    w = normalize(w, k)
    n = len(w)
    if n % k:
        return 0
    m = n // k
    dp = {(): 1}
    for x in w:
        new = {}
        for state, v in dp.items():
            if len(state) < k:
                t = state + ((x, 1),)
                new[t] = new.get(t, 0) + v
            for i, (last, d) in enumerate(state):
                if last < x and d < m:
                    t = state[:i] + ((x, d + 1),) + state[i + 1 :]
                    new[t] = new.get(t, 0) + v
        dp = new
    return sum(dp.values())


def direct(w, m):
    """Independent recursion on subsets. Follow the chain containing the smallest value."""

    @cache
    def solve(a):
        if not a:
            return 1
        start = a.index(min(a))
        total = 0
        for rest in combinations(range(start + 1, len(a)), m - 1):
            ids = (start,) + rest
            if all(a[i] < a[j] for i, j in pairwise(ids)):
                total += solve(tuple(x for i, x in enumerate(a) if i not in ids))
        return total

    return solve(w)


def check():
    inputs = tests = other = 0
    for n in range(1, 9):
        for w in permutations(range(1, n + 1)):
            good = not any(a < c < b for a, b, c in combinations(w, 3)) or not any(
                b < a < c for a, b, c in combinations(w, 3)
            )
            if not good:
                try:
                    weighted(w, 1)
                except ValueError:
                    pass
                else:
                    raise AssertionError(w)
                if n > 6:
                    continue
            inputs += good
            for k in range(1, n + 1):
                if n % k:
                    continue
                count = direct(w, n // k)
                assert general(w, k) == count, (w, k)
                if good:
                    assert weighted(w, k) == count, (w, k)
                    tests += 1
                else:
                    other += 1
    for k, m in ((4, 5), (20, 2), (7, 11), (30, 10), (2, 600)):
        n = k * m
        assert (
            weighted(range(1, n + 1), k)
            == factorial(n) // factorial(k) // factorial(m) ** k
        )
        assert weighted(range(n, 0, -1), k) == 0
    print(
        inputs,
        "permutations in the two classes,",
        tests,
        "three-way counts,",
        other,
        "more general checks",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
