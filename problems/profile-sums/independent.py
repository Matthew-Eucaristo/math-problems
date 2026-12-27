"""Use inversion neighborhoods and integer multiplicities, without position-order search."""

import runpy
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path


def possible(word, k):
    n = len(word)
    size = n // k
    types = Counter(
        tuple(j for j, y in enumerate(word) if (x - y) * (i - j) < 0)
        for i, x in enumerate(word)
    )
    neighbors = list(types)
    representative = [
        next(
            i
            for i, x in enumerate(word)
            if tuple(j for j, y in enumerate(word) if (x - y) * (i - j) < 0) == t
        )
        for t in neighbors
    ]
    conflict = [{j for j, x in enumerate(representative) if x in t} for t in neighbors]

    @cache
    def solve(c):
        if not any(c):
            return True
        # The most constrained nonempty type must occur in some remaining chain.
        i = max(
            (i for i, x in enumerate(c) if x),
            key=lambda j: sum(c[h] for h in conflict[j]),
        )
        free = {j for j, v in enumerate(c) if v and j not in conflict[i]}

        def fill(counts, options, left):
            if not left:
                return solve(counts)
            if sum(counts[j] for j in options) < left:
                return False
            t = max(options, key=counts.__getitem__)
            rest = options - {t}
            for take in range(min(left, counts[t]), 0, -1):
                updated = counts[:t] + (counts[t] - take,) + counts[t + 1 :]
                if fill(updated, rest - conflict[t], left - take):
                    return True
            return fill(counts, rest, left)

        return fill(c[:i] + (c[i] - 1,) + c[i + 1 :], free, size - 1)

    return solve(tuple(types.values()))


def run():
    constructor = runpy.run_path(str(Path(__file__).with_name("verify.py")))["witness"]
    num = 0
    for n in (30, 42, 70):
        ds = [d for d in range(2, n) if not n % d]
        seen = 0
        for bits in product((False, True), repeat=len(ds)):
            wanted = {d for d, b in zip(ds, bits) if b}
            if any(b % a == 0 and b not in wanted for a in wanted for b in ds):
                continue
            keys = tuple(
                a
                for a in sorted(wanted)
                if not any(a % b == 0 and b != a for b in wanted)
            )
            w = constructor(n, keys)
            if w is None:
                assert (
                    ds[0] in wanted
                    and ds[1] in wanted
                    and n // (2 * ds[1]) not in wanted
                )
                continue
            assert set(w) == set(range(1, n + 1)) and len(w) == n
            assert {d for d in ds if possible(w, d)} == wanted, (n, keys)
            seen += 1
            num += len(ds)
        assert seen == 17
    # Independently check Hall on all 2-by-3 tables at n=30.
    tables = 0
    for counts in product(range(11), repeat=3):
        if sum(counts) != 15:
            continue
        # Five groups each need six entries. Every union of j source
        # groups must have at least 6*j entries available.
        groups = [set(), set()]
        for j, a in enumerate(counts):
            block = set(range(10 * j, 10 * j + 10))
            groups.append(block)
            groups[0].update(sorted(block)[:a])
            groups[1].update(sorted(block)[a:])
        for j in range(1, 6):
            assert all(
                len(set.union(*subset)) >= 6 * j for subset in combinations(groups, j)
            )
        tables += 1
    print(num, "independent root decisions and", tables, "intersection tables checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
