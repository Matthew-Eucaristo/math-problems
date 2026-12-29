"""Check the construction and both cases of the finite exclusion."""
import argparse
from importlib.util import find_spec
from itertools import combinations
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STEPS = ((1, 5), (2, 3), (4, 6))


def color(u, v):
    r = (u-v) % 13
    if r == 0:
        return 0
    return next(i for i, block in enumerate(STEPS) if min(r, 13-r) in block)


def construction():
    assert sorted(t for block in STEPS for t in block) == list(range(1, 7))
    for k in range(3):
        for i, j in combinations(range(13), 2):
            if color(i, j) != k:
                assert any(t not in (i, j) and color(i, t) == color(j, t) == k
                           for t in range(13))
    # Direct union-of-leaves check, including within a duplicated group.
    for n in range(14, 58, 2):
        for u, v in combinations(range(n), 2):
            for k in range(3):
                if color(u, v) == k:
                    continue
                count = sum(color(u, z) != k or color(v, z) != k
                            for z in range(n) if z not in (u, v))
                assert count < n-2
    print('The 13-point rule and all even orders 14 through 56 passed.', flush=True)


def cpp(name):
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/name
        subprocess.run(['c++', '-std=c++20', '-O3', str(HERE/(name+'.cpp')), '-o', exe],
                       check=True)
        rows = subprocess.check_output([exe], text=True).splitlines()
    for row in rows:
        print(row, flush=True)
    if name == 'light':
        assert rows == ['10 vertices, 1 at 15 edges, 1 shapes, 2880 placements, no survivor',
                        '12 vertices, 3 at 21 edges, 58 shapes, 8303392 placements, no survivor']
    elif name == 'profiles':
        assert rows == [f'a = {a}, {count} nonempty profiles excluded'
                        for a, count in enumerate((173, 273, 357, 457), 6)]
    else:
        assert len(rows) == 4
        for n, row in zip((6, 8, 10, 12), rows):
            profiles = sum(1 for a in range(n+1) for b in range(a, n+1)
                           for c in range(max(b, 1), n-a-b+1))
            nodes = {6: 0, 8: 0, 10: 24086, 12: 245486044}[n]
            assert row == f'{n} vertices, {profiles} profiles, {nodes} nodes, no survivor'


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpp', action='store_true',
                        help='Use the longer C++ search for the heavy case even with python-sat.')
    args = parser.parse_args()
    construction()
    cpp('light')
    cpp('profiles')
    if not args.cpp and find_spec('pysat') is not None:
        subprocess.run([sys.executable, '-IB', str(HERE/'independent.py')], check=True)
    else:
        print('Starting the heavy case in C++. Allow tens of minutes.', flush=True)
        cpp('heavy')
