"""Finite residual search for q=5, called by verify.py."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def upper_degrees(h, budget, cap):
    """All nonincreasing h-tuples >=4 with sum of excesses at most budget."""
    if not h:
        yield ()
        return
    for d in range(4, min(4+budget, cap)+1):
        for rest in upper_degrees(h-1, budget+4-d, d):
            yield (d,)+rest


def pieces(h, count, budget):
    """Every ordinary cubic component is a path or cycle on <=4 vertices.

    A pair-bearing edge consumes two cubic vertices and one upper
    incidence per endpoint, with zero contribution to F.
    """
    if count >= 2:
        for a, b in combinations_with_replacement(range(h), 2):
            yield 0, ((a,), (b,)), ((0, 1),), True
    for r in range(1, min(4, count)+1):
        for cycle in range(1+int(r >= 3)):
            internal = tuple((i, i+1) for i in range(r-1))
            if cycle:
                internal += ((0, r-1),)
            if len(internal) > budget:
                continue
            options = []
            for i in range(r):
                limit = 3-sum(i in e for e in internal)
                options.append([s for k in range(1, limit+1) for s in combinations(range(h), k)])
            for contacts in product(*options):
                if contacts > contacts[::-1]:
                    continue
                cost = len(internal)+sum(len(a)-1 for a in contacts)
                if cost <= budget:
                    yield cost, contacts, internal, False


def join(components, c, budget, edges, free, paired, start=0):
    """Multisets of attached cubic components in generator order."""
    if c == 0:
        if budget == 0 and 2*max(free) <= sum(free):
            yield edges, free, paired
        return
    b = len(free)
    for pos in range(start, len(components)):
        cost, contacts, internal, pair = components[pos]
        r = len(contacts)
        if r > c or cost > budget:
            continue
        # No remaining piece can cost more than twice its order.
        if budget-cost > 2*(c-r):
            continue
        rest = free+[3-int(pair)]*r
        extra = [(x, b+i) for i, nbr in enumerate(contacts) for x in nbr]
        extra.extend((b+i, b+j) for i, j in internal)
        for i, j in extra:
            rest[i] -= 1
            rest[j] -= 1
        if min(rest) >= 0:
            yield from join(components, c-r, budget-cost, edges+extra,
                            rest, paired+[int(pair)]*r, pos)


def cores(n, s, total, leaf, loop):
    for h in range(1, min(n, s)+1):
        for d in upper_degrees(h, total, n-1):
            excess = sum(d)-4*h
            c = 2*s+leaf-2*h-excess
            if c < 0 or h+c+leaf+2*loop > n:
                continue
            if (leaf or loop) and h > 1 and d[0] == d[1]:
                continue
            maximum = min(total-excess, (sum(d)-c-leaf-2*loop)//2, h*(h-1)//2)
            possible = list(combinations(range(h), 2))
            for size in range(h-1 if leaf or loop else 0, maximum+1):
                budget = total-excess-size
                if budget > 2*c:
                    continue
                options = list(pieces(h, c, budget))
                for upper in combinations(possible, size):
                    if leaf or loop:
                        raised = {j for i, j in upper if d[i] > d[j]}
                        if len(raised) != h-1:
                            continue
                    free = list(d)
                    free[0] -= leaf+2*loop
                    for i, j in upper:
                        free[i] -= 1
                        free[j] -= 1
                    if min(free) < 0:
                        continue
                    p = [2*loop]+[0]*(h-1)
                    for edges, singles, paired in join(options, c, budget, list(upper), free, p):
                        degrees = list(d)+[3]*c
                        assert sum(singles) % 2 == sum(paired) % 2 == 0
                        assert n == h+c+leaf+sum(singles)//2+sum(paired)
                        yield degrees, edges, singles, paired


def match_singles(slots):
    """Pair singleton incidences with distinct owners, allowing multiplicities."""
    if not any(slots):
        yield []
        return
    i = next(i for i, x in enumerate(slots) if x)
    choices = [j for j in range(i+1, len(slots)) if slots[j]]
    for partners in combinations_with_replacement(choices, slots[i]):
        rest = slots.copy()
        rest[i] = 0
        for j in partners:
            rest[j] -= 1
        if min(rest) >= 0:
            for tail in match_singles(rest):
                yield [(i, j) for j in partners]+tail


def match_pairs(owners):
    if not owners:
        yield []
        return
    for i in range(1, len(owners)):
        for tail in match_pairs(owners[1:i]+owners[i+1:]):
            yield [(owners[0], owners[i])]+tail


def screens(passes, data, leaf, triangle):
    degrees, high, slots, paired = data
    d, edges, prefs = degrees[:], high[:], [2*int(a > 0) for a in paired]
    if triangle:
        b = len(d)
        edges += list(combinations(range(b, b+3), 2))
        d += [3]*3
        prefs += [2]*3
        slots = slots+[0]*3
    # Check all high-high insertions before placing any singleton.
    single_low = [max(p, int(a > 0 or (i == 0 and leaf)))
                  for i, (p, a) in enumerate(zip(prefs, slots))]
    if not passes(d, edges, single_low):
        return
    if leaf:
        edges.append((0, len(d)))
        d.append(1)
        prefs.append(0)
    for singles in match_singles(slots):
        base = edges+[(v, len(d)+i) for i, ends in enumerate(singles) for v in ends]
        full = d+[2]*len(singles)
        prefix = prefs+[0]*len(singles)
        if passes(full, base, prefix):
            yield full, base, prefix


def exposed_pair_test(full, base, prefix, paired):
    """For a cubic owner i, display its paired low vertex x as well.

    Inserting xj for a high j leaves at most a one-vertex prefix at x.
    Keep every prefix at the owner of the mate, an upper estimate.
    """
    b = len(full)
    for i, count in enumerate(paired):
        if count != 1:
            continue
        p = prefix+[1]
        p[i] = 0
        for j, degree in enumerate(full):
            if i == j or degree < 3:
                continue
            d = full+[3]
            d[j] += 1
            adj = [[] for _ in d]
            for u, v in base+[(i, b), (j, b)]:
                if d[u] <= d[v]:
                    adj[u].append(v)
                if d[u] >= d[v]:
                    adj[v].append(u)

            def path(v, chain, length):
                return length >= 6 or any(path(w, chain | {w}, length+1)
                                          for w in adj[v] if w not in chain)
            if not any(path(a, {a}, 1+p[a]) for a in range(b+1)):
                return False
    return True


def verify_residuals(passes, saturated, defect, special):
    counts = Counter()
    survivors = Counter()
    completed = Counter()
    for triangle in (False, True):
        for leaf, loop in ((0, 0), (1, 0), (0, 1)):
            if triangle and (leaf or loop):
                continue
            for delta in range(-2, max(max(defect), max(special.values()))):
                for s in range(1, delta+2*leaf+loop+1):
                    n = 4*s-delta
                    if n < (5 if triangle else 6):
                        continue
                    goal = defect[n % 12]
                    if not triangle:
                        goal = special.get(n, goal)
                    if delta >= goal:
                        continue
                    total = delta-s+2*leaf+loop
                    for data in cores(n, s, total, leaf, loop):
                        counts[triangle, n] += 1
                        for full, base, prefix in screens(passes, data, leaf, triangle):
                            survivors[triangle, n] += 1
                            paired = data[-1]
                            if triangle:
                                assert not exposed_pair_test(full, base, prefix, paired)
                                continue
                            owners = [i for i, k in enumerate(paired) if k == 1]
                            for pairs in match_pairs(owners):
                                finished = base[:]
                                v = len(full)
                                for i, j in pairs+[(0, 0)]*loop:
                                    finished.extend(((i, v), (v, v+1), (j, v+1)))
                                    v += 2
                                assert v == n and len(finished) == n+s
                                assert [sum(i in e for e in finished) for i in range(n)] == full+[2]*(n-len(full))
                                completed[n] += 1
                                assert not saturated(n, finished)
    assert sum(v for (t, n), v in counts.items() if not t) == 121815
    assert sum(v for (t, n), v in counts.items() if t) == 120033
    assert survivors == {(False, 6): 1, (False, 7): 1, (False, 11): 1, (False, 13): 3,
                         (True, 13): 1}
    assert completed == {6: 1, 7: 1, 11: 3, 13: 17}
    print('Cores by (triangle present, residual order):', sorted(counts.items()))
    print('After screening:', sorted(survivors.items()))
    print('No graph survives. Full completions by order:', sorted(completed.items()))
