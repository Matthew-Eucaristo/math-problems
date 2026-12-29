"""Count pairs of partitions of row/column indices by marked subset recurrences."""
from functools import lru_cache
from itertools import product


def bits(size):
    return [1 << i for i in range(size)]


def blocks(left):
    """Choose the block containing the least remaining index."""
    tail = left & (left-1)
    part = tail
    while True:
        yield part | (left ^ tail)
        if not part:
            break
        part = (part-1) & tail


def partitions(left):
    if not left:
        yield ()
    else:
        for u in blocks(left):
            for rest in partitions(left ^ u):
                yield (u,)+rest


def unions(columns):
    support = [0]
    for c in columns:
        support += [s | c for s in support]
    return support


def partition_count(top, allowed):
    @lru_cache(None)
    def step(left):
        if not left:
            return 1
        return sum(step(left ^ b) for b in blocks(left) if allowed[b])
    return step(top)


def feasible_and_maximal(m, columns):
    """For each row partition, mark a block whenever it is the sole witness."""
    support = unions(columns)
    all_pairs = maximal = 0
    for delta in partitions((1 << m)-1):
        mark = []
        for s in support:
            witness = [1 << i for i, b in enumerate(delta) if b & s == b]
            mark.append(-1 if not witness else witness[0] if len(witness) == 1 else 0)

        @lru_cache(None)
        def visit(left, seen):
            if not left:
                return 1, int(seen.bit_count() >= len(delta)-1)
            total = count = 0
            for b in blocks(left):
                if mark[b] != -1:
                    x, y = visit(left ^ b, seen | mark[b])
                    total += x
                    count += y
            return total, count

        good, terminal = visit(len(support)-1, 0)
        all_pairs += good
        maximal += terminal
        visit.cache_clear()
    return all_pairs, maximal


def greatest(m, columns):
    """Inclusion-exclusion for the exact set of forced singleton rows."""
    support = unions(columns)
    top = (1 << m)-1
    answer = 0
    for forced in range(top+1):
        rest = top ^ forced
        forbidden = forced
        while True:
            allowed = []
            for s in support:
                if s.bit_count() == 1:
                    allowed.append(bool(s & (forced ^ forbidden)))
                else:
                    allowed.append(bool(s & forced) or (rest != 0 and rest & s == rest))
            sign = (-1)**forbidden.bit_count()
            answer += sign*partition_count(len(support)-1, allowed)
            if not forbidden:
                break
            forbidden = (forbidden-1) & forced
    return answer


def fixed(m, family):
    """Unmarked witness formula and fewest blocks, with columns already partitioned."""
    by_size = [0]*(m+1)
    for mask in range(1 << len(family)):
        bad = [s for i, s in enumerate(family) if mask & (1 << i)]
        allowed = [not any(u & s == u for s in bad) for u in range(1 << m)]

        @lru_cache(None)
        def ways(left, k):
            if not left or not k:
                return int(left == k == 0)
            return sum(ways(left ^ u, k-1) for u in blocks(left) if allowed[u])

        for k in range(1, m+1):
            by_size[k] += (-1)**mask.bit_count()*ways((1 << m)-1, k)
        ways.cache_clear()
    return sum(by_size), next((x for x in by_size if x), 0)


def counts(m, columns):
    a, b = feasible_and_maximal(m, columns)
    g = greatest(m, columns)
    support = unions(columns)
    u = f = 0
    for sigma in partitions(len(support)-1):
        other, few = fixed(m, [support[v] for v in sigma])
        u += other
        f += few
    assert u == a and 0 <= g <= f <= b <= a
    return a, g, b, f


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    assert counts(3, (3,)) == (4, 0, 3, 3)
    assert counts(3, (7, 7, 7)) == (25, 5, 5, 5)
    assert counts(3, (0, 0)) == (0, 0, 0, 0)
    for dims in [(3, (1, 6)), (4, (3, 5, 12)), (5, (7, 10, 19, 24))]:
        print(dims, counts(*dims))
    cases = 0
    for m, n in [(1, 3), (2, 3), (3, 3), (4, 2)]:
        for c in product(range(1 << m), repeat=n):
            counts(m, c)
            cases += 1
    print(cases, 'binary matrices, two feasible counts agree.')
