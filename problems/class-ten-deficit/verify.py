"""Separate local-pattern, terminal-block and branching computations for Class 10."""
from collections import Counter
from decimal import Decimal as D, localcontext


def direct(n):
    # Insert a last value of each possible rank. Test every newly formed triple.
    counts = Counter()

    def extend(word, rises):
        if len(word) == n:
            counts[rises, n-2*rises] += 1
            return
        for j in range(len(word)+1):
            nxt = tuple(v+(v >= j) for v in word)+(j,)
            if len(nxt) >= 3:
                a, b, c = nxt[-3:]
                if a < b < c or a < c < b or b < c < a:
                    continue
            extend(nxt, rises+int(len(nxt) > 1 and nxt[-2] < j))

    extend((), 0)
    return counts


def counts(Dmax, Hmax):
    # Group terms by the number j of ascents BEFORE adding the terminal block.
    table = [[1]*(Hmax+1)]
    for d in range(1, Dmax+1):
        out = [0]*(Hmax+1)
        for j in range(Hmax+1):
            multiplier = 1
            for h in range(j, Hmax+1):
                out[h] += table[-1][j]*multiplier
                multiplier = multiplier*(h+j+d)//(h+1-j)
        table.append(out)
    return table


def transition(prob, d, r):
    # Given j particles, add NB(2*j+d-2,r) plus one geometric with parameter r^2.
    # Higher degrees can never return after truncation.
    result = [D(0)]*len(prob)
    for j, initial in enumerate(prob):
        shape = 2*j+d-2
        p = initial*(1-r)**shape
        for i in range(len(prob)-j):
            result[j+i] += p
            p = p*r*(shape+i)/(i+1)
    for h in range(len(prob)):
        result[h] = (1-r*r)*result[h] + (r*r*result[h-1] if h else 0)
    return result


def branching(table, dmax, hmax):
    with localcontext() as ctx:
        ctx.prec = 65
        lam = c = D(1)
        for d in range(1, dmax+1):
            lam = (lam+2+(lam*lam+4*lam).sqrt())/2
            r = 1/lam
            c *= (1-r)**(2-d)/(1-r*r)
            if d == 1:
                first = r
                a = [D(1)]+[D(0)]*hmax
                b = [D(0)]+[(1-r*r)*(r*r)**j for j in range(hmax)]
            else:
                a, b = transition(a, d, r), transition(b, d, r)
            pa = pb = D(0)
            for h in range(hmax+1):
                pa += a[h]
                pb += b[h]
                value = D(table[d][h])/(c*lam**h)
                mixture = (1+first)*pa-first*pb
                assert abs(value-mixture) < D('1e-52'), (d, h)
                assert pb <= pa+D('1e-55')
                assert 0 < value <= 1+first+D('1e-55')
    print(dmax*(hmax+1), 'coefficients agree with the branching representation.')


def saddle(n):
    from math import log
    x = n/log(n)
    for _ in range(12):
        x -= (x*log(2*x)-n)/(1+log(2*x))
    return x, x*(2/(n+x))**0.5


def diagnostic(table, n):
    weights = [(d, table[d][(n-d)//2]) for d in range(n % 2, n+1, 2)]
    count = sum(w for d, w in weights)
    mean = sum(d*w for d, w in weights)/count
    variance = sum(d*d*w for d, w in weights)/count-mean*mean
    center, scale = saddle(n)
    print(f'n={n}, mean={mean:.6f}, sd={variance**.5:.6f}, '
          f'saddle={center:.6f}, scale={scale:.6f}')


if __name__ == '__main__':
    table = counts(240, 120)
    for n in range(12):
        raw = direct(n)
        assert raw == Counter({(h, n-2*h): table[n-2*h][h] for h in range(n//2+1)})
        if n <= 7:
            assert raw.total() == [1, 1, 2, 3, 6, 13, 29, 72][n]
    print('Direct local avoidance agrees by ascent count through length 11.')
    branching(table, 40, 80)
    for n in (60, 120, 240):
        diagnostic(table, n)
