"""Reproduce the 50-target field notes with Python 3.11+, standard library only.

python3 -IB check.py
python3 -IB check.py --full
python3 -IB check.py --oeis /path/to/oeisdata/seq   # optional prefix comparison
Run with --write only to regenerate results.json after reviewing new checks.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, count
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
import json
import hashlib

HERE = Path(__file__).resolve().parent
results = {}
prefixes = {}
OEIS = "68e507827919acaee9083f6f70bef6baa912ae51"


def report(i, msg):
    assert i not in results
    results[i] = msg


def prefix(seq, data):
    assert seq not in prefixes and len(data) >= 3
    prefixes[seq] = list(data[:60])


def missing(seen, base=1):
    return next(i for i in count(base) if i not in seen)


def card(v, depth=None):
    # Before swap k, a high card is at position 3k-d = 2k+g.
    assert v >= 5
    k = (v + 2) // 3
    d = 3*k - v
    for j in count(1):
        assert 1 <= k-d <= k
        t, r0 = divmod(k-d-1, 3)
        k += 2*t
        if r0 == 0:
            return j, k+1
        if j == depth:
            return None
        k, d = k+3, 5-r0


def shuffle():
    N = 4096
    a = list(range(3*N+1))
    for k in range(1, N+1):
        i = k+1
        a[i:i+2*k] = a[i+k:i+2*k] + a[i:i+k]
    prefix("064537", a[1:])
    assert (a[1], a[11], a[5]) == (1, 2, 4)
    assert a[2] == 3
    for n, v in enumerate(a[1:N+1], 1):
        if v >= 5:
            assert card(v, 100)[1] == n
    for j in range(1, 11):
        step = 3**(j+1)
        starts = [v for v in range(5, 5+step) if (z := card(v, j)) and z[0] == j]
        assert len(starts) == 3*2**(j-1)
        stops = [card(v, j)[1] for v in starts]
        assert len({n % 5**j for n in stops}) == len(stops)
        for v, n in zip(starts, stops):
            assert card(v+step, j) == (j, n+5**j)
    mean = sum(a[i]/i for i in range(1, N+1))/N
    report(29, f"All {N:,} positions match literal swaps. Classes tested through round 10. Sample mean of a(n)/n is {mean:.6f}.")


def grids():
    # An equal pair blocks the full line. Use a primitive normal vector.
    lines, points, flat = defaultdict(set), defaultdict(list), []
    def line(x, y, u, v):
        a, b = v-y, x-u
        h = gcd(a, b) * (1 if (a, b) > (0, 0) else -1)
        return a//h, b//h, (a*x+b*y)//h
    for s in range(2, 52):
        for x in range(s-1, 0, -1):
            y = s-x
            for m in count(1):
                keys = [line(x, y, u, v) for u, v in points[m]]
                if len(set(keys)) != len(keys):
                    continue
                assert lines[m].isdisjoint(keys)
                points[m].append((x, y))
                lines[m].update(keys)
                flat.append(m)
                break
    prefix("284486", flat)
    for group in points.values():
        for (x, y), (u, v), (i, j) in combinations(group, 3):
            assert (x-u)*(y-j) != (y-v)*(x-i)
    report(1, f"{len(flat):,} cells, {max(flat)} colours. Every same-colour triple passed the determinant test.")

    board, values, used = {}, [], {1}
    for t in range(3000):
        k = isqrt(t//4)
        o = t//4 - k*k
        x, y = ((o-k, k), (k, k-1-o), (k-1-o, -k-1), (-k-1, o-k))[(t+3+k) % 4]
        assert (x, y) not in board
        neighbors = prod(board.get((x+i, y+j), 1) for i in (-1, 0, 1) for j in (-1, 0, 1))
        m = next(m for m in count(2) if m not in used and gcd(m, neighbors) == 1)
        values.append(m)
        used.add(m)
        board[x, y] = m
    prefix("257347", [1]+values)
    report(3, f"After 3,000 placements beyond 1, first missing label {missing(used)}. Largest placed {max(used):,}.")

    for centered in (False, True):
        masks, data, diag = defaultdict(int), [], []
        for r in range(601):
            cols = range(-r, r+1) if centered else range(r, -1, -1)
            for c in cols:
                x, y = (r, c) if centered else (c, r-c)
                keys = list(enumerate((x, y, x+y, x-y)))
                mask = 0
                for key in keys:
                    mask |= masks[key]
                bit = (mask+1) & ~mask
                m = bit.bit_length()-int(centered)
                for key in keys:
                    assert not (masks[key] & bit)
                    masks[key] |= bit
                if len(data) < 100:
                    data.append(m)
                if (y == 0 if centered else x == y):
                    diag.append(m)
        assert len(set(diag)) == len(diag)
        if centered:
            prefix("286297", data)
            report(41, f"601 rows. First missing value in the centre column {missing(set(diag), 0)}.")
        else:
            prefix("269526", data)
            prefix("274318", diag)
            report(28, f"301 diagonal cells, all distinct. First missing positive value {missing(set(diag))}.")


def reversals():
    N = 40000
    for i, seq in [(5, '271861'), (23, '271865'), (35, '271863')]:
        a = list(range(N+2001))
        for n in range(1, N):
            r = (isqrt(8*n-7)+1)//2
            j = n - r*(r-1)//2
            p = (isqrt(4*n)+1)//2
            addr = {5:j, 23:p+1-abs(n-1-p*p), 35:r+1-j}[i]
            assert 1 <= addr <= n
            lo, hi = n+1, n+1+a[addr]
            assert hi <= len(a)
            a[lo:hi] = a[lo:hi][::-1]
        prefix(seq, a[1:])
        seen = set(a[1:N+1])
        assert len(seen) == N
        report(i, f"{sum(v>N for v in seen)} of the first {N:,} labels still missing after {N:,} outputs. First gap {missing(seen):,}.")


def words():
    w = [1, 2, 2]
    for i in range(2, 200000):
        w.extend([1+i%2]*w[i])
    signed, hits = [], []
    for j in range(1, 50000):
        d = r = 0
        while w[j+d] == w[d]:
            d += 1
        while r <= j and w[j-r] == w[r]:
            r += 1
        signed.append((d+r-min(1, d))*((d > r)-(d < r)))
        if w[j-1:j+2] == [2, 1, 2]:
            hits.append((d+r-1, j+1))
    prefix("249507", signed)
    length, pos = max(hits)
    report(2, f"Through n = 50,000 the largest isolated-one match has length {length:,} at n = {pos:,}. Signed sum {sum(signed):,}.")

    w, small = b'1', []
    for n in range(1, 33):
        if n <= 9:
            small.append(int(w))
        if n < 32:
            first = 99-w[0]
            w = b''.join(bytes([first if i%2 == 0 else 99-first])*(x-48) for i, x in enumerate(w))
    prefix("111090", small)
    report(13, f"Generation 32 has length {len(w):,}. Length divided by (3/2)³² is {len(w)*2**32/3**32:.6f}.")

    A = [1, 42, 39, 42, 39, 42, 28]
    B = [42, 39, 42, 39, 35, 7, 32, 7, 35, 7, 32, 7, 35, 7, 32, 4]
    C = A+A+[1]+B+[39]+B+[39]+B
    sizes = [1, 3, 2, 7, 15, 13]
    for j in range(1, 37):
        e = 0
        while j % 3 == 0:
            j //= 3
            e += 1
        sizes.extend(C[:len(C)-2*e]+[28])
    prefix("286940", [1, 1]+sizes)
    w = '00'
    for size in sizes:
        assert len(w) >= size-1
        w += w[:size-1]+'1'
    # Recheck the witness from the public A007949 work notes.
    b, d = 47433, 5301
    assert b+3*d <= len(w) and w[b:b+3*d] == w[b:b+d]*3
    report(44, f"Replayed the published cube at offset {b:,} with period {d:,}, using only 36 groups.")


def sieve(n):
    flags = bytearray(b'\1')*(n+1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return flags


def bitset(items):
    ans = 0
    for m in items:
        ans |= 1 << m
    return ans


def sums(a, b):
    mask, ans = bitset(b), 0
    for x in a:
        ans |= mask << x
    return ans


def lucky(first, cap):
    pool = list(range(first, cap+1, 2))
    j = 1
    while j < len(pool) and pool[j] <= len(pool):
        k = pool[j]
        del pool[k-1::k]
        j += 1
    pool = set(pool)
    return {x for x in pool if x-2 in pool or x+2 in pool}


def additive():
    N = 500000
    prime = sieve(2*N+30)
    primes = [i for i in range(2, N+1) if prime[i]]
    smooth = sorted({(2**i)*(3**j) for i in range(20) for j in range(13)
                     if (2**i)*(3**j) <= N})
    grimm = [2]
    while True:
        p = grimm[-1]
        q = next((p+d for d in smooth if p+d <= N and prime[p+d]), None)
        if q is None:
            break
        grimm.append(q)
    prefix("393798", grimm)
    def neighbors(steps):
        return [p for p in primes if any(prime[p+d] or (p>d and prime[p-d]) for d in steps)]
    for i, seq, src, group, start in [
        (6, "394657", None, grimm, 3), (15, "240712", "240710", neighbors((6, 12)), 5),
        (21, "240708", "240699", neighbors((2, 4, 6)), 3)]:
        if src:
            prefix(src, group)
        members = set(group)
        prefix(seq, [sum(p in members and 2*n-p in members for p in range(2, n+1)) for n in range(1, 61)])
        # A few small summands suffice if every desired bit is covered.
        target = ((1 << (N+2))-1)//3 ^ ((1 << (2*start))-1)//3
        mask = bitset(group)
        todo = target
        for j, x in enumerate(group, 1):
            todo &= ~(mask << x)
            if not todo:
                break
        assert not todo
        report(i, f"All even totals {2*start}–{N:,} covered. The smaller summand can be taken at most {x:,}.")

    parts = defaultdict(list)
    power, t = 1, 0
    for p in primes:
        while power*3 <= 2*p-1:
            power *= 3
            t += 1
        if prime[2*power-p]:
            parts[t].append(p)
    src = {p:t for t in parts for p in parts[t]}
    prefix("274987", list(src))
    counts = []
    for n in range(1, 61):
        counts.append(sum(q in src and (p := n-(1+n%2)*q) in src and abs(src[p]-src[q]) <= 1
                          for q in range(1, n//2+1)))
    prefix("278341", counts)
    even = odd = 0
    for t in list(parts):
        near = parts[t-1]+parts[t]+parts[t+1]
        even |= sums(parts[t], near)
        odd |= sums([2*q for q in parts[t]], near)
    m = ((1 << (N+2))-1)//3
    holes = ((~even & m) | (~odd & (m << 1))) & ((1 << (N+1))-2)
    zeros = []
    while holes:
        zeros.append((holes & -holes).bit_length()-1)
        holes &= holes-1
    prefix("278342", zeros)
    # Independent trial division and direct enumeration of both ordered
    # summands for the range containing all the exceptions found here.
    def is_prime(z):
        return z > 1 and all(z%d for d in range(2, isqrt(z)+1))

    def trits(z):
        j = 0
        while z >= 3:
            j += 1
            z //= 3
        return j

    direct = {}
    for p in range(2, 27965):
        t = trits(2*p-1)
        if is_prime(p) and is_prime(2*3**t-p):
            direct[p] = t
    covered_direct = {p + c*q for p in direct for q in direct for c in (1, 2)
                      if abs(direct[p]-direct[q]) <= 1}
    assert zeros == sorted(set(range(1, 27965))-covered_direct)
    # SHA-256 of comma-separated decimal integers (no spaces or newline)
    # in the pinned upstream A278341.R1.H1 file, private def holes.
    digest = hashlib.sha256(','.join(map(str, zeros)).encode()).hexdigest()
    assert digest == 'cd39da75200a8c5c3f4bc4ab978a4161d8dc2ed3e9a5f7748a4ffeb721beef23'
    assert len(zeros) == 208 and all((i in zeros) == (c == 0) for i, c in enumerate(counts, 1))
    report(18, f"Exactly 208 exceptions through {N:,}. Last one {zeros[-1]:,}. The list agrees with the 208 entries in the prior Lean proof.")

    odds, evens = lucky(1, N+2), lucky(2, N+2)
    prefix("057748", [sum(p in odds and 2*n-1-p in evens for p in range(1, 2*n)) for n in range(1, 61)])
    mask = (((1 << N)-1)//3 << 1)-2
    other = bitset(evens)
    for p in sorted(odds):
        mask &= ~(other << p)
        if not mask:
            break
    assert not mask
    report(34, f"Every odd total from 3 through {N-1:,} represented. The odd summand need never exceed {p:,} in this test.")

    ex = []
    first = []
    for n in range(N):
        m = 2*n+1
        if n < 60:
            first.append(sum(not prime[m-(1<<j)] and m-(1<<j)>1 for j in range(1, m.bit_length())))
        if not any(not prime[m-(1<<j)] and m-(1<<j)>1 for j in range(1, m.bit_length())):
            ex.append(m)
    prefix("282459", first)
    assert ex[-1] == 105
    report(36, f"All odd inputs 107–{2*N-1:,} have a composite difference. The last exception is {ex[-1]}.")

    gaps = Counter()
    prev = 0
    for p in primes:
        gaps[p-prev] += 1
        prev = p
    assert gaps[1] == 1
    report(17, f"Primes through {N:,} give {gaps[2]:,} occurrences of gap 2 (including 0 → 2) and {len(gaps)-1} distinct even gaps.")

    N = 100000
    dp = [1]
    while dp[-1] <= N:
        # Extend the distinct-part generating product and recompute to a longer cutoff.
        L = 2*len(dp)
        dp = [1]+[0]*L
        for k in range(1, L+1):
            for x in range(L, k-1, -1):
                dp[x] += dp[x-k]
    vals = set(x for x in dp if x <= N)
    xs = [x*(3*x-2) for x in range(1+isqrt(N))]
    ys = [y*(3*y+2) for y in range(1+isqrt(N))]
    prefix("280472", [sum(n-x-y in vals for x in xs if x<n for y in ys if y<n) for n in range(1, 61)])
    covered = sums([x for x in xs if x<=N], [y for y in ys if y<=N])
    target = (1 << (N+1))-2
    for v in sorted(vals):
        target &= ~(covered << v)
        if not target:
            break
    assert not target
    report(12, f"Positive totals through {N:,} covered with {len(vals)} available distinct-part partition counts.")


def norms():
    N = 4000
    prime = sieve(N*N)
    best = []
    for n in range(1, N+1):
        for x in range(n//2, -1, -1):
            s = x*x+(n-x)**2
            if gcd(x, n) == 1 and (s in (1, 2) or prime[s] or (s%2 == 0 and prime[s//2])):
                best.append(s)
                break
        else:
            raise AssertionError(n)
    prefix("281229", best)
    counts = Counter(x*x+y*y for y in range(151) for x in range(y+1))
    for n in range(1, 151):
        assert best[n-1] == min(s for x in range(n//2+1) if gcd(x, n) == 1
                                if counts[s := x*x+(n-x)**2] == 1)
    report(24, f"Found a primitive unique norm for each sum through {N:,}. Direct enumeration agrees on all minima through 150.")


def greedy():
    def fd(m):
        nonzero = set()
        for base in count(2):
            if m == 0:
                return True
            m, d = divmod(m, base)
            if d and d in nonzero:
                return False
            nonzero.add(d)

    def fib(m):
        return not (m & (m >> 1))

    def triple(x, y, z):
        return (x+y)%z == 0 or (x+z)%y == 0 or (y+z)%x == 0

    def path(a, N, ok):
        used = set(a)
        start = 1
        while len(a) < N:
            while start in used:
                start += 1
            for v in range(start, 100000000):
                if v not in used and ok(a, v):
                    used.add(v)
                    a.append(v)
                    break
            else:
                raise AssertionError(a[-4:])
        assert len(used) == N
        return a

    for i, seq, seed, N, rule in [
            (8, "337136", [1, 2], 5000, lambda a, v: gcd(a[-1]+a[-2], v)>1),
            (16, "266117", [1], 2000, lambda a, v: fd(a[-1]*v)),
            (31, "266121", [1], 2000, lambda a, v: fib(a[-1]*v+1)),
            (38, "269361", [1], 2000, lambda a, v: fib(a[-1]*v)),
            (39, "269363", [3], 2000, lambda a, v: fib(a[-1]*v)),
            (43, "266191", [1, 2, 3], 1000, lambda a, v: fib(a[-2]*a[-1]*v))]:
        a = path(seed, N, rule)
        prefix(seq, a)
        if i == 16:
            prefix("266118", [a.index(x)+1 for x in range(1, 61)])
        def eligible(v):
            return i not in (38, 39) or v//(v & -v)%4 == (1 if i==38 else 3)
        assert all(eligible(x) for x in a)
        seen = set(a)
        gap = next(x for x in count(1) if eligible(x) and x not in seen)
        report(i, f"{N:,} distinct terms. Least eligible label absent from this prefix {gap:,}. Largest used {max(a):,}.")

    # Search for a necessary finite signature of an affine tail. A non-hit
    # excludes only the proposed start, period and seed within these bounds.
    checked = 0
    for seed in range(5, 81):
        if seed in (6, 9):
            continue
        a = path([seed], 300, lambda b, v: len(b)<2 or triple(b[-2], b[-1], v))
        if seed == 5:
            prefix('281409', a)
        assert not any(len({a[j+p]-a[j] for j in range(199, 300-p)}) == 1 for p in range(1, 31))
        checked += 1
    report(19, f"{checked} non-exceptional seeds up to 80. Through term 300, no constant lag difference with lag 1–30 starting by term 200.")

    a = path([1, 2, 4], 3000, lambda b, v: (b[-1]**2-1)%v == 0)
    prefix("166133", a)
    prefix("255833", [a.index(x)+1 for x in range(1, 61)])
    prefix("256557", [x*x-1 for x in a])
    report(22, f"First gap in 3,000 greedy divisor terms is {missing(set(a)):,}.")
    report(27, f"Same 3,000 terms. The transformed list starts at 0 and reaches {max(a)**2-1:,}.")

    for i, seq, seed in [(32, "252984", 4), (33, "127644", 3)]:
        a = [seed]
        S = P = seed
        used = {seed}
        while len(a) < 1000:
            v = next(x for x in count(1) if x not in used and P%((S+x)//gcd(x, S)) == 0)
            P *= v
            S += v
            assert P%S == 0
            a.append(v)
            used.add(v)
        prefix(seq, a)
        report(i, f"Seed {seed}, 1,000 steps including the seed. First missing value {missing(used)}.")

    a = [0]
    used = set()
    for n in range(1, 4097):
        forbidden = {2*a[n-i]-a[n-2*i] for i in range(1, (n+1)//2)}
        val = next(v for v in count(1) if v not in used and v not in forbidden)
        assert 2*val < 3*n
        used.add(val)
        a.append(val)
    prefix('094870', a[1:])
    prefix('095689', [a.index(x) for x in range(1, 61)])
    report(37, f"First 4,096 forward terms contain 1 through {missing(used)-1:,}. There are {sum(x>4096 for x in a)} values above 4,096.")


def graphs():
    def neighbors(x):
        # x a leg: factor x² = (z-y)(z+y). For x the hypotenuse scan y.
        for d in range(1, x):
            e, r = divmod(x*x, d)
            if r == 0 and (d+e)%2 == 0:
                yield (e-d)//2
                yield (e+d)//2
            v = x*x-d*d
            if isqrt(v)**2 == v:
                yield d
    a = [3]
    seen = {3}
    for _ in range(799):
        y = min(set(neighbors(a[-1]))-seen)
        seen.add(y)
        a.append(y)
    prefix('235598', a)
    report(30, f"800 verified choices. First gap starting at 3 is {missing(seen, 3):,}.")

    N = 100000
    # For sorted divisors, covered sums stay an interval until the first gap.
    reach = [0]*(N+1)
    for d in range(1, N+1):
        for n in range(d, N+1, d):
            if d <= reach[n]+1:
                reach[n] += d
    good = {n for n in range(1, N+1) if reach[n] >= n}
    top, orbit, last = 1, [1], 1
    for p in sorted(good):
        if p >= N//2:
            break
        if p == top:
            last = p
        q = next(q for q in range(p+1, 2*p+2) if q in good and 2*p+2-q in good)
        top = max(top, q)
        if p == orbit[-1]:
            orbit.append(q)
    prefix("222603", orbit)
    assert last > 1
    report(26, f"All practical vertices up to {last:,} have a path to {last:,} inside that cutoff.")

    def step(x):
        return 3*x+1 if x%2 else x//2
    P = {1:1}
    values = []
    for x in range(1, 50001):
        y, chain = x, []
        while y not in P:
            assert len(chain) < 10000
            chain.append(y)
            y = step(y)
        for y in reversed(chain):
            P[y] = y*P[step(y)]
        values.append(P[x])
    assert len(set(values)) == len(values)
    prefix('178168', values)
    report(10, "50,000 starting values reach 1 with pairwise distinct exact trajectory products.")

    N = 50000
    parent = list(range(N+1))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    components = 0
    for n in range(1, N+1):
        components += 1
        # Introduce the direct edge down, and any older odd predecessor.
        for m in [n//2 if n%2 == 0 else 0, (n-1)//3 if n%6 == 4 else 0]:
            if m and root(n) != root(m):
                parent[root(n)] = root(m)
                components -= 1
        if n >= 4:
            assert components == (n+1)//2 + 1 - (n+2)//6
    report(20, f"Induced component counts agree for every cutoff from 4 to {N:,}.")

    bound = 10**100
    stack = [(1, 2, 5)]
    seen = {1, 2}
    while stack:
        x, y, m = stack.pop()
        if m > bound:
            continue
        assert x < y < m and m not in seen and x*x+y*y+m*m == 3*x*y*m
        seen.add(m)
        stack.extend([(y, m, 3*y*m-x), (x, m, 3*x*m-y)])
    report(4, f"All {len(seen):,} displayed maxima at most 10¹⁰⁰ are distinct, including the two initial entries.")


def arithmetic():
    N = 100
    counts = [0]*(N+1)
    def visit(total, lo, mask):
        counts[total] += 1
        for k in range(lo, N-total+1):
            shifted = mask << k
            if not mask & shifted:
                visit(total+k, k+1, mask | shifted)
    visit(0, 1, 1)
    prefix('275972', counts)
    assert all((counts[n]<counts[n+1]) == (n>0 and n%2 == 0) for n in range(N))
    report(7, f"All 100 comparisons from n = 0 to 99 agree. Count at 100 is {counts[100]:,}.")

    c, weights = 1, [1]
    for n in range(1, 25001):
        c, r = divmod(c*2*(2*n-1), n+1)
        assert not r
        weights.append(c.bit_count())
    prefix('379151', weights)
    s = sum(weights[1:])
    report(9, f"At n = 25,000 the weight sum is {s:,}. Ratio to n²/2 is {2*s/25000**2:.6f}.")

    limit = 10**30
    x, survivors = 0, []
    while x < limit:
        jump = x
        for prime in (3, 5, 7, 11):
            t, place = x, 1
            while t:
                t, digit = divmod(t, prime)
                place *= prime
                if 2*digit >= prime:
                    jump = max(jump, (t+1)*place)
        if jump == x:
            survivors.append(x)
            x += 1
        else:
            x = jump
    assert survivors == [n for n in range(3200) if gcd(comb(2*n, n), 1155)==1] == [0, 1, 3160]
    report(14, "Only 0, 1 and 3160 below 10³⁰. OEIS reports the much larger cutoff 10¹⁰⁰⁰⁰.")

    # If D is a perfect power then every nonzero prime valuation has
    # a common prime divisor. Check the remaining exponents exactly.
    flags = sieve(5000)
    primes = [p for p in range(len(flags)) if flags[p]]
    def power(x, p):
        if p == 2:
            return isqrt(x)**2 == x
        lo, hi = 1, 1 << ((x.bit_length()+p-1)//p)
        while lo+1 < hi:
            m = (lo+hi)//2
            if m**p <= x:
                lo = m
            else:
                hi = m
        return lo**p == x
    D, seq, hits = 1, [1], []
    for n in range(1, 251):
        D = n*D+(-1)**n
        seq.append(D)
        if n < 3:
            continue
        assert D.bit_length() < len(flags)
        h = 0
        for p in primes:
            if D%p == 0:
                t, j = D, 0
                while not t%p:
                    j += 1
                    t //= p
                h = gcd(h, j)
                if h == 1:
                    break
        if h != 1 and any(power(D, p) for p in primes if p < D.bit_length() and h%p == 0):
            hits.append(n)
    assert hits == [4] and seq[4] == 9
    prefix('000166', seq)
    report(40, "Only D₄ = 9 is a perfect power for 3 ≤ n ≤ 250. A reproduction below existing bounds.")

    trees = 3*len(list(combinations([(0, 1), (1, 2), (0, 2)], 2)))
    assert trees == 9 and factorial(3)*2 == 12
    report(45, "Mismatch at n = 3. Three labelled two-edge trees and three roots give 9, while the formula and data give 12.")


def factor_degrees(coeff, p):
    """Possible proper factor degrees at a square-free good prime."""
    def trim(a):
        while a and not a[-1]:
            a.pop()
        return a

    def rem(a, b):
        a = a.copy()
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b):
            c = a[-1]*inv % p
            offset = len(a)-len(b)
            for j, y in enumerate(b):
                a[offset+j] = (a[offset+j]-c*y)%p
            trim(a)
        return a

    def degree_gcd(a, b):
        while b:
            a, b = b, rem(a, b)
        return len(a)-1

    f = [a % p for a in coeff]
    n = len(f)-1
    if not f[-1] or degree_gcd(f, trim([j*f[j]%p for j in range(1, n+1)])):
        return None

    def mul(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        return rem(trim([x%p for x in c]), f)

    # Tabulate X^(p*i) mod f to apply Frobenius by linear combination.
    xp = rem([0]*p+[1], f)
    columns = [[1]]
    for _ in range(1, n):
        columns.append(mul(columns[-1], xp))
    possible, degree_count = {0}, {}
    h = [0, 1]
    for d in range(1, n//2+1):
        nxt = [0]*n
        for i, x in enumerate(h):
            for j, y in enumerate(columns[i]):
                nxt[j] += x*y
        h = [x%p for x in nxt]
        test = h.copy()
        test[1] = (test[1]-1)%p
        m = degree_gcd(f, trim(test)) - sum(v for e, v in degree_count.items() if d%e == 0)
        assert m >= 0 and not m%d
        degree_count[d] = m
        for _ in range(m//d):
            possible |= {e+d for e in possible}
    return {e for e in possible if 0 < e <= n//2}


def polynomials():
    primes = sieve(1000)
    for n in range(1, 61):
        coeff = [comb(n, k)**2*comb(2*k, k) for k in range(n+1)]
        possible = set(range(1, n//2+1))
        for p in range(2*n+1, len(primes)):
            if not possible:
                break
            if primes[p] and (degrees := factor_degrees(coeff, p)) is not None:
                possible &= degrees
        assert not possible, (n, possible)
    report(42, "Irreducibility over ℚ certified for every n from 1 to 60 by intersecting modular degree sets.")


def extremal(stop, b):
    """Count valid subsets of [0,stop) by choosing the next member."""
    mask = (1 << stop)-1
    def visit(A, one, two, three):
        if one == mask:
            end = stop-1
            total = 1
        else:
            todo = mask ^ one
            end = (todo & -todo).bit_length()-1
            total = 0
        for j in range(A.bit_length(), end+1):
            B = A | (1 << j)
            add = (B << j) & mask
            trip = three | (two & add)
            if trip.bit_count() <= b:
                total += visit(B, one | add, two | (one & add), trip)
        return total
    return visit(1, 1, 0, 0)


def basis(full):
    records = (HERE/'basis.txt').read_text().splitlines()
    assert len(records) == 7
    for i, row in enumerate(records):
        b, stop, nodes, ties, *w = map(int, row.split())
        assert b == i and nodes > ties > 0 and sorted(set(w)) == w
        assert w[0] == 0 and w[-1] < stop
        profile = Counter(x+y for x in w for y in w if x <= y)
        assert min(profile[n] for n in range(stop)) >= 1
        assert sum(profile[n] >= 3 for n in range(stop)) == b
        if full or b <= 2:
            assert extremal(stop, b) == ties and extremal(stop+1, b) == 0
    assert stop == 156 and b == 6 and ties == 3
    report(11, "Every basis has at least seven sums with three or more representations through 156. Three subsets attain the preceding cutoff with six such sums.")


def compare(folder):
    for seq, data in sorted(prefixes.items()):
        name = f"A{seq}.seq"
        file = folder/name[:4]/name
        if not file.exists():
            file = folder/name
        words = [x.split(' ', 2)[2] for x in file.read_text().splitlines() if x[:2] in ('%S', '%T', '%U')]
        values = list(map(int, ''.join(words).strip(',').split(',')))
        m = min(len(values), len(data))
        assert m >= 3 and values[:m] == data[:m], seq
        print(f"A{seq}  {m} terms match")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--oeis', type=Path, help=f'OEIS source tree at {OEIS}')
    parser.add_argument('--full', action='store_true', help='independently re-enumerate all seven basis thresholds')
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    if not __debug__:
        parser.error("Assertions are required. Omit -O.")
    for test in [shuffle, grids, reversals, words, additive, norms, greedy, graphs, arithmetic, polynomials]:
        test()
    basis(args.full)
    assert set(results) == set(range(1, 46))-{25}
    if args.oeis:
        compare(args.oeis)
    path = HERE/'results.json'
    text = json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True)+'\n'
    if args.write:
        path.write_text(text)
    assert path.read_text() == text
    print(f"{len(results)} target records match, including shared checks and two scope warnings.")
    if not args.full:
        print("Basis witnesses checked for all seven thresholds. Upper bounds rerun through b=2. Use --full for all.")


if __name__ == '__main__':
    main()
