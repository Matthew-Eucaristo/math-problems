"""Quotient test and all nonbacktracking words through ten moves."""
from itertools import product

MOVES = ((1, 0), (0, 1), (-1, 0), (0, -1))


def points(word):
    x = y = 0
    p = [(x, y)]
    for d in word:
        a, b = MOVES[d]
        x, y = x+a, y+b
        p.append((x, y))
    return p


def quotient(p):
    a, b = p[-1]
    if a == b == 0:
        return False

    def key(x, y):
        k = x // a if a else y // b
        return (x-k*a, y-k*b)

    reps = {key(*u) for u in p[:-1]}
    if len(reps) != len(p)-1:
        return False
    # Each point has its two true path neighbors. No third neighbor is allowed.
    return all(sum(key(x+dx, y+dy) in reps for dx, dy in MOVES) == 2
               for x, y in p[:-1])


def check(p):
    return all(abs(x-a)+abs(y-b) > 1 for j, (x, y) in enumerate(p)
               for a, b in p[:max(0, j-1)])


def run():
    total = 0
    for n in range(1, 11):
        good = 0
        for start in range(4):
            for turns in product((-1, 0, 1), repeat=n-1):
                word = [start]
                for t in turns:
                    word.append((word[-1]+t) % 4)
                ok = quotient(points(word))
                assert ok == check(points(word*2)), word
                good += ok
                total += 1
        assert good == 4 * [1, 3, 7, 15, 31, 69, 155, 351, 799, 1833][n-1]
    print("Nonbacktracking words tested", total)


if __name__ == "__main__":
    run()
