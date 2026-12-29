"""Line arrangements, their sign patterns and the graph lift. Python 3.10+."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product, count
from math import comb, isqrt
import sys


# Number of independent bits and two line counts for the finite exceptions.
EXTRA = {
    8:(1,11,8), 10:(1,12,13), 12:(1,11,20), 14:(1,6,31),
    16:(2,28,14), 18:(2,30,18), 22:(2,32,28), 26:(2,29,43),
    36:(3,67,34), 40:(3,70,43)
}


def parameters(q):
    if q < 6 or q%2:
        raise ValueError('Use an even alphabet of size at least 6.')
    t = 2*(q-1)
    for b in range(1,t):
        a = t-1-b
        loss = t+a*b+comb(b,2)-q*q//2
        if loss >= 0:
            break
    if loss <= min(a,comb(b,2)):
        assert q not in EXTRA
        return 2,0,a,b,loss
    h,a,b = EXTRA[q]
    loss = 1+a+b+a*b+comb(b,2)-q**3//(2**(h+1))
    assert 0 <= loss <= min(a,comb(b,2))
    return 3,h,a,b,loss


def primes(n):
    p = []
    for a in count(2):
        if all(a%u for u in p if u <= isqrt(a)):
            p.append(a)
            if len(p) == n:
                return p


def patterns(a,b,loss):
    """Sweep y, sampling all horizontal strips in the original affine plane."""
    slopes = primes(b)
    levels = sorted(-p*q for p,q in combinations(slopes,2))
    assert len(set(levels)) == comb(b,2)
    horiz = levels[:loss]+list(range(1,a-loss+1))
    boundary = sorted(set(levels+horiz))
    samples = [Fraction(boundary[0]-1), Fraction(boundary[-1]+1)]
    samples += [Fraction(x+y,2) for x,y in zip(boundary,boundary[1:])]
    t = a+b+1
    positive = set()
    for y in samples:
        # Start to the left of all oblique lines. The first bit is z>0.
        word = 1+sum(1<<i for i,v in enumerate(horiz,1) if y > v)
        word += ((1<<b)-1) << (a+1)
        positive.add(word)
        for i in sorted(range(b),key=lambda i:y/slopes[i]-slopes[i]):
            word ^= 1<<(a+1+i)
            positive.add(word)
    assert len(positive)==t+a*b+comb(b,2)-loss
    return positive | {((1<<t)-1)^w for w in positive}


def isometry(S,t):
    assert all(sum((x>>i)&1 for x in S)*2==len(S) for i in range(t))
    adj = {x:[x^(1<<i) for i in range(t) if x^(1<<i) in S] for x in S}
    # A greedy step toward any other word exists iff x is unique on the
    # coordinates it can flip. Intersect bit sets of matching words.
    rows = sorted(S)
    mask = (1<<len(rows))-1
    ones = [sum(1<<j for j,x in enumerate(rows) if (x>>i)&1) for i in range(t)]
    for j,x in enumerate(rows):
        candidates = mask
        for v in adj[x]:
            i = (x^v).bit_length()-1
            candidates &= ones[i] if (x>>i)&1 else ~ones[i]
        assert candidates == (1<<j)
        if len(S) > 900:
            continue
        dist = bfs(x,adj)
        assert len(dist) == len(S)
        assert all(d == (x^y).bit_count() for y,d in dist.items())
    return sorted(Counter(map(len,adj.values())).items())


def bfs(x,adj):
    dist = {x:0}
    queue = deque([x])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u]+1
                queue.append(v)
    return dist


def lift(t,q,S):
    """Build small graphs from the actual adjacency definition."""
    m = q//2
    V = [x for x in product(range(-q,q),repeat=t)
         if sum(int((u%q)>=m)<<i for i,u in enumerate(x)) in S]
    assert len(V)==len(S)*q**t
    adj = {x:[] for x in V}
    for x,y in combinations(V,2):
        change = [i for i in range(t) if x[i]!=y[i]]
        if len(change)==1 and x[change[0]]%q != y[change[0]]%q:
            adj[x].append(y)
            adj[y].append(x)
    Z = [[(1 if u>=0 else -1)*int(u%q==a) for u in x for a in range(q)] for x in V]
    cols = list(zip(*Z))
    def dot(v,w):
        return sum(x*y for x,y in zip(v,w))
    assert not any(map(sum,cols))
    for i,col in enumerate(cols):
        for j,row in enumerate(cols):
            assert dot(col,row) == (i==j)*len(V)//q
    for i,x in enumerate(V):
        dist = bfs(x,adj)
        assert all(dist[y] == t-dot(Z[i],Z[j]) for j,y in enumerate(V))
    if len(S) < (1<<t):
        assert {len(set(adj[x]) & set(adj[y])) for x in V for y in adj[x]} == {q-4,2*q-4}
    print('Checked signed-label graph',t,q,len(S),len(V))


def check(q,full=False):
    r,h,a,b,loss = parameters(q)
    t = (q-1)*r
    assert t == a+b+1+h
    assert q**r == (1<<(h+1))*(a+b+1+a*b+comb(b,2)-loss)
    assert q*r*(q-1)==q*t and q**(q*r) == q**r * q**t
    assert 0 <= loss <= min(a,comb(b,2)) and q**r < (1<<t)
    R = a+b+1+a*b+comb(b,2)-loss
    assert q == 6 or 2*(a+1+loss) < R
    if full:
        S = patterns(a,b,loss)
        assert len(S)<<h == q**r
        print(f'q={q}  d={r*q}  t={t}  bits={h}  parallel={a}  oblique={b}  crossings={loss}')
        degrees = isometry(S,t-h)
        assert sum(u*v for u,v in degrees) == 4*(len(S)-a-1-loss)
        assert q == 6 or len(degrees)>1
        print('Base degree distribution',degrees)
    return r


def main():
    assert [q for q in range(6,80,2) if check(q)==3] == list(EXTRA)
    assert all(check(q)==2 for q in range(80,2002,2))
    for q in (6,8,10,12,16,20,22,26,36,40,42,44):
        check(q,True)
    lift(1,6,{0,1})
    lift(2,6,{0,1,2,3})
    lift(3,4,{0,1,3,7,6,4})
    print('All parameter, pattern and small graph checks passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    if len(sys.argv)>1:
        check(int(sys.argv[1]),True)
    else:
        main()
