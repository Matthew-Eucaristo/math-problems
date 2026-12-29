"""Generate all six claimed heights and verify the resulting binary grids."""
from itertools import combinations, product
from math import comb


def rounds(b):
    """A round-robin schedule. The dummy team sits out when b is odd."""
    m = b - (b % 2 == 0)
    for i in range(m):
        edges = {tuple(sorted(((i+j) % m, (i-j) % m)))
                 for j in range(1, (m+1)//2)}
        if b != m:
            edges.add((i, m))
        yield edges


def transfer(big, small):
    """Swap along one path with one more big edge than small edges."""
    diff = big ^ small
    for start in sorted(big-small):
        todo, path = [start], {start}
        while todo:
            a, b = todo.pop()
            for edge in diff-path:
                if a in edge or b in edge:
                    path.add(edge)
                    todo.append(edge)
        if len(path & big) == len(path & small) + 1:
            big.symmetric_difference_update(path)
            small.symmetric_difference_update(path)
            return
    raise AssertionError("no transfer path")


def schedule(b, colors):
    size = b-colors
    height = colors*comb(b, 2)//size
    parts = [matching for _ in range(colors) for matching in rounds(b)]
    assert len(parts) <= height
    parts.extend(set() for _ in range(height-len(parts)))
    while len(max(parts, key=len))-len(min(parts, key=len)) > 1:
        transfer(max(parts, key=len), min(parts, key=len))
    assert min(map(len, parts)) >= size
    return [sorted(m)[:size] for m in parts]


def label(parts, r):
    """Properly edge-color the schedule-to-pair incidence graph."""
    adj = {v: {} for v in range(len(parts))}
    for u, matching in enumerate(parts):
        for v in matching:
            adj.setdefault(v, {})
            a = next(x for x in range(r) if x not in adj[u])
            b = next(x for x in range(r) if x not in adj[v])
            if a != b:
                path, x, color = [u], u, b
                while color in adj[x]:
                    x = adj[x][color]
                    path.append(x)
                    color = a if color == b else b
                assert v not in path
                for x in path:
                    old_a, old_b = adj[x].pop(a, None), adj[x].pop(b, None)
                    if old_a is not None:
                        adj[x][b] = old_a
                    if old_b is not None:
                        adj[x][a] = old_b
            assert b not in adj[u] and b not in adj[v]
            adj[u][b], adj[v][b] = v, u
    return [adj[u] for u in range(len(parts))]


def words(b, r):
    for labels in label(schedule(b, r), r):
        word = [None]*b
        for color, (i, j) in labels.items():
            assert word[i] is None and word[j] is None
            word[i] = word[j] = color
        unused = (x for x in range(r) if x not in labels)
        yield [x if x is not None else next(unused) for x in word]


def verify_words(b, r):
    result = list(words(b, r))
    used = set()
    for word in result:
        assert len(word) == b and set(word) == set(range(r))
        for i, j in combinations(range(b), 2):
            if word[i] == word[j]:
                item = i, j, word[i]
                assert item not in used
                used.add(item)
    assert len(result) == r*comb(b, 2)//(b-r)
    return result


def lift(word):
    # A symbol specifies its same-color pair and the majority color.
    types = list(product(combinations(range(3), 2), (0, 1)))
    layer = []
    for sym in word:
        pair, color = types[sym]
        layer.append(tuple(color if i in pair else 1-color for i in range(4)))
    return layer


def test_stack(stack):
    # For any two rows and layers at most one column can agree in a given color.
    for layer, other in combinations(stack, 2):
        for i, j in combinations(range(4), 2):
            count = [0, 0]
            for a, b in zip(layer, other):
                if a[i] == a[j] == b[i] == b[j]:
                    count[a[i]] += 1
            assert max(count) <= 1


def main():
    for r in range(2, 11):
        for b in range(r+1, 2*r+1):
            result = verify_words(b, r)
            if r == 6:
                test_stack([lift(word) for word in result])
                print(f"N(3,{b}) = N(4,{b}) = {len(result)}")
    print("All 54 schedules checked, including the six stacks and their restrictions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
