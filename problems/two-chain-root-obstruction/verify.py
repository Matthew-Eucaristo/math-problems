"""Compare component multiplication with direct splits and pairing searches."""
from collections import Counter
from itertools import combinations, permutations


def count(p):
    m = len(p)//2
    front = Counter({0: 1})
    colors = {}
    for i in range(len(p)):
        if i in colors:
            continue
        queue = [i]
        colors[i] = 0
        sizes = [0, 0]
        while queue:
            x = queue.pop()
            sizes[colors[x]] += 1
            for y in range(len(p)):
                if (x-y)*(p[x]-p[y]) >= 0:
                    continue
                if y in colors:
                    if colors[y] == colors[x]:
                        return 0
                else:
                    colors[y] = 1-colors[x]
                    queue.append(y)
        nxt = Counter()
        for j in front:
            for size in sizes:
                nxt[j+size] += front[j]
        front = nxt
    assert front[m] % 2 == 0
    return front[m]//2


def splits(p):
    m = len(p)//2
    return sum(all(q == sorted(q) for q in
                   ([x for i, x in enumerate(p) if i in a],
                    [x for i, x in enumerate(p) if i not in a]))
               for a in combinations(range(len(p)), m) if 0 in a)


def pairs(p):
    if not p:
        return True
    return any(p[0] < p[j] and pairs(p[1:j]+p[j+1:]) for j in range(1, len(p)))


if __name__ == "__main__":
    for m in (1, 2, 3):
        exceptions = []
        for p in permutations(range(2*m)):
            value = count(p)
            assert value == splits(p)
            if value and not pairs(p):
                exceptions.append(p)
        assert exceptions == ([tuple(range(m, 2*m))+tuple(range(m))] if m%2 else [])
        print(m, exceptions)
