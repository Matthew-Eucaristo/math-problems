"""Test simultaneous preservation of all requests for one chosen exclusion."""
from functools import cache
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent
possible = runpy.run_path(str(ROOT.parent / "profile-sums" / "independent.py"))["possible"]
build = runpy.run_path(str(ROOT / "words.py"))["build"]


@cache
def avoiding(n):
    if not n:
        return [()]
    words = []
    for split in range(n):
        right = n-1-split
        for a in avoiding(split):
            for b in avoiding(right):
                words.append(tuple(x+right for x in a) + (n,) + b)
    return words


def avoids132(word):
    return not any(a < c < b for a, b, c in combinations(word, 3))


def extract(word, H):
    if not word:
        return ()
    i = word.index(max(word))
    left = extract(word[:i], H)
    # Expose the whole left part including the maximum if its size bound wins.
    if (i+H)//H > sum((b+H-1)//H for b in left):
        left = (i+1,)
    return left + extract(word[i+1:], H)


def run():
    if not __debug__:
        raise SystemExit("Enable assertions")
    tested = exclusions = 0
    for n, catalan in [(4, 14), (6, 132), (8, 1430), (9, 4862), (10, 16796)]:
        ds = [j for j in range(2, n) if n % j == 0]
        words = avoiding(n)
        assert len(set(words)) == len(words) == catalan
        for word in words:
            assert avoids132(word)
            good = {j for j in ds if possible(word, j)}
            for d in ds:
                H = n//d
                sizes = extract(word, H)
                assert sum(sizes) <= n
                need = sum((b+H-1)//H for b in sizes)
                assert (need <= d) == (d in good)
                if d in good:
                    continue
                flat = build(n, sizes)
                assert avoids132(flat) and not possible(flat, d)
                assert all(possible(flat, j) for j in good)
                exclusions += 1
            tested += 1
    print(tested, "132-avoiders,", exclusions, "single exclusions preserved")


if __name__ == "__main__":
    run()
