"""Use degree scores from signs, then check the terminal walks separately."""
from collections import Counter
from itertools import accumulate
from pathlib import Path
from runpy import run_path

formula = run_path(str(Path(__file__).with_name("verify.py")))["formula"]


def orbit(n):
    signs = (1,)*n
    seen = {}
    while signs not in seen:
        seen[signs] = len(seen)
        total = [0, *accumulate(signs)]
        score = [s*(total[-1] - 2*total[n-1-i]) - 2*(2*i >= n-1)
                 for i, s in enumerate(signs)]
        freq = Counter(score)
        flip = [s if freq[v] > 1 else -s for v, s in zip(score, signs)]
        signs = tuple(s*flip[0] for s in flip)
    return seen[signs], len(seen)-seen[signs]


def reduced(word, protected=-1):
    """Levels below or at 'protected' cannot switch, including negative ones."""
    starts = [0, *accumulate(word[:-1])]
    freq = Counter(starts)
    return tuple(-s if h > protected and freq[h] == 1 else s
                 for s, h in zip(word, starts))


def residual(r):
    w = (-1,)*r
    steps = {}
    while w not in steps:
        steps[w] = len(steps)
        w = reduced(w)
    if r <= 3:
        assert steps[(1,)*r] == len(steps)-1
        return -1, len(steps)
    return steps[w], len(steps)-steps[w]


if __name__ == "__main__":
    orders = {2*(k*k+r) + odd for odd in (0, 1) for k in (7, 10, 16, 27, 41)
              for r in (*range(10), k, 2*k-2, 2*k-1, 2*k)}
    for n in sorted(orders):
        assert orbit(n) == formula(n), n
    print(len(orders), "sign computations up to", max(orders))
    for r in range(1, 301):
        k = (r+1)//2
        n = 2*(k*k+r)
        pre, period = residual(r)
        assert formula(n) == (k + pre, period), r
    print("300 reduced walks agree")
    for u in range(2, 4):
        for d in range(1, 3):
            s = (1,)*u + (-1,)*(u-1)
            seen = []
            while s not in seen:
                assert d in [0, *accumulate(s[:-1])]
                seen.append(s)
                s = reduced(s, d)
            assert s == seen[0]
            print(u, d, ["".join("+" if b==1 else "-" for b in w) for w in seen])
