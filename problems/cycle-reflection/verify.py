"""Direct cycle tests plus two exact finite enumerations. Use Python 3.10+ and g++."""
from collections import defaultdict
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def cycles(p):
    left = set(range(len(p)))
    while left:
        i = min(left)
        word = []
        while i in left:
            word.append(i)
            left.remove(i)
            i = p[i]
        assert i == word[0]
        yield tuple(word)


def successor(words):
    s = [None]*sum(map(len, words))
    for w in words:
        for a, b in zip(w, w[1:]+w[:1]):
            assert s[a] is None
            s[a] = b
    assert None not in s
    return tuple(s)


def restrict(words, chosen):
    rank = {v: i for i, v in enumerate(sorted(chosen))}
    return successor([tuple(rank[x] for x in w if x in rank) for w in words])


def patterns(words, k):
    return {restrict(words, s) for s in combinations(range(sum(map(len, words))), k)}


def flip(words, head):
    n = sum(map(len, words))
    result = []
    for i, w in enumerate(words):
        others = words[:i]+words[i+1:]
        free = sorted(set(range(n))-set(w))
        threshold = min((max(s, default=-1) for s in combinations(free, len(head))
                         if restrict(others, s) == head), default=n)
        high = sorted(x for x in w if x > threshold)
        replace = dict(zip(high, reversed(high)))
        result.append(tuple(replace.get(x, x) for x in w))
    return tuple(result)


def mirror(p):
    return tuple(len(p)-1-x for x in reversed(p))


def orbit(p):
    inv = tuple(map(p.index, range(len(p))))
    return min(p, inv, mirror(p), mirror(inv))


def joined(head, tail):
    return head+tuple(len(head)+v for v in tail)


def direct(words, head):
    # Check all possible five-cycle tails at once, using the definition.
    after = flip(words, head)
    assert flip(after, head) == words
    assert list(map(set, after)) == list(map(set, words))
    def tails(ws):
        found = set()
        r = len(head)
        for p in patterns(ws, r+5):
            if p[:r] == head:
                q = tuple(v-r for v in p[r:])
                if len(list(cycles(q))) == 1:
                    found.add(q)
        return found
    assert {mirror(p) for p in tails(words)} == tails(after)


def compile_run(folder, name, data='', options=()):
    exe = Path(folder)/name
    subprocess.run(['g++', '-std=c++20', '-O3', '-Wall', '-Wextra',
                    str(HERE/(name+'.cpp')), '-o', str(exe)], check=True)
    return subprocess.check_output([str(exe), *options], text=True, input=data)


def classification(folder):
    stream = iter(map(int, compile_run(folder, 'delete').split()))
    for k in range(1, 7):
        pats = list(permutations(range(k)))
        sizes = list(range(k+1, 11 if k == 6 else 9))
        profiles = {p: () for p in pats}
        for n in sizes:
            for p in pats:
                profiles[p] += next(stream),
            assert all(profiles[p] == profiles[orbit(p)] for p in pats)
            if k == 6:
                assert len(set(profiles.values())) == [8, 79, 221, 226][n-7]
        groups = defaultdict(list)
        for p in pats:
            if p == orbit(p):
                groups[profiles[p]].append(p)
        print('k, symmetry orbits, distinct profiles:', k, sum(map(len, groups.values())), len(groups))
        if k < 6:
            assert all(len(g) == 1 for g in groups.values())
    assert next(stream, None) is None
    assert len(groups) == 226 and sum(map(len, groups.values())) == 230
    for p in pats:
        assert profiles[p][0] >= 0 and profiles[p][-1] <= factorial(10)
    for v, g in groups.items():
        if len(g) == 1:
            continue
        a, b = g
        assert a[0] == 0 and len(list(cycles(a))) == 2
        tail = tuple(x-1 for x in a[1:])
        assert b == orbit(joined((0,), mirror(tail)))
        def show(p):
            return ''.join('(' + ''.join(str(x+1) for x in w) + ')' for w in cycles(p))
        print(show(a), show(b), v)

    # Reverse the search direction for every orbit still tied after order nine.
    tied = [p for p in pats if p == orbit(p) and any(
        p != q and q == orbit(q) and profiles[p][:3] == profiles[q][:3] for q in pats)]
    assert len(tied) == 18
    data = ''.join(''.join(str(v+1) for v in p)+'\n' for p in tied)
    up = compile_run(folder, 'insert', data).splitlines()
    assert len(up) == len(tied)
    for p, row in zip(tied, up):
        assert tuple(factorial(n)-int(t) for n, t in zip(sizes, row.split(), strict=True)) == profiles[p]
    print('All 18 tied representatives checked by upward insertion.')


def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    with tempfile.TemporaryDirectory() as tmp:
        classification(tmp)
    # All hosts large enough to contain the first witness, through size eight.
    for n in range(6, 9):
        for p in permutations(range(n)):
            direct(tuple(cycles(p)), (0,))
    # Nontrivial disjoint and crossing pair prefixes, with interlaced unused labels.
    for head in [(1, 0), (0, 2, 1), (2, 3, 0, 1), (3, 2, 1, 0)]:
        r = len(head)
        for w in permutations(range(r+1, r+6)):
            base = list(cycles(head))
            base[0] += (r+6,)
            words = tuple(base)+((r,)+w,)
            direct(words, head)
    print('Reflections checked on 46,080 hosts and 480 extra involution-prefix tests.')


if __name__ == '__main__':
    main()
