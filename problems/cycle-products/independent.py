"""Verify the signed odd-number identity by an inverse pairing formula."""


def triples(g):
    for i in range(1,g+1):
        length=i if i%2 else i-1
        # The odd member of a pair goes in the longer interval.
        first=g+(g%2)
        base,width=(0,first) if i%2 else (first,2*g-first)
        x=g+base+(width+1-length)//2
        y=x+length
        s=1 if i%2==0 else -1
        yield [s*(2*i-1),s*(2*x-1),-s*(2*y-1)]


if __name__=='__main__':
    for g in range(1,1001):
        blocks=list(triples(g))
        assert all(sum(t)==1 for t in blocks)
        assert sorted(abs(v) for t in blocks for v in t)==list(range(1,6*g,2))
    for n in range(3,501):
        remaining=set(range(n))
        lengths=set()
        while remaining:
            x=min(remaining)
            k=0
            while x in remaining:
                remaining.remove(x)
                k+=1
                x=(x+2)%n
            lengths.add(k)
        assert lengths=={n if n%2 else n//2}
    print('Triple partition through 1000 groups. Step-two orbits through 500 vertices.')
