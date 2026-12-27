"""Independent height-seven bound via incoming branches and backward path costs.

Uses only Python 3.10+. Run with assertions enabled. No input files.
"""

from functools import cache


def neighbors(z, h):
    # q = 2*a + b + orientation. The odd orientation points down.
    q, b = z
    yield q - 1, b
    yield q + 1, b
    other = b + (1 if (q - b) % 2 else -1)
    if 0 <= other < h:
        yield q, other


@cache
def endpoints(weights, h):
    """Try all moves within a connected set of at most four cells."""
    if len(weights) == 1:
        return {weights[0][0]}
    answer = set()
    for x, a in weights:
        for y, b in weights:
            if b >= a and y in neighbors(x, h):
                fresh = dict(weights)
                del fresh[x]
                fresh[y] += a
                answer.update(endpoints(tuple(sorted(fresh.items())), h))
    return answer


@cache
def small(z, h):
    sets = {frozenset([z])}
    result = []
    for k in range(1, 5):
        if k > 1:
            sets = {
                s | {w} for s in sets for v in s for w in neighbors(v, h) if w not in s
            }
        for s in sets:
            if z in endpoints(tuple((v, 1) for v in sorted(s)), h):
                result.append(s)
    return result


def patterns(h):
    # Each branch received at the final root has at most four cells.
    # Scan the rows within each slice in descending order.
    shapes = set()
    for q in (0, 1):
        for b in range(h):
            root = (q, b)
            frontier = {frozenset([root])}
            for step in range(4):
                for s in frontier:
                    assert len(s) <= 8
                    start = min(x for x, _ in s)
                    shapes.add(
                        (
                            start % 2,
                            sum(1 << (h * (x - start) + h - 1 - y) for x, y in s),
                        )
                    )
                if step < 3:
                    frontier = {
                        s | t
                        for s in frontier
                        for w in neighbors(root, h)
                        if w not in s
                        for t in small(w, h)
                        if len(t) <= len(s) and s.isdisjoint(t)
                    }
    return shapes


def catalogue():
    shapes = patterns(7)
    opts = [[] for _ in range(14)]
    for parity, bits in shapes:
        i = (bits & -bits).bit_length() - 1
        assert 0 <= i < 7
        opts[7 * parity + i].append(bits >> i)
    assert len(shapes) == 734
    return opts


def graph(opts):
    # Saturate the reachable sets, indexing vertices locally within each phase.
    ids = [{} for _ in range(14)]
    ids[0][0] = 0
    arcs = [[] for _ in range(14)]
    while len(ids[0]) != len(arcs[0]):
        for phase, tiles in enumerate(opts):
            following = ids[(phase + 1) % 14]
            row = arcs[phase]
            for mask, index in ids[phase].items():
                if index < len(row):
                    continue
                assert index == len(row)
                if mask & 1:
                    key = mask >> 1
                    row.append(following.setdefault(key, len(following)))
                else:
                    out = []
                    for t in tiles:
                        if not mask & t:
                            key = (mask | t) >> 1
                            out.append(following.setdefault(key, len(following)))
                    assert out
                    row.append(tuple(out))
    assert all(len(row) == len(layer) for row, layer in zip(arcs, ids))
    return arcs


def run():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    arcs = graph(catalogue())
    states = sum(map(len, arcs))
    edges = sum(1 if type(t) is int else len(t) for row in arcs for t in row)
    print("Independent sweep:", states, "states,", edges, "edges", flush=True)

    # D_l(s) = cheapest cost of l periods starting at s, terminal state free.
    # A repeated vector up to an additive shift persists by the recurrence.
    dist = [0] * len(arcs[0])
    history = [dist]
    for lap in range(1, 61):
        for row in reversed(arcs):
            new = []
            append = new.append
            for t in row:
                if type(t) is int:
                    append(dist[t])
                else:
                    best = dist[t[0]]
                    for k in t:
                        if dist[k] < best:  # noqa: PLR1730 - inner loop over millions of edges
                            best = dist[k]
                    append(best + 1)
            dist = new
        history.append(dist)
        if lap >= 7 and all(x == y + 13 for x, y in zip(dist, history[lap - 7])):
            print(f"D({lap}) = D({lap - 7}) + 13 on all {len(dist)} starting states")
            return
    raise AssertionError("No certified shift found")


if __name__ == "__main__":
    run()
