"""Check long spirals for every prefix and scan the exact shell inequality."""
from math import isqrt

DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def spiral(k):
    seen = {(0, 0)}
    x = y = turns = 0
    old = None
    for i in range(2*k):
        u, v = DIRECTIONS[i % 4]
        for _ in range(2*(1+i//2)):
            x, y = x+u, y+v
            assert (x, y) not in seen
            assert sum((x+a, y+b) in seen for a, b in DIRECTIONS) == 1
            seen.add((x, y))
            if old:
                turns += old[0]*v - old[1]*u
            old = (u, v)
            n = len(seen)-1
            assert turns**2 <= 64*n
            if n >= 4:
                assert 16*turns**2 >= n
        if i % 2:
            h = (i+1)//2
            assert turns == 2*h-1 and n == 2*h*(h+1)
    return n


def shells(n):
    r, left, num = 1, 8, 0
    for j in range(1, n+1):
        # Greedy closest points, weight 1/r each. Total is num/r.
        num += 1
        left -= 1
        assert num*num <= 16*j*r*r
        t = isqrt(j)//2
        assert num*(t+1) <= r*(4*t*(t+1)+j)
        if left == 0:
            assert num == 8*r*r
            r += 1
            left, num = 8*r, 8*r*(r-1)


if __name__ == "__main__":
    count = spiral(256)
    shells(1000000)
    print("Spiral prefixes", count, "shell bounds", 1000000)
