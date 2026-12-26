from math import comb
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


def rows(p, q):
    first, second = [p], [q, 0]
    yield first
    yield second
    for _ in range(2, 81):
        first, second = second, [x-y for x, y in zip(second+[0], [0, 0]+first)]
        yield second


def coefficient(n, k):
    if k % 2 or k < 0 or k > n:
        return 0
    return (-1)**(k//2)*comb(n-k//2, k//2)


for p in range(-4, 5):
    for q in range(-4, 5):
        for n, (base, new) in enumerate(zip(rows(p, q), rows(p+1, q+1))):
            for k, (a, b) in enumerate(zip(base, new)):
                s = coefficient(n, k)
                assert b-a == s
                if n >= 2:
                    assert a == q*s+(q-p)*coefficient(n-2, k-2)
print("81 pairs of initial values, all rows through 80")
compare('A195673', sum(rows(-2, 3), []))
compare('A053119', sum(rows(1, 1), []))
