"""An exact boundary calculation using crossings of the negative x-axis."""
from collections import Counter

MOVES = (1, 1j, -1, -1j)


def branch(z):
    # Angles in [-pi,pi), negative real axis on the lower side.
    return z.real < 0 and z.imag > 0


def jump(a, b):
    # A unit step changes the branch exactly on a negative vertical grid cut.
    if a.real == b.real < 0 and min(a.imag, b.imag) == 0:
        return int(branch(a))-int(branch(b))
    return 0


def ray_sum(a):
    return sum(jump(u, v) for u, v in zip(a, a[1:]))


def visit(p, d, turns, maximum, stats):
    n = len(p)-1
    from_start = ray_sum(p[1:])
    from_end = ray_sum([p[-1]-z for z in p[:-1]])
    assert turns == (0, 1, -2, -1)[d] + 4*(from_start + from_end)
    assert turns**2 <= 64*n
    stats[n] += 1
    if n == maximum:
        return
    for t in (-1, 0, 1):
        j = (d+t) % 4
        z = p[-1] + MOVES[j]
        if z not in p:
            visit(p+[z], j, turns+t, maximum, stats)


if __name__ == "__main__":
    counts = Counter()
    visit([0, 1], 0, 0, 11, counts)
    assert counts[11] == 120292 // 4
    print("Self-avoiding walks starting east through length 11", sum(counts.values()))
