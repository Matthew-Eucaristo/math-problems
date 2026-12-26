"""Exact grid checks and an illustrative profile sample. Standard library only."""
from itertools import accumulate
from math import sqrt
from statistics import NormalDist


def seeds(n, h=0, p=""):
    if n == 0:
        yield p
        return
    if h < n:
        yield from seeds(n - 1, h + 1, p + "0")
    if h:
        yield from seeds(n - 1, h - 1, p + "1")


def read(b, x, y):
    tapes = (x, y)
    pos = [0, 0]
    word = []
    mark = None
    for t in range(len(x) + len(y)):
        if b == 0 and pos[0] == len(x) - 1:
            mark = t
        v = tapes[b][pos[b]]
        word.append(v)
        pos[b] += 1
        b = int(v)
    assert pos == [len(x), len(y)]
    return "".join(word), mark


def runs(tape, switch):
    # A maximal visit ends at the first bit that switches the selected tape.
    start = 0
    for i, bit in enumerate(tape, 1):
        if bit == switch:
            yield tape[start:i]
            start = i
    if start < len(tape):
        yield tape[start:]


def by_runs(p, b, insert):
    x = p if b else p + ("01" if insert else "1")
    y = p if b else p[:-1]
    queues = [list(runs(x, "1")), list(runs(y, "0"))]
    ordered = queues[b], queues[1-b]
    pieces = [ordered[i % 2][i // 2] for i in range(sum(map(len, queues)))]
    return "".join(pieces) + ("1" if insert else "")


def heights(word):
    return list(accumulate((1 if c == "0" else -1 for c in word), initial=0))


def half(p, mode, j, audit=False):
    b = (j % 2) ^ int(mode == "10")
    insert = b == 0 and mode in ("B", "S")
    cut = 2 if b == 0 and mode in ("A", "S") else 0
    add = 2 if b == 1 and mode in ("A", "S") else 0
    raw, mark = read(b, p if b else p + "1", p if b else p[:-1])
    if insert:
        assert raw[mark:] == "1" * (len(raw)-mark)
        edited = raw[:mark] + "0" + raw[mark:] + "1"
    else:
        edited = raw
    if cut:
        assert edited.startswith("01")
    q = ("01" if add else "") + edited[cut:]
    if not audit:
        return q
    assert edited == by_runs(p, b, insert)
    parent, child = heights(p) + [-1], heights(q)
    assert min(child) == child[-1] == 0
    if j + 1 >= 4:
        assert all(h or (i == 2 and mode in ("A", "S") and b)
                   for i, h in enumerate(child[1:-1], 1))
    checked = external = 0
    for t in range(add + 1, len(q)):
        r = int(insert and t + cut > mark)
        delta = cut - add - r
        s = t + delta
        c = int(raw[s-1])
        # Twice the shifts in units of parent grid cells.
        ep, em = delta - r + 2*(c-b), delta + r - 2*(c-b)
        assert max(abs(ep), abs(em)) <= 6
        a, d = t + child[t] + ep, t - child[t] + em
        assert a % 2 == d % 2 == 0
        i, l = a//2, d//2
        assert 0 <= i <= len(p) + 1 - b and 0 <= l <= len(p)
        assert i + l == s and child[t] == parent[i] + parent[l] + r
        checked += 1
        external += i > len(p)
    return q, checked, external


def main():
    if not __debug__:
        raise SystemExit("Run without optimization")
    cases = points = external = 0
    for n in range(2, 11, 2):
        for seed in seeds(n):
            for mode, offset in (("A",-2), ("B",4), ("S",2), ("01",0), ("10",0)):
                if mode in ("A", "S") and not seed.startswith("01"):
                    continue
                p = seed
                cases += 1
                for j in range(8):
                    p, m, e = half(p, mode, j, True)
                    assert abs(3*len(p) - (3*n+offset)*2**(j+1)) < 6
                    points += m
                    external += e
    print(cases, "seed/phase pairs,", points, "grid identities,", external, "external")
    normal = NormalDist()
    target = [normal.pdf(normal.inv_cdf(i/256)) for i in range(1, 256)]
    for mode in ("A", "B", "S"):
        p = "01"
        for j in range(16):
            p = half(p, mode, j)
            if j + 1 in (4, 8, 12, 16):
                h = heights(p)
                def scaled(i):
                    t, r = divmod(i * len(p), 256)
                    return sqrt(j+1)*((256-r)*h[t]+r*h[t+1])/(256*len(p))
                error = max(abs(scaled(i)-v) for i, v in enumerate(target, 1))
                print(mode, "k =", j+1, "length", len(p), "sample max %.7f" % error)


if __name__ == "__main__":
    main()
