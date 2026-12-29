"""Direct 3 by 3 products and literal tests on all five partitions."""
from collections import Counter
from itertools import product
from pathlib import Path
import runpy

THREE = [((0, 1, 2),), ((0,), (1,), (2,)),
         ((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]


def brute(a, b):
    if any(sum(x*y for x, y in zip(row, col)) == 0 for row in a for col in zip(*b)):
        return 0
    answer = 0
    for blocks in THREE:
        if not all(any(row[i] for i in block) for row in a for block in blocks):
            continue
        if all(any(all(col[i] for i in block) for block in blocks) for col in zip(*b)):
            answer += 1
    return answer


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    code = runpy.run_path(str(Path(__file__).with_name('verify.py')))
    vectors = [v for v in product(range(2), repeat=3) if any(v)]
    matrices = list(product(vectors, repeat=3))
    totals = Counter()
    for a, b in product(matrices, repeat=2):
        first = [x+2*y+4*z for x, y, z in a]
        second = [x+2*y+4*z for x, y, z in zip(*b)]
        answer = brute(a, b)
        assert answer == code['count'](first, second, 3)
        if all(i & j for i in first for j in second):
            totals[answer] += 1
    print(len(matrices)**2, 'pairs of matrices with no zero row')
    print('For positive products, histogram of the number of partitions', dict(sorted(totals.items())))
