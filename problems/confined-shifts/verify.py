"""Compare a matrix program with independent periodic matching counts."""
from collections import Counter
from math import factorial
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


def permanent(n, k):
    ways = {0: 1}
    for i in range(n):
        new = Counter()
        for used, mult in ways.items():
            for j in range(k):
                dest = 1 << ((i+j) % n)
                if not used & dest:
                    new[used | dest] += mult
        ways = new
    return ways[(1 << n)-1]


def transfer(n):
    answer = [0]*4
    for start in range(8):
        dist = {start: 1}
        for _ in range(n):
            new = Counter()
            for mask, count in dist.items():
                for j in range(4):
                    bit = 1 << j
                    if mask & bit or not (mask | bit) & 1:
                        continue
                    new[(mask | bit) >> 1] += count
            dist = new
        answer[start.bit_count()] += dist[start]
    return answer


if __name__ == '__main__':
    w, x, y, z = 11, 7, 4, 2
    data = [6]
    for k in range(1, 199):
        w, x, y, z = 2*w-z, w, x, y
        if k >= 3:
            data.append(z)
    assert data[:5] == [6, 11, 20, 36, 65]
    for i in range(3, len(data)):
        assert data[i]-sum(data[i-3:i]) == (-1 if i == 3 else -2)
    assert [a-(2*data[i-1] if i else 0)+(data[i-4] if i >= 4 else 0)
            for i, a in enumerate(data)] == [6, -1, -2, -4, -1]+[0]*(len(data)-5)
    lucas = [3, 1, 3]
    for i in range(3, 201):
        lucas.append(sum(lucas[-3:]))
    for n in range(4, 201):
        count = transfer(n)
        assert count == [1, lucas[n], lucas[n], 1]
        if n <= 18:
            assert permanent(n, 4) == sum(count)
        if n <= 7:
            assert sum(count) == 4*data[n-4]
        else:
            assert sum(count) > 4*data[n-4]
    triangle = []
    for n in range(1, 11):
        triangle.extend(permanent(n, k) for k in range(1, n+1))
        assert triangle[-1] == factorial(n)
    compare('A000382', data)
    compare('A008305', triangle)
    print("Two readings checked through 200. Direct fourth-column counts through 18.")
    print("At n=8 the Heinz program gives", data[4], "while the permanent is", permanent(8, 4))
