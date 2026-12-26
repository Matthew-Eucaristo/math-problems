"""Exact extremal recurrences, tested against independent tree generation."""
from functools import lru_cache
from collections import defaultdict


def optimum(n, degree=None, leaves=None):
    """Supply exactly one parameter. Maximize for degree or minimize for leaves."""
    assert (degree is None) != (leaves is None)
    choose = max if degree else min
    cap = degree or n - 1

    @lru_cache(None)
    def forest(d, k, size, budget):
        if k == 0:
            return 0 if size == budget == 0 else None
        if size < k or (leaves and not k <= budget <= size):
            return None
        choices = []
        for a in range(1, size-k+2):
            for b in range(min(a, budget)+1):
                rest = forest(d, k-1, size-a, budget-b)
                if rest is None:
                    continue
                for e in range(1, min(a, cap)+1):
                    child = forest(e, e-1, a-1, b-int(bool(leaves) and e == 1))
                    if child is not None:
                        choices.append(rest + (d-e)**2 + child)
        return choose(choices) if choices else None

    return forest(degree or 1, degree or 1, n-1, leaves-1 if leaves else 0)


def catalogue(n):
    # All labelled trees by Prüfer words, retaining one per sorted degree order.
    # Relabelling ensures that each isomorphism type has such a representative.
    from itertools import combinations_with_replacement, permutations
    by_degree, by_leaves = defaultdict(list), defaultdict(list)
    for multi in combinations_with_replacement(range(n), n-2):
        degree = [1+multi.count(i) for i in range(n)]
        if degree != sorted(degree):
            continue
        for code in set(permutations(multi)):
            left = degree[:]
            score = 0
            for v in code:
                u = left.index(1)
                left[u] -= 1
                left[v] -= 1
                score += (degree[u]-degree[v])**2
            x, y = [i for i in range(n) if left[i] == 1]
            score += (degree[x]-degree[y])**2
            by_degree[degree[-1]].append(score)
            by_leaves[degree.count(1)].append(score)
    return by_degree, by_leaves


def check():
    for n in range(3, 11):
        upper, lower = catalogue(n)
        for d in range(2, n):
            target = optimum(n, degree=d)
            assert max(upper[d]) == target
            gap = d*((d-1)**2*(n-1)+4*d-6-target)-(4*d-6)*(n-1)
            assert gap >= 0 and (gap == 0 or (n-1) % d != 0)
        for l in range(2, n):
            target = optimum(n, leaves=l)
            assert min(lower[l]) == target
            if l >= 3 and n >= 2*l-2:
                assert target == 2*l+2*max(0,3*l-2-n)
    print("All maxima and minima through order 10 passed.")


if __name__ == "__main__":
    check()
