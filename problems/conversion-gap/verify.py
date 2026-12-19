from itertools import combinations_with_replacement, product


def loads(values, bins, max_load):
    states = {(0,)*bins}
    for value in sorted(values, reverse=True):
        nxt = set()
        for state in states:
            for i, used in enumerate(state):
                if used + value > max_load or (i and state[i-1] == used):
                    continue
                nxt.add(tuple(sorted(state[:i] + (used + value,) + state[i+1:])))
        states = nxt
        if not states:
            break
    return states


def options(weights, m, target, k):
    items = [4*v for v in (*weights, *((target,)*k))] + [1]
    n = m + k
    for keep in product((False, True), repeat=len(items)):
        fixed = [v for v, tag in zip(items, keep) if tag]
        lost2 = sum(items) - sum(fixed)
        total2 = 2*sum(fixed) + lost2
        if loads(fixed, n, total2//(2*n)):
            yield len(items)-len(fixed), lost2


if __name__ == "__main__":
    counts = [0, 0]
    for m in (2, 3):
        for weights in combinations_with_replacement(range(1, 5), 4):
            target, rem = divmod(sum(weights), m)
            if rem:
                continue
            packed = any(all(sum(v for i, v in enumerate(weights) if assignment[i] == j)
                             == target for j in range(m))
                         for assignment in product(range(m), repeat=len(weights)))
            for k in (2, 3, 4):
                counts[packed] += 1
                results = set(options(weights, m, target, k))
                assert results
                assert ((1, 1) in results) == packed
                assert all((packed and p == (1, 1)) or (p[0] >= k and p[1] >= 4*k*target)
                           for p in results)
    print(f"{counts[1]} equal packings and {counts[0]} failures checked at all conversion choices")
    for w in [(1, 2, 2, 3), (1, 1, 1, 5)]:
        answers = list(options(w, 2, 4, 4))
        print(w, "min conversions", min(a for a, _ in answers),
              "min twice loss", min(b for _, b in answers))
