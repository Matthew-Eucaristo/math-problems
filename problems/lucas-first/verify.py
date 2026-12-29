"""Exact integer test by generating rows, without using a membership test."""
from math import isqrt


def table(c,limit):
    # x**i = P_i*x+P_{i-1}
    p = [0,1]
    for _ in range(limit):
        p.append(c*p[-1]+p[-2])
    return p


def entry(k,c,a,b):
    # floor(k*(a*x+b)), k,a>0
    return (k*(a*c+2*b)+isqrt((c*c+4)*(k*a)**2))//2


def first(c,v,p):
    i = 4*v-5
    return c*p[i]+2*p[i-1]


def count(c,bound,p):
    hits = bytearray(bound+1)
    for i in range(1,len(p)):
        a,b = p[i],p[i-1]
        k = 1
        while True:
            n = entry(k,c,a,b)
            if n>bound:
                break
            hits[n] += 1
            k += 1
        if k == 1:
            return hits
    raise AssertionError("Generate more terms")


if __name__ == '__main__':
    bound = 2_000_000
    tests = 0
    for c in range(1,13):
        p = table(c,64)
        hits = count(c,bound,p)
        record = 1
        found = []
        for n,w in enumerate(hits):
            if w>record:
                assert w==record+1 and n==first(c,w,p)
                record = w
                tests += 1
                found.append(n)
        assert first(c,record+1,p)>bound
        print(c, found)
    print(tests, "record thresholds through", bound)
