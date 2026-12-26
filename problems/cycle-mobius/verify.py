"""Three calculations of interval values. No external packages."""
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations
from math import prod


def cycle(*labels):
    s = list(range(len(labels)))
    for a, b in zip(labels, labels[1:]+labels[:1]):
        s[a-1] = b-1
    return tuple(s)


def orbit_words(t):
    seen = set()
    for i in range(len(t)):
        if i in seen:
            continue
        w = []
        while i not in seen:
            w.append(i)
            seen.add(i)
            i = t[i]
        yield tuple(w)


def subsets(t):
    words = list(orbit_words(t))
    for mask in range(1 << len(t)):
        label = {a: i for i, a in enumerate(j for j in range(len(t)) if mask >> j & 1)}
        s = [None]*len(label)
        for w in words:
            u = [label[a] for a in w if a in label]
            for x, y in zip(u, u[1:]+u[:1]):
                s[x] = y
        yield tuple(s), mask


def signed_cover(masks, full):
    # Coefficients of the product of (1-X^mask), multiplying by set union.
    d = Counter({0: 1})
    for mask in masks:
        for key, value in list(d.items()):
            d[mask | key] -= value
    return int(full == 0)-d[full]


@cache
def formula(t):
    occurs = defaultdict(list)
    for p, mask in subsets(t):
        occurs[p].append(mask)
    answer = Counter({p: (-1)**(len(t)-len(p))*len(m) for p, m in occurs.items()})
    for q, m in occurs.items():
        if q == t:
            continue
        c = signed_cover(m, (1 << len(t))-1)
        if c:
            for p, v in formula(q).items():
                answer[p] -= c*v
    return dict(answer)


# Independent definition by single-letter deletion on successor arrays.
def delete(t, i):
    result = []
    for a, b in enumerate(t):
        if i == a:
            continue
        y = t[b] if b == i else b
        result.append(y-(y > i))
    return tuple(result)


@cache
def down(t):
    return frozenset({t}.union(*(down(delete(t, i)) for i in range(len(t)))))


@cache
def direct(t):
    values = {t: 1}
    for q in down(t)-{t}:
        for p, v in direct(q).items():
            values[p] = values.get(p, 0)-v
    return values


def blocks(t):
    parts = []
    for w in orbit_words(t):
        if max(w)-min(w)+1 != len(w):
            return None
        parts.append(tuple(t[i]-min(w) for i in sorted(w)))
    return parts


def subword(p, t):
    # Accumulate products of letter weights, with j lower letters used.
    row = [1]+[0]*len(p)
    for i, v in enumerate(t):
        local = direct(v)
        skip = local[()] + int(i > 0 and t[i-1] == v)
        row = [x*skip+(row[j-1]*local.get(p[j-1], 0) if j else 0)
               for j, x in enumerate(row)]
    return row[-1]


def alt(n):
    return cycle(*range(1, n+1, 2), *range(2, n+1, 2))


def plus(*words):
    out = []
    for w in words:
        out += [len(out)+i for i in w]
    return tuple(out)


def two_levels(p, t):
    lower = set()
    upper = set()
    edges = set()
    for i in range(len(t)):
        w = delete(t, i)
        for j in range(len(w)):
            x = delete(w, j)
            if any(delete(x, k) == p for k in range(len(x))):
                lower.add(x)
                upper.add(w)
                edges.add((x, w))
    seen = {next(iter(lower))}
    while True:
        grown = seen | {a for a, b in edges if b in seen} | {b for a, b in edges if a in seen}
        if grown == seen:
            break
        seen = grown
    assert seen == lower | upper
    return len(lower), len(upper), len(edges)


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    total = sw = 0
    for n in range(7):
        for t in permutations(range(n)):
            d = direct(t)
            assert formula(t) == d
            total += len(d)
            word = blocks(t)
            if word is not None:
                for p in d:
                    assert subword(blocks(p), word) == d[p]
                    sw += 1
    print('All intervals through order six including the empty object:', total)
    print('Of these, subword checks:', sw)
    assert direct(plus((1, 0), (1, 0)))[(0, 1)] == 1
    for m in range(4, 33):
        a = alt(m+2)
        mid = {delete(a, i) for i in range(m+2)}
        assert len(mid) == m+1
        assert all(alt(m) in {delete(x, j) for j in range(m+1)} for x in mid)
        assert two_levels(alt(m), alt(m+3)) == (m+1, m+2, 4*m+2)
    print('Alternating rank-two and rank-three intervals checked for 4 <= m <= 32.')
    for n in range(2, 6):
        for perm in permutations(range(2, n+1)):
            c = cycle(1, *perm)
            t = plus(c, c)
            between = {q for q in down(t)-{t, c} if c in down(q)}
            left = {plus(c, q) for q in down(c)-{(), c}}
            right = {plus(q, c) for q in down(c)-{(), c}}
            assert between == left | right and not (left & right)
            assert all(not (down(q) & right) for q in left)
            assert all(not (down(q) & left) for q in right)
            assert direct(t)[c] == 1
    print('Doubled-cycle components checked on all 33 cycles of sizes 2 through 5.')
    low = cycle(1, 2, 4, 3)
    high = cycle(1, 4, 2, 6, 3, 5)
    assert direct(high)[low] == 5
    for r in range(1, 9):
        assert subword([low]*r, [high]*r) == prod([5]*r)
    print('Product family checked through eight blocks.')


if __name__ == '__main__':
    main()
