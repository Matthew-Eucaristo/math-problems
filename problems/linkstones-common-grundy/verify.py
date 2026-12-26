"""Enumerate vertex subsets directly, without transition-count formulas."""
from functools import cache
from itertools import combinations


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def check_graph(adj):
    full = (1 << len(adj)) - 1

    @cache
    def frontier(used):
        candidates = 0
        for i in members(used):
            candidates |= adj[i]
        return candidates & ~used

    @cache
    def grundy(used):
        options = set()
        available = frontier(used)
        take = available
        while take:
            options.add(grundy(used | take))
            take = (take - 1) & available
        return next(k for k in range(len(options) + 1) if k not in options)

    count = 0
    for used in range(1, full + 1):
        available = frontier(used)
        hidden = full ^ (available | used)
        if not hidden:
            assert grundy(used) == available.bit_count()
            continue
        neighborhoods = {adj[i] & available for i in members(hidden)}
        if len(neighborhoods) != 1 or 0 in neighborhoods:
            continue
        count += 1
        other = (available ^ neighborhoods.pop()).bit_count()
        answer = other if other < hidden.bit_count() else (full ^ used).bit_count()
        assert grundy(used) == answer, (adj, used)
    return count


def verify():
    count = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for selected in range(1 << len(edges)):
            adj = [0] * n
            for index in members(selected):
                i, j = edges[index]
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            count += check_graph(adj)
    print(f"Checked {count:,} positions with hidden vertices on 1,099 simple graphs.")


if __name__ == "__main__":
    verify()
