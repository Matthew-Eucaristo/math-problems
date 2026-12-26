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


def horner(coeffs, n):
    r = 0
    for t in coeffs:
        r = r*n+t
    return r


def difference(a, h):
    return [x-(a[i-h] if i >= h else 0) for i, x in enumerate(a)]


def numerator(a, d):
    for _ in range(d):
        a = difference(a, 2)
    return difference(a, 1)


starts, roots = [0], [0]
ms = [m for m in range(1, 601) if m % 3]
for n, m in enumerate(ms, 1):
    assert m == (3*n-1)//2
    b, r = divmod((m-1)*(m*m*(m-2)-4*(m+1)), 6)
    c, s = divmod(m*(m*m-1)*(m*m+2), 6)
    assert r == s == 0
    assert b*64 == horner(([54, -252, 312, -144, 64], [54, -180, 96, -12, 42])[n%2], n)
    assert c*64 == horner(([81, -270, 396, -312, 96, 0], [81, -135, 126, -66, -15, 9])[n%2], n)
    if n <= 24:
        assert sum(x**3 for x in range(b, b+m**3)) == c**3
    starts.append(b)
    roots.append(c)
for a, d, p in [(starts, 4, [0, 0, -2, 8, 36, 147, 69, 60, 5, 1]),
                (roots, 5, [0, 0]+[6*x for x in (1, 29, 55, 241, 158, 241, 55, 29, 1)])]:
    assert numerator(a, d) == p+[0]*(len(a)-len(p))
print("400 pairs checked, including 24 direct sums of consecutive cubes")
compare('A001651', ms)
compare('A253778', starts[1:])
compare('A253779', roots[1:])
