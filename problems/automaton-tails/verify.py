from pathlib import Path
import sys


def compare(key, expected):
    if len(sys.argv) == 2:
        file = Path(sys.argv[1])/'seq'/key[:4]/(key+'.seq')
        terms = ''.join(s.split()[2] for s in file.read_text().splitlines()
                        if s[:3] in ('%S ', '%T ', '%U '))
        data = list(map(int, terms.split(',')))
        assert data == expected[:len(data)], key
        print(key, len(data), "export terms match")


def evolve(rule, steps):
    # Start with twice the cone radius. Discard both boundary cells at each step.
    row = [0]*(2*steps)+[1]+[0]*(2*steps)
    bits = [int(t) for t in f'{rule:08b}']
    for n in range(steps+1):
        mid = len(row)//2
        yield row[mid-n:mid+n+1]
        row = [bits[7-(4*a+2*b+c)] for a, b, c in zip(row, row[1:], row[2:])]


def check(key, a, denominator, numerator):
    for n in range(len(a)):
        val = sum(a[n-i]*v for i, v in enumerate(denominator) if i <= n)
        assert val == (numerator[n] if n < len(numerator) else 0)
    assert numerator[5] != 0
    print(key, "101 coefficients, recurrence residual at 5:", numerator[5])
    compare(key, a)


r = list(evolve(169, 100))
s = list(evolve(233, 100))
for j in range(6):
    print(j, ''.join(map(str, r[j])).center(11), ''.join(map(str, s[j])).center(11).rstrip())
for b, key, other in [(10, 'A267588', 'A267876'), (2, 'A267589', 'A267877')]:
    middle = ''.join(str(u[i]) for i, u in enumerate(r))
    assert middle == '10100'+'1'*96
    a = [int(middle[:n+1], b) for n in range(101)]
    check(key, a, [1, -1-b, b], [1, -1, 1, -1, 0, 1])
    a = [int(''.join(map(str, u)), b) for u in s]
    assert all(a[n] == (b**(2*n+1)-1)//(b-1) for n in range(4, 101))
    p = [1, -101, 10201, 89910, 0, -100000] if b == 10 else [1, -5, 25, 14, 0, -32]
    check(other, a, [1, -1-b*b, b*b], p)
counts = [sum(map(sum, s[:n+1])) for n in range(101)]
assert counts == [n*(n-1)+3*n-5+([6, 3, 1][n] if n < 3 else 0) for n in range(101)]
check('A267882', counts, [1, -3, 3, -1], [1, -2, 4, 0, 0, -1])
