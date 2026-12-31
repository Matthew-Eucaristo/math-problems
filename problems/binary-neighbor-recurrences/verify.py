"""Prove the archived binary strip recurrences by a finite residual test."""
import argparse
import hashlib
import json
from collections import defaultdict
from itertools import product
from math import isqrt
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
extract = runpy.run_path(str(HERE/'count.py'))['coefficient']
P = 1000003
DIRECTIONS = {
    "king-move": "HVDA",
    "horizontally, diagonally or antidiagonally": "HDA",
    "horizontally, vertically or antidiagonally": "HVA",
    "horizontally or antidiagonally": "HA",
    "horizontally or vertically": "HV",
}
STEPS = dict(H=(0, 1), V=(1, 0), D=(1, 1), A=(1, -1))


def records(path=HERE/'sources.txt'):
    lines = defaultdict(list)
    for line in path.read_text().splitlines(keepends=True):
        assert re.match(r"%[A-Za-z] A\d{6} ", line)
        lines[line[3:10]].append(line)
    return {k: ''.join(v) for k, v in lines.items()}


def parse(source):
    fields = defaultdict(list)
    for line in source.splitlines():
        fields[line[1]].append(line[11:])

    def single(field):
        value, = fields[field]
        return value

    assert single('O').startswith('1,') and single('A').startswith('_R. H. Hardin_, ')
    title = single('N')
    a, b, un, counts, name = re.fullmatch(
        r"Number of (n|\d+) *X *(n|\d+) 0\.\.1 arrays with every element (un)?equal "
        r"to ([0-9, ]+ or \d) (.+) adjacent elements, with upper left element zero\.", title
    ).groups()
    assert (a == 'n') != (b == 'n')
    width = int(b if a == 'n' else a)
    allowed = list(map(int, counts.replace(' or ', ', ').split(', ')))
    dirs = DIRECTIONS[name]
    prefix = list(map(int, ''.join(single(f) for f in 'STU').split(',')))
    formula, start = re.fullmatch(
        r"Empirical: a\(n\) = (.+) for n *> *(\d+)\.?", single('F')
    ).groups()
    terms = formula.replace(' ', '')
    lag = []
    while terms:
        token = re.match(r"([+-]?)(?:(\d+)\*)?a\(n-(\d+)\)", terms)
        sign, scale, index = token.groups()
        assert int(index) > len(lag) and (not lag or sign)
        lag += [0] * (int(index) - 1 - len(lag))
        lag.append((-1 if sign == '-' else 1) * int(scale or 1))
        terms = terms[token.end():]
    assert lag[-1] and int(start) >= len(lag) + 1
    return dict(width=width, rows=a == 'n', different=bool(un), allowed=allowed,
                moves=dirs, prefix=prefix, lag=lag, start=int(start)+1)


def examples(src):
    lines = [s[11:] for s in src.splitlines() if s[1] == 'e']
    mode, n = re.fullmatch(r"(Some|All) solutions for n=(\d+):?", lines[0]).groups()
    columns = [row.replace('.', '').split() if '.' in row else
               [s.replace(' ', '') for s in re.split(r' {2,}', row.strip())]
               for row in lines[1:]]
    grids = list(zip(*columns, strict=True))
    assert grids and (mode != 'All' or len(grids) == len(set(grids)))
    return mode, int(n), grids


def moves(rule):
    for name in rule['moves']:
        i, j = STEPS[name]
        yield i, j
        yield -i, -j


def valid(grid, rule):
    height, width = len(grid), len(grid[0])
    steps = list(moves(rule))
    return grid[0][0] == '0' and all(sum(
        (grid[r+dr][c+dc] != grid[r][c]) == rule['different']
        for dr, dc in steps if 0 <= r+dr < height and 0 <= c+dc < width
    ) in rule['allowed'] for r in range(height) for c in range(width))


def count(rule, end):
    width = rule['width']
    # Each element of alphabet is an entire slice perpendicular to the n-axis.
    alphabet = list(product((0, 1), repeat=width))
    steps = [(dr, dc) if rule['rows'] else (dc, dr) for dr, dc in moves(rule)]
    ok, diff = set(rule['allowed']), rule['different']
    tests = [[(1+i, j+x) for i, j in steps if 0 <= j+x < width] for x in range(width)]

    def good(left, mid, right):
        stack = left, mid, right
        return all(sum((stack[i][j] != mid[x]) == diff for i, j in checks
                       if stack[i] is not None) in ok for x, checks in enumerate(tests))

    states = list(product(alphabet, repeat=2))
    q = len(alphabet)
    initial = [int(a[0] == 0 and good(None, a, b)) for a, b in states]
    accept = [k for k, (a, b) in enumerate(states) if good(a, b, None)]
    successors = [[(k % q)*q+j for j, c in enumerate(alphabet) if good(a, b, c)]
                  for k, (a, b) in enumerate(states)]
    values = [0, sum(a[0] == 0 and good(None, a, None) for a in alphabet)]
    row = initial
    for n in range(2, end+1):
        values.append(sum(row[k] for k in accept))
        nxt = [0]*len(states)
        for k, v in enumerate(row):
            if v:
                for j in successors[k]:
                    nxt[j] += v
        row = nxt
    return values


def hankel(a, first, r):
    # Exact lower bound on rank over Q by reduction modulo P.
    h = [[a[first+i+j] % P for j in range(r)] for i in range(r)]
    det = 1
    for i in range(r):
        k = next((k for k in range(i, r) if h[k][i]), None)
        if k is None:
            return 0
        if k != i:
            h[i], h[k] = h[k], h[i]
            det = -det
        det = det * h[i][i] % P
        inv = pow(h[i][i], -1, P)
        for row in h[i+1:]:
            f = row[i] * inv % P
            for j in range(i+1, r):
                row[j] = (row[j] - f*h[i][j]) % P
    return det


def prove(key, src):
    rule = parse(src)
    c, start, w = rule['lag'], rule['start'], rule['width']
    r = len(c)
    p = rule['prefix']
    end = max(start + 4**w - 1, start + r, len(p), 7)
    a = count(rule, end)
    assert a[1:len(p)+1] == p, (key, 'prefix')
    mode, size, boards = examples(src)
    if mode == 'All':
        assert len(boards) == a[size], key
    for board in boards:
        assert len(board) == (size if rule['rows'] else w)
        assert all(len(row) == (w if rule['rows'] else size) for row in board)
        assert valid(board, rule), (key, board)
    # Multiply sum a(n)x^n by 1 - sum c_i x^i. The constant term is zero.
    coeff = [a[n] - sum(b*a[n-i] for i, b in enumerate(c, 1) if i < n)
             for n in range(end+1)]
    assert not any(coeff[start:]), (key, 'recurrence', start)
    degree = max(i for i, v in enumerate(coeff) if v)
    first = max(degree+1, r+1)
    det = hankel(a, first-r, r)
    assert first == start and coeff[start-1] and det, key
    if w == 5:
        assert end >= 2*start-3 and hankel(a, 1, start-1), (key, "initial rank")
    for n, mod in ((1, 1), (start-1, 8), (start, 97), (end, 10**9+7)):
        assert extract(n, coeff[:degree+1], [1]+[-v for v in c], mod) == a[n] % mod, key
    return dict(order=r, first=first, det=det, numerator=coeff[:degree+1],
                last=str(a[end]), end=end, examples=len(boards), terms=len(p))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--oeis', type=Path, help='Root of the pinned oeisdata checkout')
    parser.add_argument('--print-results', action='store_true')
    args = parser.parse_args()
    assert all(P % t for t in range(2, isqrt(P)+1))
    digest = hashlib.sha256((HERE/'sources.txt').read_bytes()).hexdigest()
    assert digest == '6bba2d847c9c22afe98102018f77775de696181bd979e44fd52b14b9b55add99'
    cases = records()
    assert len(cases) == len({tuple(parse(v)['prefix'][:12]) for v in cases.values()}) == 150
    wide = [parse(v) for v in cases.values() if parse(v)['width'] == 5]
    assert len(wide) == len({tuple(v['lag']) for v in wide}) == 50
    results = {}
    for key, source in cases.items():
        if args.oeis:
            assert (args.oeis/'seq'/key[:4]/(key+'.seq')).read_bytes() == source.encode(), key
        results[key] = prove(key, source)
    if args.print_results:
        print(json.dumps(results, indent=1))
    else:
        assert results == json.loads((HERE/'results.json').read_text())
        print('Verified', len(results), 'recurrences, sharp starts and minimum eventual orders.')
        print(sum(v['terms'] for v in results.values()), 'source terms and',
              sum(v['examples'] for v in results.values()), 'example boards checked.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    main()
