"""Two exact computations for the rainbow matchings of [2m]."""

from functools import lru_cache


def formula(m):
    answer = 0
    for s in range(1 << (2 * m)):
        if s.bit_count() * (s.bit_count() - 1) < 2 * m:
            continue
        c = [1] + [0] * m
        for d in range(1, 2 * m):
            w = (s & (s >> d)).bit_count()
            for j in range(min(m, d), 0, -1):
                c[j] += w * c[j - 1]
        answer += (-1) ** s.bit_count() * c[m]
    return answer


@lru_cache(None)
def match(free, used):
    if free == 0:
        return 1
    a = free & -free
    choices = free ^ a
    count = 0
    while choices:
        b = choices & -choices
        choices ^= b
        color = 1 << (b.bit_length() - a.bit_length())
        if not (color & used):
            count += match(free ^ a ^ b, used | color)
    return count


for m in range(8):
    s = formula(m)
    assert s == match((1 << (2 * m)) - 1, 0) and s % 2 == 1
    print("T(%d) = %d" % (2 * m, s))
    match.cache_clear()
