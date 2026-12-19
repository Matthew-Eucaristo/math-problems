from itertools import combinations


def grow(avoiders):
    for p in avoiders:
        n = len(p)
        for i in range(n, -1, -1):
            if any(a > c and b > c for a, b, c in combinations(p[i:], 3)):
                break
            yield p[:i] + (n,) + p[i:]


def centres(p):
    return [i for i in range(1, len(p)-1) if max(p[:i]) > p[i] > min(p[i+1:])]


def flip(p):
    return tuple(p.index(i) for i in range(len(p)))


def extend(p):
    return (p[0]+2, 1, 0) + tuple(v+2 for v in p[1:])


def peaks(k):
    if k == 0:
        return {(0,)}
    left = set(map(extend, peaks(k-1)))
    right = set(map(flip, left))
    if k > 1:
        assert left.isdisjoint(right)
    return left | right


if __name__ == "__main__":
    ps = [()]
    for n in range(1, 11):
        ps = list(grow(ps))
        k = (n-1)//2
        best = set()
        for p in ps:
            marks = centres(p)
            assert len(marks) <= k
            if len(marks) == k:
                if n % 2:
                    assert marks == list(range(1, n, 2))
                    assert all(p[i] == i for i in marks)
                best.add(p)
        assert best
        if n % 2:
            assert best == peaks(k)
            assert len(best) == 2**max(k-1, 0)
        print(f"n={n}: {len(ps)} avoiders, max {k}, attained by {len(best)}")
    for p in peaks(11):
        assert len(centres(p)) == 11
        assert not any(a > b > d and a > c > d for a, b, c, d in combinations(p, 4))
