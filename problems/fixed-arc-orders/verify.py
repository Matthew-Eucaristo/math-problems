"""DAG counts by two decompositions, polynomial identities and optional OEIS checks."""
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import sys


def compare(key, expected):
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])/'seq'/key[:4]/(key+'.seq')
        text = ''.join(s.split()[2] for s in path.read_text().splitlines()
                       if s[:3] in ('%S ', '%T ', '%U '))
        values = list(map(int, text.split(',')))
        assert values and expected[:len(values)] == values, key
        print(key, len(values), "export terms matched")


KEYS = ['A147796', 'A147817', 'A147821', 'A147860', 'A147872', 'A147881', 'A147883', 'A147964']

# Multiply the following polynomials by (n)_offset and divide by k!.
CLOSED = {
    3: (3, [1, 0, -5, -6]),
    4: (4, [1, 2, -5, -22, -30]),
    5: (4, [1, 1, -15, -45, -4, 326, 900]),
    6: (4, [1, 0, -26, -60, 131, 1200, 3374, -4140, -44640]),
    7: (5, [1, 3, -26, -168, -259, 1743, 15044, 40722, -111060, -817320]),
    8: (5, [1, 2, -43, -226, -21, 5110, 36247, 91954, -612172, -5449152, -2743020, 82544280]),
    9: (5, [1, 1, -61, -271, 501, 10539, 69721, 170899, -1975510, -21334612,
            -30150228, 619527780, 1942605000, -10974342960]),
    10: (5, [1, 0, -80, -300, 1366, 18300, 117700, 293220, -4873571, -63731100,
             -168619940, 2528179320, 17989477164, -56994404400, -561199055760, 1856094609600])}


def closed(k, n):
    r, coefficients = CLOSED[k]
    assert len(coefficients) == 2*k-r+1
    value = 0
    for c in coefficients:
        value = value*n+c
    out, remainder = divmod(value*prod(range(n-r+1, n+1)), factorial(k))
    assert remainder == 0
    return out


def multiply(a, b, K):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(K+1)]


def inclusion(N, K):
    rows = [[1]+[0]*K]
    for n in range(1, N+1):
        row = [0]*(K+1)
        for s in range(1, n+1):
            weights = [comb(s*(n-s), i) for i in range(K+1)]
            term = multiply(rows[n-s], weights, K)
            for k in range(K+1):
                row[k] += (-1)**(s-1)*comb(n, s)*term[k]
        rows.append(row)
    return rows


def layers(N, K):
    # A disjoint count by the exact source set, without alternating signs.
    counts = [{0: [1]+[0]*K}]
    for n in range(1, N+1):
        groups = {}
        for s in range(1, n+1):
            acc = [0]*(K+1)
            for t, row in counts[n-s].items():
                if t > K:
                    continue
                free = [comb(s*(n-s-t), i) for i in range(K+1)]
                hit = [0]+[comb(s, i) for i in range(1, K+1)]
                term = multiply(row, free, K)
                for _ in range(t):
                    term = multiply(term, hit, K)
                for k in range(K+1):
                    acc[k] += comb(n, s)*term[k]
            groups[s] = acc
        counts.append(groups)
    return [list(map(sum, zip(*g.values()))) for g in counts]


def numerator(k, rows):
    out = [0]*(2*k+1)
    column = [r[k] for r in rows[:2*k+1]]
    support = []
    for j in range(2*k+1):
        use = column[0]
        assert use >= 0
        support.append(use)
        for h in range(2*k-j+1):
            out[j+h] += use*(-1)**h*comb(2*k-j, h)
        column = [b-a for a, b in zip(column, column[1:])]
    assert sum(out) == support[-1] == factorial(2*k)//factorial(k)
    return support, out


def direct(n, k):
    # Direct topological deletion on each selected subset of arcs.
    choices = [(x, y) for x in range(n) for y in range(n) if x != y]
    result = 0
    for arcs in combinations(choices, k):
        remaining = set(range(n))
        while remaining:
            incoming = {y for x, y in arcs if x in remaining}
            if remaining <= incoming:
                break
            remaining &= incoming
        result += not remaining
    return result


if __name__ == '__main__':
    rows = inclusion(20, 15)
    assert rows == layers(20, 15)
    compare('A081064', sum([r[:comb(n, 2)+1] for n, r in enumerate(rows[:7])], [])+rows[7][:6])
    print("Two independent counts agree for n=0..20 and k=0..15")
    for k, key in enumerate(KEYS, 3):
        offset = CLOSED[k][0]
        support, p = numerator(k, rows)
        for n in range(2*k+1):
            assert rows[n][k] == closed(k, n)
        if k <= 5:
            assert all(rows[n][k] == direct(n, k) for n in range(1, 6))
            target = {3: [6, 110, 2, 2], 4: [186, 1376, 36, 96, -14],
                      5: [108, 4992, 21912, 552, 3492, -936, 120]}[k]
            assert p == [0]*offset + target
            print(k, "non-isolated counts:", support[offset:], "numerator:", target)
        compare(key, [closed(k, n) for n in range(offset, 60)])
    print("All eight degree-bounded identities certified through k=10.")
