"""Finite checks for open game and probing questions. Run with Python 3.10+.

These tests use only the standard library. They establish the stated small
cases and provide no extrapolation beyond them. Each solved problem also
has a separate proof and verifier in its own directory.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def subtraction():
    """2612.36820 §9. Detect the first repeated full Grundy window."""
    best = Fraction(-1)
    winners = []
    count = 0
    for x, y, z in combinations(range(1, 26), 3):
        g = []
        seen = {}
        while True:
            if len(g) >= z:
                state = bytes(g[-z:])
                if state in seen:
                    start = seen[state]
                    stop = len(g) - z
                    break
                seen[state] = len(g) - z
            options = {g[-d] for d in (x, y, z) if len(g) >= d}
            g.append(next(k for k in range(4) if k not in options))
        # The repeated window supplies enough terms to inspect the wrap.
        assert not any(g[i] >= 2 and g[i+y] >= 2 for i in range(start, stop))
        # A period of an eventually periodic sequence is a multiple of its
        # least tail period. Roll the projected outcome period backwards.
        period = stop - start
        outcome = start
        while outcome and (g[outcome-1] == 0) == (g[outcome-1+period] == 0):
            outcome -= 1
        ratio = Fraction(start - outcome, z)
        if ratio > best:
            best, winners = ratio, []
        if ratio == best:
            winners.append((x, y, z, start, outcome))
        count += 1
    assert count == 2300 and best == Fraction(38, 23)
    assert (9, 20, 23, 126, 88) in winners
    print(f"2612.36820 §9: {count:,} triples (z ≤ 25), no periodic high y-edge. "
          f"Max excess/z = {best}, (x,y,z,Grundy,outcome) = {winners}.")


@cache
def fractions(n):
    """Tuples of all-ones and individual-doubling outputs for each tree."""
    if n == 1:
        return ((Fraction(1), Fraction(2)),)
    result = []
    for left in range(1, n):
        for a, b in product(fractions(left), fractions(n-left)):
            for op in (lambda u, v: 1 + u*v, lambda u, v: 1 + u/v):
                result.append(tuple(op(x, b[0]) for x in a) +
                              tuple(op(a[0], y) for y in b[1:]))
    return tuple(result)


@cache
def endpoints(n):
    """Every ordered binary tree with all internal nodes division.

    A root split after leaf i has its divisor ending at n. Right-subtree
    endpoints shift by i. The output tuple is ordered by division gap.
    """
    if n == 1:
        return ((),)
    return tuple(a + (n,) + tuple(v+i for v in b)
                 for i in range(1, n)
                 for a, b in product(endpoints(i), endpoints(n-i)))


def signs(e):
    return tuple((-1)**sum(i < j <= v for i, v in enumerate(e, 1))
                 for j in range(1, len(e)+2))


def classes(n):
    groups = defaultdict(list)
    for e in endpoints(n):
        groups[signs(e)].append(e)
    return groups


def response(e, colors):
    return tuple(int(colors[i] != colors[j-1]) for i, j in enumerate(e))


def partitions(n, prefix=()):
    """Restricted-growth words cover all probes up to color relabeling."""
    if n == len(prefix):
        yield prefix
        return
    for c in range(max(prefix, default=-1)+2):
        yield from partitions(n, prefix+(c,))


def probe_examples():
    # 21.3 Q1. The full 27-member common-endpoint family saturates
    # three ternary comparisons, even if more colors are available.
    family = [(t, t) + tuple(range(4, 30)) for t in range(3, 30)]
    assert len({signs(e) for e in family}) == 1
    probes = [(0, 1) + tuple((j // (3**d)) % 3 for j in range(27)) for d in range(3)]
    assert len({tuple(response(e, c) for c in probes) for e in family}) == 27
    print("2612.31624 §21.3 Q1: 27/27 addresses needed on the shared-endpoint family.")

    # Q2. Exhaust every first coloring up to relabeling on six inputs.
    six = classes(6)[(1, -1, 1, -1, 1, -1)]
    def codes(c):
        return tuple(response(e, c) for e in six)
    one = [codes(c) for c in partitions(6)]
    assert len(six) == 7 and len(one) == 203
    assert max(len(set(v)) for v in one) < 7
    assert any(len(set(zip(a, b))) == 7 for a, b in product(one, repeat=2))
    widths = []
    for p, q in combinations(range(5), 2):
        choices = defaultdict(set)
        for e in six:
            if e[p] == e[q]:
                choices[tuple(v for j, v in enumerate(e) if j not in (p,q))].add(e[p])
        widths.extend(map(len, choices.values()))
    assert max(widths) == 3
    print("2612.31624 §21.3 Q2: κ=3, cost two among 203 possible single probes.")

    # Q3. The two variable pairs occupy independent endpoint ranges.
    anchor = (3, 3, 4, 6, 6, 7)
    seven = classes(7)[signs(anchor)]
    def components(rows):
        domains = list(map(set, zip(*rows)))
        groups = [{i} for i, d in enumerate(domains) if len(d) > 1]
        for i, j in combinations(range(len(domains)), 2):
            if any(j+1 < u < v for u, v in product(domains[i], domains[j])):
                linked = [g for g in groups if i in g or j in g]
                assert linked
                groups = [g for g in groups if g not in linked] + [set.union(*linked)]
        return len(groups)
    selected = {e for e in seven if response(e, "0111222") == (1,0,0,1,0,0)}
    assert selected == {(a,a,4,b,b,7) for a,b in product((3,4),(6,7))}
    assert (components(seven), components(selected)) == (1, 2)
    print("2612.31624 §21.3 Q3: 0111222 → 100100 leaves two independent pairs.")

    # Q4. Independently count even stack closures up to the final boundary.
    stack = Counter({0: 1})
    for _ in range(23):
        nxt = Counter()
        for depth, ways in stack.items():
            for closed in range(0, depth + 1, 2):
                nxt[depth - closed + 1] += ways
        stack = nxt
    total = sum(stack.values())
    assert total == 2 * comb(34, 11) // 24 == 23841480
    assert (total - 1).bit_length() == 25
    print(f"2612.31624 §21.3 Q4: M(24)={total:,}, information bound 25.")

    # Q5. (ab)/c and a(b/c), both with signs ++−. Boundary levels
    # (1,2,1,1) mean multiplying the inputs by (2,1/2,1).
    def quotients(a, b, c):
        return a*b/c, b/c
    before = quotients(*map(Fraction, (3, 5, 7)))
    after = quotients(Fraction(6), Fraction(5, 2), Fraction(7))
    assert before[0] == 3*before[1] == after[0] == 6*after[1]
    assert before[1] != after[1]
    print("2612.31624 §21.3 Q5: one probe distinguishes (ab)/c and a(b/c).")

    # Q7. Drop the baseline and leaf-one observations.
    for n in range(2, 8):
        rows = fractions(n)
        assert len(rows) == 2**(n-1) * comb(2*n-2, n-1) // n
        assert len({r[2:] for r in rows}) == len(rows)
    print("2612.31624 §21.3 Q7: all 8,448 seven-leaf vectors are distinct.")


def discrepancies():
    """2612.31624 §21.3 Q6, restricted to two colors in each round."""
    example = [(5, 4, 4, 5, 6), (5, 5, 5, 5, 6)]
    assert all(response(example[0], c) == response(example[1], c)
               for c in ("011000", "000001"))

    def masks(lists):
        # Each bit stands for one unordered pair of candidates. A set bit
        # denotes a collision in one probe. Complementing both colors
        # changes no response, so fix the first color to zero.
        n = 1 + len(lists[0])
        answer = {}
        for tail in product((0,1), repeat=n-1):
            outputs = [response(e, (0,)+tail) for e in lists]
            mask = sum(1 << i for i, (a, b) in enumerate(combinations(outputs, 2)) if a == b)
            answer[mask] = outputs
        return answer

    def conflicts(lists, target):
        discrepancies = [tuple(x != y for x,y in zip(e,target)) for e in lists]
        return sum(1 << i for i, (a,b) in enumerate(combinations(discrepancies, 2)) if a != b)

    targets = 0
    for n in range(2, 9):
        for lists in classes(n).values():
            probes = masks(lists)
            both = {a & b for a,b in combinations_with_replacement(probes, 2)}
            for target in lists:
                wrong = conflicts(lists, target)
                assert any((collision & wrong) == 0 for collision in both)
                targets += 1
    print(f"2612.31624 §21.3 Q6: two fixed binary probes per target suffice "
          f"for {targets:,} pure-division targets with 2 to 8 leaves.")

    target = (7, 6, 5, 5, 6, 7, 9, 9)
    lists = classes(9)[signs(target)]
    assert target in lists and len(lists) == 55
    wrong = conflicts(lists, target)
    probes = masks(lists)
    for outputs in probes.values():
        # For each first response, require some second probe that has
        # no collision among the conflicting pairs inside this branch.
        branches = defaultdict(int)
        for i, (a,b) in enumerate(combinations(outputs, 2)):
            if a == b and (wrong >> i) & 1:
                branches[a] |= 1 << i
        assert any(all(mask & second for second in probes) for mask in branches.values())
    print(f"2612.31624 §21.3 Q6: at n=9 target {target} defeats all adaptive "
          "binary probe pairs. Unrestricted colors remain open.")


def octal():
    def moves(heap, code):
        for n, digit in enumerate(code, 1):
            left = heap - n
            if digit & 1 and left == 0:
                yield ()
            if digit & 2 and left > 0:
                yield (left,)
            if digit & 4:
                for j in range(1, left // 2 + 1):
                    yield (j, left-j)

    @cache
    def wins(position, side):
        code = ((1,4), (1,3))[side]
        for i, heap in enumerate(position):
            rest = position[:i] + position[i+1:]
            if any(not wins(rest+out, 1-side) for out in moves(heap, code)):
                return True
        return False

    assert [tuple(wins(p, side) for side in range(2))
            for p in ((1,), (2,), (3,), (1,1))] == [
                (True,True), (False,True), (False,False), (False,False)]
    print("2612.33204 Problem 8.2: 0.14:0.13 starter outcomes N, R, P, P "
          "on (1), (2), (3), (1,1).")
    options = [tuple(tuple(moves(h, c)) for c in ((1,4), (0,5))) for h in (1,2,4)]
    assert options == [(((),), ()), ((), ((),)), (((1,1),), ((1,1),))]
    print("2612.33204 Problem 8.7: 0.14:0.05 values on (1), (2), (4) "
          "are 1, −1, {2|2}.")


def linkstones():
    def orbit(i, j):
        return frozenset((u, v) for a, b in ((i,j), (j,i))
                         for u in (a, 7-a) for v in (b, 7-b))

    orbits = {orbit(i,j) for i,j in product(range(8), repeat=2)}
    assert len(orbits) == 10 and sum(map(len, orbits)) == 64
    cube = {frozenset(p[i] for i in range(6) if mask & (1 << i))
            for mask in range(1, 64) for p in permutations(range(6))}
    sizes = [sum(len(s) == i for s in cube) for i in range(1, 7)]
    assert sizes == [6,15,20,15,6,1]
    print(f"2612.31793 §6: 10 grid opening classes. Cube replies by size = {sizes}.")


def cop_number(adj, attack, limit=3):
    """Least fixed point on complete-information states before a cop turn."""
    vertices = range(len(adj))
    steps = [sorted({i, *neighbors}) for i, neighbors in enumerate(adj)]
    # A robber surviving with zero cops escapes forever. Solve each
    # larger cop count after the lower-count capture sets are known.
    forced = set()
    for count in range(1, limit+1):
        starts = list(combinations_with_replacement(vertices, count))
        next_teams = {team: {tuple(sorted(q)) for q in product(*(steps[i] for i in team))}
                      for team in starts}
        # A robber walking into an occupied vertex in the ordinary game
        # gets caught. An attack instead removes a single occupant.
        def after_robber(team, pos):
            for j in steps[pos]:
                remaining = team
                if j in team:
                    if not attack or team.count(j) > 1:
                        continue
                    k = team.index(j)
                    remaining = team[:k] + team[k+1:]
                yield remaining, j

        replies = {(team, r): set(after_robber(team, r))
                   for team in starts for r in vertices if r not in team}
        while True:
            safe_for_cops = {state for state, successors in replies.items()
                             if successors <= forced}
            new = {(team, r) for team,r in replies
                   if any(r in nxt or (nxt,r) in safe_for_cops for nxt in next_teams[team])}
            if new <= forced:
                break
            forced |= new
        if any(all(r in team or (team,r) in forced for r in vertices) for team in starts):
            return count
    raise AssertionError("Search limit is too small")


def cops():
    path = [{1}, {0,2}, {1,3}, {2}]
    cycle = [{(i-1) % 7, (i+1) % 7} for i in range(7)]
    complete = [set(range(4)) - {i} for i in range(4)]
    for graph, name, expected in ((path, "P4", (1,2)), (cycle, "C7", (2,3)),
                                  (complete, "K4", (1,1))):
        counts = tuple(cop_number(graph, attack) for attack in (False, True))
        assert counts == expected
        print(f"2612.35905 §7: {name} gives (c,cc) = {counts}.")


if __name__ == "__main__":
    subtraction()
    probe_examples()
    discrepancies()
    octal()
    linkstones()
    cops()
