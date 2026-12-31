"""Exact finite checks for Q421 and Q422. No third-party packages."""
from collections import Counter
from functools import lru_cache
from math import sqrt


@lru_cache(None)
def moves(state, lazy):
    """Longest path using the literal coin rules. Indices start at zero."""
    best = 0
    for i, number in enumerate(state):
        if number >= 2:
            s = list(state)+(2*[0])
            s[i] -= 2
            s[i+1] += 1
            if i:
                s[max(i-2, 0)] += 1
            while not s[-1]:
                s.pop()
            best = max(best, 1+moves(tuple(s), lazy))
        if not lazy and i and number and state[i-1]:
            s = list(state)+[0]
            s[i] -= 1
            s[i-1] -= 1
            s[i+1] += 1
            while not s[-1]:
                s.pop()
            best = max(best, 1+moves(tuple(s), lazy))
    return best


def words(t):
    if not t:
        yield ''
        return
    for w in words(t-1):
        yield '1'+w
        if w.startswith('1'):
            yield '0'+w


def lengths(word, fib):
    base = sum(fib[i+2]-i-2 for i, bit in enumerate(word, 1) if bit == '1')
    runs = [len(x) for x in word.lstrip('0').split('0')]
    first = next((i for i, size in enumerate(runs) if size > 1), len(runs))
    return base, sum((k+int(i > first))**2//4 for i, k in enumerate(runs))


@lru_cache(None)
def generating(n, active):
    if n == 0:
        return Counter({0: 1})
    result = Counter()
    for k in range(2, n+1):
        for value, count in generating(n-k, active or k > 2).items():
            result[value+(k if active else k-1)**2//4] += count
    return result


def extremes(t, fib):
    # Exact extrema of -Lmax at fixed n would miss the change in n.
    # Represent phi^2*n - Lmax by (n, -Lmax). Compare by squaring.
    def less(a, b):
        x, y = a[0]-b[0], a[1]-b[1]
        h = 3*x+2*y
        return (h < 0 and h*h > 5*x*x) if x >= 0 else (h < 0 or h*h < 5*x*x)

    @lru_cache(None)
    def opt(pos, started, minimize):
        if pos == t+1:
            return (0, 0)
        best = None
        for k in range(2, t+2-pos):
            if pos+k == t:
                continue
            n, v = opt(pos+k, started or k > 2, minimize)
            # Sum F_i and F_{i+2} over the real ones of this block.
            n += fib[pos+k+1]-fib[pos+2]
            v -= fib[pos+k+3]-fib[pos+4]
            v += (k-1)*(2*pos+k+4)//2
            v -= (k if started else k-1)**2//4
            if best is None or less((n, v), best) == minimize:
                best = (n, v)
        return best

    for minimize in (True, False):
        a = opt(0, False, minimize)
        if t >= 2:
            b = opt(1, False, minimize)
            if less(b, a) == minimize:
                a = b
        yield (a[0], -a[1])


def main():
    fib = [0, 1, 2]
    for _ in range(170):
        fib.append(sum(fib[-2:]))
    for t in range(1, 19):
        seen = {}
        for word in words(t):
            n = sum(fib[i] for i, c in enumerate(word, 1) if c == '1')
            assert n not in seen
            base, extra = lengths(word, fib)
            seen[n] = base, extra
            if n <= 32:
                assert moves((n,), True) == base
                assert moves((n,), False) == base+extra
        assert sorted(seen) == list(range(fib[t+1]-1, fib[t+2]-1))
        dist = generating(t, False)+generating(t+1, False)
        assert Counter(x[1] for x in seen.values()) == dist
        # phi^2 = (3+sqrt(5))/2. A rational enclosure orders these small cases.
        from math import isqrt
        scale = 10**18
        approx = 3*scale+isqrt(5*scale**2)
        ordered = sorted((n*approx-2*scale*(u+e), n, u+e)
                         for n, (u, e) in seen.items())
        assert all(a[0]+a[1] < b[0] for a, b in zip(ordered, ordered[1:]))
        assert list(extremes(t, fib)) == [ordered[j][1:] for j in (0, -1)]
    rho = (sqrt(5)-1)/2
    ks = range(2, 240)
    mean_k = sum(k*rho**k for k in ks)
    mu = sum((k*k//4)*rho**k for k in ks)/mean_k
    variance = sum((k*k//4-mu*k)**2*rho**k for k in ks)/mean_k
    print('Game trees to 32, all lazy words to length 18. Rates', mu, variance)
    for t in [5, 8, 12, 16, 32, 64]:
        hist = generating(t, False)+generating(t+1, False)
        assert hist.total() == fib[t]
        print(t, 'words', hist.total(), 'mean extra', sum(a*b for a,b in hist.items())/hist.total(),
              'extremizers (n, length)', list(extremes(t, fib)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
