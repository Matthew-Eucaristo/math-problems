from fractions import Fraction
from itertools import combinations


def subsets(q):
    for k in range(1, q+1):
        for s in combinations(range(q), k):
            yield set(s)


def check(q, A):
    R = range(q)
    D = {(a-b) % q for a in A for b in A}
    K = Fraction(len(D), len(A))
    copies = [{(a+h) % q for a in A} for h in R]
    direct = [[int(not copies[f].isdisjoint(copies[h])) for f in R] for h in R]
    assert all(direct[h][f] == int((f-h) % q in D) for h in R for f in R)
    weights = [(f+1)**2 for f in R]
    total = 0
    for H in subsets(q):
        depth = [sum(x in copies[h] for h in H) for x in R]
        m = min(max(d+(x in copies[z]) for x, d in enumerate(depth)) for z in R)
        scores = [[sum(direct[(h+t) % q][f] for h in H) for t in R] for f in R]
        for row in scores:
            assert sum(row) < K*m*q
        weighted = [sum(w*row[t] for w, row in zip(weights, scores)) for t in R]
        assert min(weighted) <= K*m*sum(weights)
        total += 1
    if K > 1:
        low = (K+1)/2
        k = int(low / (len(D)-low*len(A)))+1
        m = k*len(A)+1
        scores = [sum(direct[(h+t) % q][f] for h in range(k*q) for f in R) for t in R]
        assert all(v > low*m*q for v in scores)
    return total, K > 1


if __name__ == "__main__":
    tested = [check(q, A) for q in range(1, 8) for A in subsets(q)]
    print(len(tested), "periodic sets and", sum(x for x,_ in tested), "weighted templates checked")
    print(sum(y for _,y in tested), "strict failures witnessed below the exact ratio")
