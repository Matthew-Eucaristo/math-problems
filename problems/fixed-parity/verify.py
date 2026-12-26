"""Independent interval exclusions, quadratic witnesses and arithmetic checks for Q219."""
from fractions import Fraction as F
from itertools import groupby, product
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

decide = run_path(str(Path(__file__).with_name('solve.py')))['decide']


def periodic(word, parity, r):
    """Recover ordinary CF digits and an exact quadratic value from a signed LR word."""
    prefix, period, sign = (word[k] for k in ('prefix', 'period', 'sign'))
    assert sign in (-1, 1) and set(period) == {'L', 'R'}
    runs = [(k, len(list(g))) for k, g in groupby(prefix + period*5)]
    if runs[0][0] == 'R':
        runs.pop(0)
    digits = [n for _, n in runs[:-1]]
    if sign < 0:  # complement the positive fractional part
        if digits[0] == 1:
            digits = [digits[1]+1] + digits[2:]
        else:
            digits = [1, digits[0]-1] + digits[1:]
    assert len(digits) >= 4 and all(k == r for k in digits[parity == 'E'::2])

    def matrix(w):
        a, b, c, d = 1, 0, 0, 1
        for ch in w:
            if ch == 'R':
                b, d = a+b, c+d
            else:
                assert ch == 'L'
                a, c = a+b, c+d
        return a, b, c, d

    a, b, c, d = matrix(period)
    # The period fixes (a-d + sqrt(D))/(2c).
    D = (a-d)**2 + 4*b*c
    assert c > 0 and b > 0 and isqrt(D)**2 < D
    u, v, w, z = matrix(prefix)
    x, y = u*(a-d)+2*c*v, w*(a-d)+2*c*z
    den = y*y-D*w*w
    return F(sign*(x*y-u*w*D), den), F(sign*(u*y-x*w), den), D


def check_words(result, r, pair, operation, t):
    (a, b, D), (u, v, E) = [periodic(word, par, r)
                             for word, par in zip(result['words'], pair, strict=True)]
    # Convert both to the basis 1, sqrt(D) without factoring.
    root = isqrt(D*E)
    assert root*root == D*E
    v *= F(root, D)
    if operation == 'product':
        assert a*u+b*v*D == t and a*v+b*u == 0
    else:
        assert a+u == t and b+v == 0


def test(r, pair, op, t, expected=None):
    result = decide(r, pair, op, t)
    if expected is not None:
        assert result['yes'] == expected, (r, pair, op, t)
    if result['yes']:
        check_words(result, r, pair, op, t)
    return result['yes']


def construct(p, q):
    """Generate the two expansions of Section 4 independently of the graph."""
    def word(integer, prefix, period):
        def runs(free):
            return ''.join('L'*n + 'RR' for n in free)
        return dict(sign=1, prefix='R'*integer+runs(prefix), period=runs(period))

    if p % 4:
        s = 1 if p % 2 else 2
        P = p//s
        k = (P-1)//2
        D = -s*k
        first = [q*(2*P+2)//s] if k else []
        second = [k] if k else []
        A = B = [2*P*q//s]
    else:
        m = p//4
        N = m*q
        if N == 1:
            return [word(3, [9], [8]), word(1, [3], [8])]
        D = 1-2*m
        first, second = [q], [2*N+m]
        A, B = [N], [(N-1)//2, 2*N+1]
    ell = next(k for k in range(1, q+1) if (p*k-D) % q == 0)
    return [word((p*ell-D)//q, first, A), word(0, [ell]+second, B)]


def elementary(r):
    """A sufficient arithmetic obstruction. Bounded search for r <= 65536 only."""
    for q in range(3, 17):
        for p in range(2, q):
            if p*q >= r or gcd(p, q) > 1 or r % p == 0:
                continue
            if all(p % h and q % h for h in (q-p, (-p*(r+1)) % q or q)):
                return p, q


SPECIAL = {
    3: (2, 11), 4: (3, 11), 5: (2, 5), 6: (4, 13), 7: (2, 5),
    8: (3, 8), 9: (2, 9), 10: (3, 10), 11: (2, 7), 12: (5, 9),
    13: (2, 9), 14: (3, 7), 18: (7, 13), 22: (3, 11), 24: (5, 12),
    30: (4, 11), 60: (8, 15),
}


def exclude(r, p, q):
    """No graph code. Enclose two tails in open rational intervals, then bisect."""
    assert 1 < p < min(r, q) and gcd(p, q) == 1 and r % p
    # At a node the next free digit is >= n after the stored complete pairs.
    def span(node):
        digits, n = node
        low, high = F(0), F(1)/(n+F(1, r+1))
        for m in reversed(digits):
            low = 1/(m+1/(r+low))
            high = 1/(m+1/(r+high))
        return low, high

    def split(node):
        digits, n = node
        return [(digits, n+1), (digits+(n,), 1)]

    nodes = 0
    root = ((), 1)
    # qb = d + p/(r+z), d nonzero. The proof reduces d=0 to a nonzero d.
    trials = [(False, d) for d in range(1-p, q) if d]
    # qb = T - pz, where T = qi - pj for j = 1 or r+1.
    trials += [(True, t) for j in (1, r+1) for t in range(1, p+q) if (t+p*j) % q == 0]
    for negative, value in trials:
        stack = [(root, root)]
        while stack:
            nodes += 1
            assert nodes <= 500, 'unresolved branch, never infer exclusion from a timeout'
            x, y = stack.pop()
            l, h = span(x)
            a, b = span(y)
            if negative:
                L, H = value-p*b, value-p*a
            else:
                L, H = value+p/(r+b), value+p/(r+a)
            if q*h <= L or H <= q*l:
                continue
            if q*(h-l) >= H-L:
                stack.extend((child, y) for child in split(x))
            else:
                stack.extend((x, child) for child in split(y))
    return nodes


def reader_examples():
    targets = ['2/11', '0', '1', '-1/2', '1/2', '1/3', '1/4', '1/5', '2/3', '3/4',
               '4/5', '3/5', '2/5', '8/9', '4']
    data = {}
    for r, pair, op, t in product(range(2, 6), ('EE', 'OE', 'OO'), ('product', 'sum'), targets):
        result = decide(r, pair, op, t)
        if result['yes']:
            check_words(result, r, pair, op, F(t))
        data[f'{r} {pair} {op} {t}'] = result
    return data


def main():
    data = reader_examples()
    assert data == json.loads(Path(__file__).with_name('examples.json').read_text())
    print(len(data), 'offline examples reproduced')
    found = {r for r in range(3, 65537) if elementary(r) is None}
    assert found == set(SPECIAL)
    sizes = []
    for r, (p, q) in SPECIAL.items():
        sizes.append(exclude(r, p, q))
        test(r, 'EE', 'product', F(p, q), False)
    print('65534 values of r, 17 exceptional rows,', sum(sizes), 'interval nodes, maximum', max(sizes))
    for r in range(2, 16):
        test(r, 'EE', 'sum', F(r, r+1), False)
        test(r, 'OO', 'sum', 0, False)
        test(r, 'OE', 'sum', 0, False)
        test(r, 'OE', 'product', F(1, r), False)
        test(r, 'OO', 'product', F(1, (r+1)**2), False)
        test(r, 'EE', 'product', 1, True)
    print('84 additional checks of the six parity cases')
    yes = count = 0
    for p, q in product(range(1, 16), repeat=2):
        if gcd(p, q) == 1:
            test(2, 'EE', 'product', F(p, q), True)
            count += 1
    print(count, 'positive reduced targets for EE at r=2, height at most 15')
    examples = 0
    for p, q in product(range(1, 33), repeat=2):
        if gcd(p, q) == 1 and p % 8:
            check_words(dict(words=construct(p, q)), 2, 'EE', 'product', F(p, q))
            examples += 1
    print(examples, 'explicit Section 4 pairs checked by quadratic arithmetic')
    targets = {F(p, q) for q in range(1, 5) for p in range(-4, 5)}
    for r, pair, t, op in product((2, 3), ('OO', 'OE', 'EE'), targets, ('sum', 'product')):
        yes += test(r, pair, op, t)
    print(len(targets)*12, 'signed trials with', yes, 'exactly replayed witnesses')
    print('Finite samples are not a universality test.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    main()
