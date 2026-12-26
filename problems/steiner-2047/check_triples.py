"""Independent validation from the factor labels alone. No construction code or table."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import iter_unpack
import sys


def check(data):
    assert len(data) == 1024*1023
    colors = [-1] + [10-v.bit_length() for v in range(1, 1024)]
    for color, size in enumerate((510, 250, 142, 62, 60)):
        colors.extend([color]*size)
    other = colors[:1024]+[10]*1024
    assert len(colors) == len(other) == 2048
    assert len(set(colors[1:])) == 10 and len(set(other[1:])) == 11
    pairs = [bytearray(2048) for _ in range(2048)]
    levels = Counter()

    def triple(a, b, c):
        assert 1 <= a < b < c < 2048
        for f in (colors, other):
            assert len({f[a], f[b], f[c]}) == 2, (a, b, c)
        assert not (pairs[a][b] or pairs[a][c] or pairs[b][c]), (a, b, c)
        pairs[a][b] = pairs[a][c] = pairs[b][c] = 1
        assert a.bit_length() < b.bit_length() == c.bit_length()
        levels[c.bit_length()] += 1

    for x in range(1, 1024):
        for y in range(x+1, 1024):
            z = x ^ y
            if y < z:
                triple(x, y, z)
    labels = iter_unpack('<H', data)
    for z in range(1024, 2048):
        for y in range(1024, z):
            x, = next(labels)
            assert 1 <= x <= 1023
            triple(x, y, z)
    assert next(labels, None) is None
    for x in range(1, 2048):
        assert all(pairs[x][x+1:]), x
    for h in range(2, 12):
        assert levels[h] == (2**(h-1)-1)*2**(h-2)
    print('Certificate SHA-256', sha256(data).hexdigest())
    print('All', sum(levels.values()), 'triples have exactly two colors in both colorings.')
    print('All', sum(map(sum, pairs)), 'pairs occur exactly once. Every doubling level passed.')
    print('Ten classes', sorted(Counter(colors[1:]).values()))
    print('Eleven classes', sorted(Counter(other[1:]).values()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    check(Path(sys.argv[1] if len(sys.argv) > 1 else 'factors.bin').read_bytes())
