"""A direct recursive map. Indices of the encoded slots are zero-based in code."""
from collections import Counter
from functools import lru_cache
from itertools import product

ORDER = "ACB"
JOIN = ({"AC", "CC", "CB"}, {"AC", "AB", "CB"})
ZERO = ("", "ACB")


def encode_gap(g):
    if g == "*":
        return g
    assert g and not {"BB", "TT"}.intersection(g[i:i+2] for i in range(len(g)-1))
    return "A"*g.endswith("T") + "C"*g.count("BT") + "B"*g.startswith("B")


def decode_gap(s):
    if s == "*":
        return s
    part = "T" * ("B" not in s) + "BT"*s.count("C") + "B" * ("A" not in s)
    assert encode_gap(part) == s
    return part


def ballot(w):
    a = b = c = 0
    for v in w:
        a += v == "A"
        c += v == "C"
        b += v == "B"
        if not a >= c >= b:
            return False
    return a == c == b


def mirror_j(w):
    return "C".join(t[::-1] for t in w.split("C"))


def mirror_k(w):
    # Elizalde 2501.07573v2, Definitions 3.1, 3.5, Theorem 2.1.
    k = len(w)//3
    arrows = [[[] for _ in range(k+1)] for _ in ORDER]
    for r in (1, 2):
        arrows[r][0].append(-1)
    count = [0, 0, 0]
    r = 0
    for v in w:
        target = ORDER.index(v)
        while r != target:
            delta = 1 if r < target else -1
            arrows[r][count[r]].append(delta)
            r += delta
        count[r] += 1
    for i in (1, 0):
        for upper, lower in zip(arrows[i], arrows[i+1]):
            if upper[:1] == [1] and lower[-1:] == [-1]:
                upper.pop(0)
                lower.pop()
            elif upper[:1] != [1] and lower[-1:] != [-1]:
                upper.insert(0, 1)
                lower.append(-1)
    count = [0, 0, 0]
    r = 2
    result = []
    for _ in w:
        while arrows[r][count[r]]:
            r += arrows[r][count[r]].pop(0)
        result.append(ORDER[r])
        count[r] += 1
    assert not any(any(row) for row in arrows)
    return "".join(result)


MIRROR = (mirror_j, mirror_k)


def mandatory(w, side):
    return [int(w[i:i+2] not in JOIN[side]) for i in range(len(w)-1)]


def unpack(slots, side):
    w = "".join(slots)
    if not w:
        return w, (len(slots),)
    positions = [i for i, s in enumerate(slots) for _ in s]
    slack = [positions[0]]
    slack.extend(j-i-d for i, j, d in zip(positions, positions[1:], mandatory(w, side)))
    slack.append(len(slots)-1-positions[-1])
    assert min(slack) >= 0 and ballot(w)
    return w, tuple(slack)


def pack(w, slack, side):
    if not w:
        return ("",)*slack[0]
    slots = [""]*slack[0] + [w[0]]
    for letter, d, extra in zip(w[1:], mandatory(w, side), slack[1:]):
        slots.extend([""]*(d+extra))
        slots[-1] += letter
    return tuple(slots + [""]*slack[-1])


def dual(slots, side):
    if side == 0:
        return tuple(encode_gap(decode_gap(s)[::-1]) for s in slots)
    return tuple("".join(c for c in ORDER if c not in s) for s in slots[::-1])


def convert(slots, side):
    w, slack = unpack(slots, side)
    return pack(match(w, side), slack, 1-side)


@lru_cache(maxsize=100000)
def match(w, side):
    """Transport a ballot word at its minimum number m of slots."""
    if not w:
        return ""
    k = len(w)//3
    m = 1 + sum(mandatory(w, side))
    if m >= 2*k:
        return MIRROR[1-side](match(MIRROR[side](w), side))
    assert k <= m
    slots = pack(w, (0,)*(len(w)+1), side)
    while True:
        small = dual(slots, side)
        assert sum(map(len, small)) == 3*(m-k)
        other = dual(convert(small, side), 1-side)
        word, slack = unpack(other, 1-side)
        if not any(slack):
            return word
        # Go back along the already defined bijection at smaller minimum.
        slots = pack(match(word, 1-side), slack, side)


@lru_cache(maxsize=100000)
def skeleton(slots, side):
    assert all(s not in ZERO for s in slots)
    while True:
        out = convert(slots, side)
        reduced = tuple(s for s in out if s not in ZERO)
        if len(reduced) == len(out):
            return out
        back = iter(skeleton(reduced, 1-side))
        slots = tuple(s if s in ZERO else next(back) for s in out)


def walk(slots, side):
    fixed = (*ZERO, "*")
    core = iter(skeleton(tuple(s for s in slots if s not in fixed), side))
    return tuple(s if s in fixed else next(core) for s in slots)


# Each pair gives the outgoing color at vertex i and incoming color at i+1.
EVENT = {"*": "--", "": "rr", "ACB": "bb", "A": "r-", "C": "br", "B": "-b",
         "AC": "b-", "AB": "rb", "CB": "-r"}
SLOT = {v: k for k, v in EVENT.items()}


def forward(gaps):
    stacks = {"r": [], "b": []}
    arcs = []
    for i, s in enumerate(walk(tuple(map(encode_gap, gaps)), 0), 1):
        out, inc = EVENT[s]
        if out != "-":
            stacks[out].append(i)
        if inc != "-":
            arcs.append((stacks[inc].pop(), i+1, inc))
    assert not any(stacks.values())
    return tuple(sorted(arcs))


def inverse(n, arcs):
    events = [["-", "-"] for _ in range(n)]
    for i, j, color in arcs:
        assert 1 <= i < j <= n+1 and events[i-1][0] == events[j-2][1] == "-"
        events[i-1][0] = events[j-2][1] = color
    slots = tuple(SLOT["".join(e)] for e in events)
    return tuple(map(decode_gap, walk(slots, 1)))


def tableaux(size, word="", t=0, m=0, b=0):
    # Generate directly by the standard tableau inequalities.
    if b == size:
        yield tuple(word.split("M")[1:-1])
        return
    if t < size and not word.endswith("T"):
        yield from tableaux(size, word+"T", t+1, m, b)
    if m < t and not word.endswith("M"):
        yield from tableaux(size, word+"M", t, m+1, b)
    if b < m and not word.endswith("B"):
        yield from tableaux(size, word+"B", t, m, b+1)


def partitions(n):
    # Independent restricted-growth recursion on set partitions. Append i to
    # a block or start a singleton. Reject crossings in each color explicitly.
    def visit(i, ends, arcs):
        if i > n+1:
            yield tuple(sorted(arcs))
            return
        yield from visit(i+1, ends+[i], arcs)
        for p, j in enumerate(ends):
            for c in "rb":
                if not any(u < j < v and a == c for u, v, a in arcs):
                    yield from visit(i+1, ends[:p]+[i]+ends[p+1:], arcs+[(j, i, c)])
    yield from visit(1, [], [])


def main():
    if not __debug__:
        raise SystemExit("Run without optimization")
    for n in range(9):
        actual = set()
        hist = Counter()
        for gaps in tableaux(n+1):
            choices = [(s, "*") if s == "TB" else (s,) for s in gaps]
            for face in product(*choices):
                arcs = forward(face)
                assert inverse(n, arcs) == face and arcs not in actual
                actual.add(arcs)
                hist[face.count("*")] += 1
                if "*" in face:
                    p = face.index("*")
                    for s, color in (("TB","r"), ("BT","b")):
                        adjacent = face[:p]+(s,)+face[p+1:]
                        assert forward(adjacent) == tuple(sorted(arcs+((p+1,p+2,color),)))
        assert actual == set(partitions(n))
        print(n, len(actual), [hist[d] for d in range(n+1)], flush=True)
    print("Example", forward(("T", "*", "TBTB", "B")))


if __name__ == "__main__":
    main()
