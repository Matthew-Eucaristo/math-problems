from itertools import combinations, permutations, product


def direct(n, g):
    result = n+1
    for labels in permutations(range(1, n+len(g)+1)):
        ws = list(labels[:n])
        for (i, j), a in zip(g, labels[n:]):
            ws[i] += a
            ws[j] += a
        if all(ws[i] != ws[j] for i, j in g):
            result = min(result, len(set(ws)))
            if g and result == 2:
                break
    return result == 2 and n >= 2


def test(n, g):
    pool = set(range(1, n+len(g)+1))
    for classes in product([False, True], repeat=n):
        if len(set(classes)) != 2 or any(classes[i] == classes[j] for i, j in g):
            continue
        for labels in permutations(sorted(pool), len(g)):
            sums = [0]*n
            for (i, j), v in zip(g, labels):
                sums[i] += v
                sums[j] += v
            available = pool.difference(labels)
            low = min(available)+max(a for a, c in zip(sums, classes) if not c)
            rest = available.difference(low-a for a, c in zip(sums, classes) if not c)
            high = min(rest)+max(a for a, c in zip(sums, classes) if c)
            if low != high and {(high if c else low)-a for a, c in zip(sums, classes)} == available:
                return True
    return False


def main():
    checked = 0
    for n in range(7):
        edges = list(combinations(range(n), 2))
        for size in range(min(8-n, len(edges))+1):
            for graph in combinations(edges, size):
                assert direct(n, graph) == test(n, graph), (n, graph)
                checked += 1
    print(f"matched unrestricted total labelings on {checked} labeled graphs")


if __name__ == "__main__":
    main()
