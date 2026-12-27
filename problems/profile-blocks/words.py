"""Compare slot counts with an independent inversion-graph search."""
from itertools import combinations_with_replacement
from pathlib import Path
import runpy


def build(n, lengths):
    tail = sum(lengths)
    word = []
    top = tail
    for b in lengths:
        word.extend(range(top-b+1, top+1))
        top -= b
    word.extend(range(tail+1, n+1))
    assert sorted(word) == list(range(1, n+1))
    return tuple(word)


def partition(word, lengths, j):
    h = len(word)//j
    start = 0
    classes = []
    for b in lengths:
        for pos in range(start, start+b, h):
            classes.append(word[pos:min(pos+h, start+b)])
        start += b
    if len(classes) > j:
        return False
    classes.extend([()] * (j-len(classes)))
    for i, group in enumerate(classes):
        end = start+h-len(group)
        classes[i] += word[start:end]
        start = end
    assert start == len(word)
    assert all(len(group) == h and tuple(sorted(group)) == group for group in classes)
    assert sorted(x for group in classes for x in group) == sorted(word)
    return True


def run():
    if not __debug__:
        raise SystemExit("Enable assertions")
    other = Path(__file__).resolve().parents[1] / "profile-sums" / "independent.py"
    possible = runpy.run_path(str(other))["possible"]
    words = decisions = cells = 0
    for n in range(4, 25):
        ds = [j for j in range(2, n) if n % j == 0]
        if not ds:
            continue
        for m in (2, 3):
            for sizes in combinations_with_replacement(range(1, n), m):
                if sum(sizes) > n:
                    continue
                word = build(n, sizes)
                words += 1
                for j in ds:
                    predicted = sum((b*j+n-1)//n for b in sizes) <= j
                    assert partition(word, sizes, j) == predicted == possible(word, j)
                    decisions += 1
        for d in ds:
            H = n//d
            for t in range(d):
                sizes = (t*H+1, (d-1-t)*H+1)
                word = build(n, sizes)
                for j in ds:
                    inside = any(t*j < i*d < (t+1)*j for i in range(1, j))
                    assert partition(word, sizes, j) == inside
                    cells += 1
    print(words, "block lists,", decisions, "partition checks,", cells, "grid checks")


if __name__ == "__main__":
    run()
