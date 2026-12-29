"""Read the four certificates and check the first failure for three rows."""
from itertools import combinations
from math import comb
from pathlib import Path


def bound(b):
    q, t = divmod(b, 6)
    cost = 6*comb(q, 2)+t*q
    cap = 6*comb(b, 2)
    return cost, cap, cap//cost


def check(b, words):
    cost, cap, height = bound(b)
    assert len(words) == height
    marks = set()
    for layer in words:
        assert len(layer) == b and set(layer) == set("012345")
        same = [(i, j, layer[i]) for i, j in combinations(range(b), 2)
                if layer[i] == layer[j]]
        assert len(same) == cost
        for item in same:
            assert item not in marks
            marks.add(item)
    assert len(marks) == height*cost <= cap

    # The grid is stored by columns. Check the actual eight-corner condition.
    codes = ("0011", "1100", "0101", "1010", "1001", "0110")
    arrays = [[codes[int(a)] for a in word] for word in words]
    for first, second in combinations(arrays, 2):
        for i, j in combinations(range(4), 2):
            columns = [x[i] for x, y in zip(first, second)
                       if x[i] == x[j] == y[i] == y[j]]
            assert columns.count("0") <= 1 and columns.count("1") <= 1
    print(f"width {b}, height {height}, {len(marks)}/{cap} positions, no boxes")


def main():
    blocks = Path(__file__).with_name("words.txt").read_text().strip().split("\n\n")
    assert len(blocks) == 4
    for b, block in enumerate(blocks, 13):
        check(b, block.splitlines())
    cost, cap, height = bound(17)
    assert (cost, cap, height) == (16, 816, 51)
    assert cost*height == cap
    # Even permitting any mixture of the two possible contributions fails.
    assert comb(17, 2) not in {i + 3*(height-i) for i in range(height+1)}
    print("width 17 cannot attain 51")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
