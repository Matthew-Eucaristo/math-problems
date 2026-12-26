"""Finite certificates for the binary extremal lengths, with no external packages."""
from functools import cache

SMALL = [None, ('', '0'), ('0', '010011'), ('011', '01011001011'),
         ('001101', '001011000100101100'), ('11010011', '010110010110010001110100')]


def witness(n):
    if n < 1:
        raise ValueError('positive n required')
    if n <= 5:
        return SMALL[n]
    t = n//2-3
    if n % 2:
        x = '001101'*(t+1)+'001110100'
        p = '0110'
        z = '101100'*(t+2)+'01011'
    else:
        x = '1101000'+'110100'*t+'11101'
        p = '00'
        z = '10001011'+'100101'*t+'10001011'
    return x, p+x[::-1]+z


def direct(w):
    """Exact lengths with no cap on the final palindrome."""
    d = [0]
    for j in range(1, len(w)+1):
        d.append(1+min(d[i] for i in range(j) if w[i:j] == w[i:j][::-1]))
    return d


def bound(length):
    if length == 0:
        return 0
    return 5 if length == 11 else length//6+(length+4)//6+1


def signature(w):
    # Last six letters suffice to detect a new 6- or 7-letter palindrome.
    for length in [6, 7]:
        assert all(w[i:i+length] != w[i:i+length][::-1] for i in range(len(w)-length+1))
    d = direct(w)
    return (w[-6:], tuple(y-d[-1] for y in d[-5:]), max(d)-d[-1]), d[-1]


def pump(prefix, block):
    u, x = signature(prefix)
    v, y = signature(prefix+block)
    assert u == v and y == x+2


def family():
    u, v, h = '001011', '100101', '101100'
    a, c, e = '0010111', '000101110001011', '10001011'
    # Build one stable copy at t=5 and check each insertion point.
    pump(a+u*5, u)
    pump(a+u*5+c+v*5, v)
    pump(e+v*5, v)
    pump('0110001011100'+h*13, h)
    pump(h*7, h)
    for t in range(6):
        for n in [6+2*t, 7+2*t]:
            x,y = witness(n)
            if n % 2:
                z = h*(t+2)+'01011'
                assert y == '0110001011100'+h*(2*t+3)+'01011'
            else:
                z = e+v*t+e
                assert y == a+u*t+c+v*t+e
            assert signature(y)[1] == 2*n-1
            sig, cost = signature(z)
            assert cost+sig[-1] <= n-1
            assert bound(3*n-6+(n % 2)) <= n-1
    print('Five repeat transitions and both templates at parameters 0 through 5 verified.')


# Main finite-state proof. The vector contains costs in oldest-to-newest order.
def below(u,v):
    return all(a <= b for a,b in zip(u,v,strict=True))


def advance(table):
    out = {}
    for w, vectors in table.items():
        for c in '01':
            s = w+c
            lengths = [k for k in range(1,len(s)+1) if s[-k:] == s[-k:][::-1]]
            bucket = out.setdefault(s[-7:], set())
            for d in vectors:
                cost = 1+min(d[-k] for k in lengths)
                v = (d+(cost,))[-8:]
                if any(below(v,u) for u in bucket):
                    continue
                bucket.difference_update([u for u in bucket if below(u,v)])
                bucket.add(v)
    return out


def shift(table):
    return {w:{tuple(y+2 for y in v) for v in rows} for w,rows in table.items()}


def levels(seed,length):
    tables = [seed]
    for _ in range(length):
        tables.append(advance(tables[-1]))
    return tables


def maximum(table):
    return max(v[-1] for rows in table.values() for v in rows)


def main_bound():
    rows = levels({'': {(0,)}},29)
    assert rows[29] == shift(rows[23])
    assert [maximum(row) for row in rows] == [bound(i) for i in range(30)]
    seeds = {}
    for i in (14,20,26):
        for w,vectors in rows[i].items():
            for v in vectors:
                if v[-1] == bound(i):
                    seeds.setdefault(w,set()).add(tuple(x-v[-1] for x in v))
    assert seeds == {w:{(-3,-3,-2,-2,-2,-1,-1,0)}
                     for w in ('0001011','1110100','0110100','1001011')}
    later = levels(seeds,30)
    assert later[30] == shift(later[24])
    assert [maximum(later[i]) for i in range(6,31,6)] == [1,3,5,7,9]
    print('Whole tables repeat at 23 -> 29 and 24 -> 30 with shift two.')


# Independent proof of the upper bounds. Keep all normalized states, without
# coordinatewise pruning, and compute an invariant rather than exact periodicity.
@cache
def step(tail,values,bit):
    # Newest cost first. Test palindromes using pairs of letters.
    t = (bit,)+tail
    delta = 1+min(v for j,v in enumerate(values)
                  if all(t[i] == t[j-i] for i in range((j+1)//2)))
    return (t[:7], (0,)+tuple(v-delta for v in values[:7])), delta


def extend(labels, length):
    for _ in range(length):
        nxt = {}
        for (tail,values),cost in labels.items():
            for bit in range(2):
                key,delta = step(tail,values,bit)
                if key not in nxt or nxt[key] < cost+delta:
                    nxt[key] = cost+delta
        labels = nxt
    return labels


def envelope(labels):
    for _ in range(10):
        grown = extend(labels,6)
        added = {k:x-2 for k,x in grown.items() if k not in labels or labels[k] < x-2}
        if not added:
            return labels
        labels.update(added)
    raise AssertionError('No closure')


def cross_check():
    d = {((),(0,)):0}
    for i in range(14):
        assert max(d.values()) == bound(i)
        d = extend(d,1)
    first = envelope({k:v-6 for k,v in d.items()})
    for i in range(6):
        assert max(extend(first,i).values()) == bound(14+i)-6
    top = {k:0 for k,v in first.items() if v == 0}
    assert len(top) == 4
    second = envelope({k:v-2 for k,v in extend(top,6).items()})
    assert len(first) == len(second) == 8346 and max(second.values()) == -1
    print('Independent closed upper bounds with 8,346 states each verified.')


def expensive(length,need):
    # Every completion has cost at most prefix cost + bound(remaining).
    def visit(w,d):
        left = length-len(w)
        if d[-1]+bound(left) < need:
            return
        if not left:
            yield w
            return
        for bit in '01':
            t = w+bit
            value = 1+min(d[i] for i in range(len(t)) if t[i:] == t[i:][::-1])
            yield from visit(t,d+(value,))
    return list(visit('',(0,)))


def exceptions():
    for n,r,s,counts in [(3,2,11,(2,4)), (6,11,30,(4,50))]:
        xs,ys = expensive(r,n-1), expensive(s,2*n-1)
        assert (len(xs),len(ys)) == counts
        assert all(max(direct(x+y)) > n for x in xs for y in ys)
        print('n =',n,'excluded',len(xs)*len(ys),'candidate concatenations.')


def regression():
    for n in range(1,61):
        x,y = witness(n)
        assert len(x+y) == ([0,1,7,14,24,32][n] if n <= 5 else 9*n-12)
        # Maintain all palindromic suffix starts by extending shorter ones.
        for w,part in [(x+y,False),(y,True)]:
            d,starts = [0],[]
            for j,c in enumerate(w):
                starts = [j]+[i-1 for i in starts+[j] if i and w[i-1] == c]
                d.append(1+min(d[i] for i in starts))
            if part:
                assert d[-1] == 2*n-1
            else:
                assert max(d) == n
            if n <= 10:
                assert d == direct(w)
    print('Witnesses checked independently through n=60.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    family()
    main_bound()
    cross_check()
    exceptions()
    regression()
