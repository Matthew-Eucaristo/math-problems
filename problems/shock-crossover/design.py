"""Print one optimal edge list. Standard Python. See README for the shock model."""
import argparse
from fractions import Fraction
from itertools import combinations, product
from decimal import Decimal, localcontext


def base(k):
    if k == 3:
        return list(combinations(range(4), 2))
    return list(product(range(3), range(3, 6)))


def wheel():
    return [(0, j) for j in range(1, 5)] + [(1,2), (2,3), (3,4), (4,1)]


def path_replacement(n, v, edges, chosen):
    path = [chosen[0], *range(v,n), chosen[1]]
    return [e for e in edges if e != chosen] + list(zip(path,path[1:]))


def select(n, k, p):
    """Return a name, the edges, the polynomial in (1-p)/p and the exponent of p."""
    if k not in (3,4) or n < k+1 or not 0 < p < 1:
        raise ValueError('Require 0 < p < 1 and either k=3 with n>=4 or k=4 with n>=5')
    if k == 3:
        E = base(3)
        a = (1,12,24,4) if n==4 else (1,12,20,2)
        return 'K4 family',path_replacement(n,4,E,E[0]),a,n+8
    if n == 5:
        return 'wheel',wheel(),(1,18,106,136,53,8),18
    if n == 6:
        return 'K3,3',base(4),(1,18,90,72,9),18
    y = (1-p)/p
    if 1+2*y+23*y**2+17*y**3-y**4 >= 0:
        E = base(4)
        return 'subdivided K3,3',path_replacement(n,6,E,E[0]),(1,18,86,56,5),n+12
    return 'wheel with longer rim',path_replacement(n,5,wheel(),(1,2)),(1,18,102,119,44,6),n+13


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('vertices',type=int)
    parser.add_argument('edges',type=int)
    parser.add_argument('p',type=Fraction,help='per-shock silence probability, e.g. 0.05 or 1/20')
    args = parser.parse_args()
    p = args.p
    n = args.vertices
    try:
        name,E,a,N = select(n,args.edges-n+1,p)
    except ValueError as error:
        parser.error(str(error))
    y = (1-p)/p
    factor = sum(c*y**i for i,c in enumerate(a))
    with localcontext() as ctx:
        ctx.prec = 20
        reliability = (Decimal(p.numerator)/p.denominator)**N*factor.numerator/factor.denominator
    print(name)
    print('Connection probability (approx.)',format(reliability,'.12g'))
    print('Exact expression','('+str(p)+')^'+str(N),'times',factor)
    print('Edges on vertices 0 through',n-1)
    for a,b in E:
        print(a,b)


if __name__=='__main__':
    main()
