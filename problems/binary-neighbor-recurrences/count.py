"""Extract a board count modulo any positive integer. Standard Python 3.10+."""
from argparse import ArgumentParser
from pathlib import Path
import json
import runpy


def coefficient(n, numerator, denominator, modulus):
    """Bostan–Mori coefficient extraction. The denominator has constant term 1."""
    if n < 0 or modulus < 1 or denominator[0] != 1:
        raise ValueError('Require n >= 0, modulus >= 1 and Q(0) = 1')

    def multiply(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    out[i+j] += u*v
        return [x % modulus for x in out]

    p, q = numerator, denominator
    while n and p:
        reflected = [(-v if j % 2 else v) for j, v in enumerate(q)]
        p = multiply(p, reflected)[n % 2::2]
        q = multiply(q, reflected)[::2]
        n //= 2
    return p[0] % modulus if p else 0


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('id', type=str.upper, help='OEIS identifier, e.g. A298090')
    parser.add_argument('length', type=int)
    parser.add_argument('--mod', type=int, default=10**9+7)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    lib = runpy.run_path(str(here/'verify.py'))
    records = lib['records']()
    if args.id not in records:
        parser.error('Choose an OEIS identifier in sources.txt')
    if args.length < 1 or args.mod < 1:
        parser.error('Length and modulus must be positive integers')
    lag = lib['parse'](records[args.id])['lag']
    num = json.loads((here/'results.json').read_text())[args.id]['numerator']
    print(coefficient(args.length, num, [1]+[-c for c in lag], args.mod))


if __name__ == '__main__':
    main()
