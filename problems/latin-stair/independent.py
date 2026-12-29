"""Exact enumeration using only row lengths and column exclusions."""
from collections import Counter
from functools import lru_cache


def add(state,n):
    """Generate each new row without using the window description."""
    yield from place(state+(0,)*(n-len(state)), (1<<n)-1, ())


def place(left,values,out):
    if not left:
        yield out
        return
    c = left[0]
    available = values & ~c
    while available:
        b = available & -available
        available -= b
        yield from place(left[1:],values ^ b,out+(c|b,))


def count(shape):
    states=Counter({():1})
    for n in shape:
        new=Counter()
        for state,number in states.items():
            for s in add(state,n):
                new[s] += number
        states=new
    return sum(states.values())


def one(shape):
    @lru_cache(None)
    def search(state,index):
        if index==len(shape):
            return ()
        for s in add(state,shape[index]):
            suffix=search(s,index+1)
            if suffix is not None:
                row=tuple((v^(state[j] if j<len(state) else 0)).bit_length()
                          for j,v in enumerate(s))
                return (row,)+suffix
        return None
    ans=search((),0)
    search.cache_clear()
    return ans


if __name__=='__main__':
    for k in range(5,12):
        n=count([3,3]+list(range(4,k+1)))
        assert n==9*4**(k-3)
        print(k,n)
    for shape in ((8,7,5,4,4,4),(8,6,5,5,4,4),(7,6,6,5,4,4),
                  (7,7,6,4,4,2,2),(7,7,5,5,4,2,2),(7,7,6,5,3,3,2)):
        w=one(shape[::-1])
        assert tuple(map(len,w))==shape[::-1]
        for i,row in enumerate(w):
            assert sorted(row)==list(range(1,len(row)+1))
            assert all(all(a!=b for a,b in zip(other,row)) for other in w[:i])
        print(' / '.join(''.join(map(str,row)) for row in w[::-1]))

    # Wide means dominance for every subset of rows. For a fixed rank j and
    # jth largest row, include every smaller row and take the cheapest
    # j-1 larger rows. The worst gap therefore occurs at a suffix.
    from itertools import combinations
    def wide(shape):
        for r in range(1,len(shape)+1):
            a=sorted(shape[:r],reverse=True)
            for j in range(1,r):
                if sum(a[:j])<sum(min(i,j) for i in a):
                    return False
        return True
    total=good=0
    for b in range(1,9):
        for m in range(1,b+2):
            for u in range(b+3):
                for longer in combinations(range(b+1,2*b+3),u):
                    shape=(b,)*m+longer
                    ok=wide(shape)
                    assert ok==(sum(max(0,2*b-i) for i in shape)<=b*b)
                    total += 1
                    good += int(ok)
    print(total,"shapes,",good,"wide")
