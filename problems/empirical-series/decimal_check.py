"""Independent numerical sanity check of the 52 leading digits. No network."""
from decimal import Decimal as D, localcontext
import json
from pathlib import Path


def check(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        # Machin's formula for pi.
        def arc(k):
            x = 1 / D(k)
            return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(precision))
        q = (4*arc(239) - 16*arc(5)).exp()
        products = {"2": D(2), "3": D(3)}
        for k in [1,2,3,4,6,8,12]:
            x = q**k
            y = D(1)
            for j in range(1,precision):
                y *= 1-x**j
            products['P'+str(k)] = y
        rows = json.loads(Path(__file__).with_name('cases.json').read_text())
        for row in rows:
            v = D(1)
            for term in row['product'].split(' * '):
                k, _, exponent = term.partition('^')
                v *= products[k] ** (int(exponent.strip('()')) if exponent else 1)
            delta = v.scaleb(52-row['point']) - D(row['digits'])
            if not 0 < delta < 1:
                raise ValueError(row['id'])
        print('Matched 52 leading digits in',len(rows),'cases at precision',precision)

if __name__ == '__main__':
    check(85)
    check(112)
