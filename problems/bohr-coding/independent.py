"""Independent check of all symbols used in the examples, by rational bounds."""
from fractions import Fraction as Q
from pathlib import Path
import runpy


def check():
    # Generate consecutive convergents and order them by value.
    p, q = 1, 1
    for _ in range(28):
        p, q = p+2*q, p+q
    lo, hi = sorted((Q(p, q)-1, Q(p+2*q, p+q)-1))
    assert (1+lo)**2 < 2 < (1+hi)**2

    def bit(j):
        lower, upper = sorted((Q(1, 2)+2*j*lo, Q(1, 2)+2*j*hi))
        assert lower//1 == upper//1
        return str(1-lower//1 % 2)

    data = runpy.run_path(str(Path(__file__).with_name('verify.py')))
    symbols = {}
    for r in range(1, 101):
        row = data['example'](r)
        for m, target in ((0, 'w'), (row['home'], 'w'), (-row['home'], 'w'),
                          (row['plus'], 'right'), (row['minus'], 'left')):
            for j in range(m-r, m+r+1):
                if j not in symbols:
                    symbols[j] = bit(j)
            assert ''.join(symbols[j] for j in range(m-r, m+r+1)) == row[target]
    print(len(symbols), 'distinct positions certified by continued fractions.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
