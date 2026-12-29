"""Count parking histories for a prescribed multiset. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial
import sys


def candidates(S, targets, distances, forbidden):
    """Assign one origin per target. Do not label copies of equal distances."""
    remaining = Counter(distances)
    origins = []
    spots = set(S) - set(forbidden)

    def choose(i):
        if i == len(targets):
            yield tuple(origins)
            return
        j = targets[i]
        for d in remaining:
            if remaining[d] == 0:
                continue
            for p in (j-d, j+d):
                if p in spots:
                    origins.append(p)
                    remaining[d] -= 1
                    yield from choose(i+1)
                    remaining[d] += 1
                    origins.pop()
    yield from choose(0)


def mono_weight(S, targets, origins):
    # Uniform random order of newly filled spots. Earlier requirements
    # are nested, and the target must be last in each required set.
    seen = set()
    denominator = 1
    for j, p in zip(targets, origins):
        if j in seen:
            return 0
        seen.add(p)
        denominator *= j + sum(i > j for i in seen)
    return factorial(len(S))//denominator


def replace(row, i, value):
    return row[:i]+(value,)+row[i+1:]


def bump_weight(S, targets, origins):
    # Mark never-requested destinations and repeated preferences. Every
    # intervening gap contains only singly requested spots.
    counts = Counter(origins)
    holes = dict(zip(targets,origins))
    marks = sorted(set(holes) | set(counts))
    gaps = [0]*(len(marks)+1)
    idx = 0
    for j in S:
        if idx < len(marks) and marks[idx] == j:
            idx += 1
        else:
            gaps[idx] += 1
    required = tuple(holes.get(p,0) for p in marks)
    demand = tuple(1+counts[p] if p in counts else 0 for p in marks)

    def relocate(token, empty, queues, held, left):
        # A forwarded car always goes to the leftmost vacancy.
        for i in range(len(empty)):
            if empty[i]:
                return visit(replace(empty,i,empty[i]-1),
                             replace(queues,i,queues[i]+(token,)), held, left)
            if i < len(held) and held[i] == 0:
                if required[i] and required[i] != token:
                    return 0
                return visit(empty,queues,replace(held,i,token),left)
        raise AssertionError('Relocation on a full street')

    @lru_cache(None)
    def visit(empty, queues, held, left):
        # Singletons that were requested already are inert. The empty
        # singletons in a gap all follow the unrequested occupied ones.
        if not any(empty) and not any(queues) and not any(left):
            assert all(v == (required[i] or marks[i]) for i,v in enumerate(held))
            return 1
        total = 0
        for i, k in enumerate(empty):
            if k:
                total += k*visit(replace(empty,i,k-1),queues,held,left)
            q = queues[i]
            for j, label in enumerate(q):
                remaining = replace(queues,i,q[:j]+q[j+1:])
                total += relocate(label,empty,remaining,held,left)
        for i, k in enumerate(left):
            if k:
                nxt = replace(left,i,k-1)
                updated = replace(held,i,marks[i])
                if held[i]:
                    total += relocate(held[i],empty,queues,updated,nxt)
                else:
                    total += visit(empty,queues,updated,nxt)
        return total

    result = visit(tuple(gaps), ((),)*len(gaps), (0,)*len(marks), demand)
    visit.cache_clear()
    return result


def counts(n, m, Y):
    if not 1 <= n <= m or any(d <= 0 for d in Y):
        raise ValueError('Use 1 <= cars <= spots and positive distances.')
    if len(Y) >= n:
        return 0,0
    M = B = 0
    for S in combinations(range(1,m+1),n):
        h = next((i for i,x in enumerate(S) if x != i+1),n)
        for targets in combinations(range(1,h+1), len(Y)):
            for origins in candidates(S,targets,Y,()):
                M += mono_weight(S,targets,origins)
                if set(origins).isdisjoint(targets):
                    w = bump_weight(S,targets,origins)
                    k = len(set(origins))
                    assert w*factorial(k+len(Y)) >= factorial(n)*factorial(k)
                    B += w
    return M, B


def pair_count(n, a, b):
    # Theorem 1.16 of Clifton, Harris and Khaqan, in terms of
    # a = n - the larger distance and b = n - the smaller one.
    if a == b:
        return factorial(n)*(3*a*a-11*a+4*min(n,2*a))//12
    return factorial(n)*(3*a*b-8*a-4*b+4*min(n,a+b))//6


def score(n, a):
    return sum(Fraction(1,n-i)+Fraction(1,i+2) for i in range(a))


def pairs():
    assert 2*sum(Fraction(1,j) for j in range(2,14)) < 6-Fraction(4,3)
    for b in range(2,12):
        for a in range(1,b+1):
            upper = (score(13,a)*score(13,b)-Fraction(1,4))/(1+(a==b))
            assert upper < Fraction(pair_count(13,a,b),factorial(13))

    exceptions, ties = [], []
    for n in range(2,13):
        S = tuple(range(1,n+1))
        for a,b in combinations_with_replacement(range(1,n),2):
            x,y = n-a,n-b
            M = sum(mono_weight(S,T,p) for T in combinations(S,2)
                    for p in candidates(S,T,(x,y),()))
            B = pair_count(n,a,b)
            if a == b == 1:
                assert M == B == 0
            elif M >= B:
                (exceptions if M>B else ties).append((n,x,y,M,B))
    assert [(n,x,y) for n,x,y,_,_ in exceptions] == [
        (3,2,1),(3,1,1),(4,3,2),(4,3,1),(4,2,1),(4,1,1),(5,4,3),(5,2,1),(6,5,4)]
    assert ties == [(7,6,5,1680,1680)]
    print('Strict reversals',exceptions)
    print('Positive ties',ties)


def direct(n,m):
    tables = Counter(),Counter()
    for prefs in product(range(m),repeat=n):
        M, B = [-1]*m, [-1]*m
        for car,p in enumerate(prefs):
            M[p if M[p]<0 else M.index(-1)] = car
            if B[p]>=0:
                B[B.index(-1)] = B[p]
            B[p] = car
        for table,park in zip(tables,(M,B)):
            Y = tuple(sorted(abs(j-prefs[i]) for j,i in enumerate(park)
                             if i >= 0 and j != prefs[i]))
            table[Y] += 1
    checked = 0
    for d in range(n):
        for Y in combinations_with_replacement(range(1,m),d):
            expected = tuple(t[Y] for t in tables)
            got = counts(n,m,Y)
            assert got == expected, (n,m,Y,got,expected)
            checked += 1
            if m==n and d==2:
                assert got[1] == pair_count(n,n-Y[1],n-Y[0])
    return checked


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    if sys.argv[1:] == ['--pairs']:
        for n in range(2,13):
            for x in range(1,n):
                for y in range(1,x+1):
                    assert counts(n,n,[x,y])[1] == pair_count(n,n-x,n-y)
        print('All 286 full-street pairs through twelve match Theorem 1.16.')
    elif len(sys.argv) > 1:
        n,m,*Y = map(int,sys.argv[1:])
        print('Monopoly and backgammon', counts(n,m,Y))
    else:
        pairs()
        print('All distributions through 6 spots',sum(direct(n,m)
              for m in range(1,7) for n in range(1,m+1)), 'multisets checked.')
        assert counts(7,7,[5,6]) == (1680,1680)
        print('n=8, distances 1,2,3',counts(8,8,[1,2,3]))
