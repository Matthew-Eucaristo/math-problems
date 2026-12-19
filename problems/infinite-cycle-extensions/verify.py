from itertools import combinations, product


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def allowed(e, b):
    return [i for i in range(b(e) + 1) if e <= b(i)]


def check_window(stars, b, demand, m):
    states = {0}
    edges = set(range(m+1)).union(*stars[:m+1])
    for e in sorted(edges):
        choices = {sum(1 << (i*(m+1) + v) for i in labels
                       for v in range(m+1) if e in stars[v])
                   for labels in combinations(allowed(e, b), demand[e])}
        states = {s ^ t for s in states for t in choices}
    return 0 in states


def by_cycles(stars, b, limit, m):
    edges = sorted(set(range(m+1)).union(*stars[:m+1]))
    states = {(0,)*len(edges)}
    for i in range(1 + max(b(e) for e in edges)):
        cycles = [set(c) for c in subsets([e for e in edges if i in allowed(e,b)])
                  if all(len(star.intersection(c)) % 2 == 0 for star in stars[:m+1])]
        updated = set()
        for s, c in product(states, cycles):
            x = tuple(v + (e in c) for e, v in zip(edges, s))
            if max(x) <= limit:
                updated.add(x)
        states = updated
    return states, edges


def additional(i):
    if not i:
        return {0, 1, 4, 5}
    assert i % 6 == 1
    return {i-1+x for x in (0, 1, 2, 3, 4, 6, 7, 11)}


def ladder(n):
    prescribed = [{6*j+x for x in (2, 3, 5, 10)} for j in range(n+2)]
    extra = {i: additional(i) for i in [0] + [6*j+1 for j in range(n+2)]}
    stars = []
    for j in range(n+1):
        for lane in (0, 1):
            stars.append({6*j+lane, 6*j+4} | ({6*j-4+lane} if j else set()))
            stars.append({6*j+lane, 6*j+2+lane, 6*j+5})
    for e in range(6*n):
        fixed = sum(e in c for c in prescribed)
        labels = [i for i, c in extra.items() if e in c]
        assert fixed <= 1 and len(labels) == 2-fixed
        assert all(abs(e-i) <= 10 for i in labels)
    for star in stars:
        assert all(len(star & c) % 2 == 0 for c in prescribed + list(extra.values()))


if __name__ == "__main__":
    cases = hits = 0
    for stars in ([{0,2},{0,1},{1,2}], [{0,1,2},{0,1,2}],
                  [{0,1,3},{0,2,4},{1,2},{3,4}]):
        for b in (lambda e: e+1, lambda e: 2, lambda e: 4, lambda e: (3*e+2)%5):
            for m in range(len(stars)):
                feasible, edges = by_cycles(stars, b, 2, m)
                for d in product((0,1,2), repeat=len(edges)):
                    result = check_window(stars, b, dict(zip(edges, d)), m)
                    assert result == (d in feasible)
                    cases += 1
                    hits += result
    assert 0 < hits < cases
    print(cases, "windows agree with direct cycle enumeration,", hits, "feasible")
    ladder(100)
    print("First 600 edges of the half-ladder and 404 vertex parities passed")
