"""Compute resolving-subset profiles directly from all-pairs tree distances."""
from functools import cache
from itertools import combinations, combinations_with_replacement


@cache
def profile(first, second):
    tree = [[1], [0]] if second else [[]]
    for root, lengths in enumerate((first, second)):
        for size in lengths:
            u = root
            for _ in range(size):
                tree[u].append(len(tree))
                tree.append([u])
                u = len(tree) - 1
    n = len(tree)
    dist = []
    for i in range(n):
        row = [-1] * n
        row[i] = 0
        queue = [i]
        for v in queue:
            for w in tree[v]:
                if row[w] == -1:
                    row[w] = row[v] + 1
                    queue.append(w)
        dist.append(row)
    masks = [sum(1 << v for v in range(n) if a[v] != b[v])
             for a, b in combinations(dist, 2)]
    counts = [0] * (n+1)
    for s in range(1 << n):
        if all(s & mask for mask in masks):
            counts[s.bit_count()] += 1
    return counts


def check():
    total = 0
    for other in [(), (1, 1), (1, 1, 1)]:
        for count in range(2 if other else 3, 6):
            for sizes in combinations_with_replacement(range(1, 9), count):
                if sum(sizes) + sum(other) > 10:
                    continue
                for i, j in combinations(range(count), 2):
                    if sizes[j] - sizes[i] < 2:
                        continue
                    new = list(sizes)
                    new[i] += 1
                    new[j] -= 1
                    a = profile(sizes, other)
                    b = profile(tuple(sorted(new)), other)
                    assert all(x <= y for x, y in zip(a, b)), (sizes, other)
                    assert (a != b) == (count >= 3)
                    total += 1
    print(f'{total} transfers checked by exact distance-vector comparisons')
    print('Resolving subsets by size:', profile((1, 1, 3), ()), profile((1, 2, 2), ()))


if __name__ == '__main__':
    check()
