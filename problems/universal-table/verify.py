"""Two fixed multiplication tables, with coefficients checked by expansion. SymPy 1.14."""
from itertools import product
from random import Random

from sympy import Matrix, eye


def omitted(n, k, short, i, j):
    # All indices are zero-based. The binary operation never reads a coefficient.
    if short:
        assert k == 1 and n >= 6
        if i == j == 0:
            return {1, 2}
        if i == 0:
            return {3 if j == 1 else 1}
        if j == 0:
            return {3 if i == 1 else 4 if i == 2 else 2}
        return set()
    assert n >= 8*k
    skip = set()
    if i < k:
        skip.add(3*k+i if j < 3*k else 0)
    if j < k:
        skip.add(4*k+j if i < 3*k else 0)
    return skip


def check(n, k, short, law):
    blocks = [[(i,t) for t in range(n-int(i < k))] for i in range(n)]
    symbols = sum(blocks, [])
    assert len(symbols) == n*n-k
    entries = 0
    for i, j in product(range(n), repeat=2):
        skip = omitted(n,k,short,i,j)
        targets = [s for s in symbols if s[0] not in skip]
        slots = list(product(blocks[i], blocks[j]))
        assert len(targets) <= len(slots)
        # The host multiplication and scalars for each ordered pair of symbols.
        table = dict(zip(slots, targets+[symbols[0]]*(len(slots)-len(targets))))
        scalars = {slot: law[i,j][table[slot][0]] if p < len(targets) else 0
                   for p,slot in enumerate(slots)}
        # Multiply the two sums and compare with the sum of scaled images.
        result = dict.fromkeys(symbols,0)
        for left in blocks[i]:
            for right in blocks[j]:
                result[table[left,right]] += scalars[left,right]
                entries += 1
        assert result == {s: law[i,j][s[0]] for s in symbols}
    assert entries == len(symbols)**2
    return entries


def dense(n, k):
    rng = Random(n)
    I = eye(n)
    # Coordinates of the product in the original basis.
    vectors = {(i,j): Matrix([rng.choice([-3,-2,-1,1,2,3]) for _ in range(n)])
               for i,j in product(range(n),repeat=2)}
    left = [Matrix.hstack(*(vectors[i,j] for j in range(n))) for i in range(n)]
    right = [Matrix.hstack(*(vectors[j,i] for j in range(n))) for i in range(n)]
    ops = left[:k] + right[:k]
    alpha = I[0,:]
    H = Matrix.vstack(alpha, *(alpha*op for op in ops)).nullspace()
    S = I[:,:k]
    cols = Matrix.hstack(S,*H,*I.columnspace()).rref()[1]
    selected = [H[j-k] for j in cols if k <= j < k+len(H)]
    P = Matrix.hstack(*selected[:n-3*k])
    assert P.cols == n-3*k
    idx = Matrix.hstack(P,S,I).rref()[1]
    W = Matrix.hstack(S,*(I[:,j-P.cols-k] for j in idx if j>=P.cols+k))
    assert W.cols == 3*k
    rows = []
    for op in ops:
        space = Matrix.hstack(W,op*W).T.nullspace()
        rows.append(next(b.T for b in space if
                         Matrix.vstack(*rows,b.T).rank() > len(rows)))
    partial = Matrix.vstack(*rows)*P
    assert partial.rank()==2*k
    extend = Matrix.vstack(partial,eye(P.cols))
    dual = extend[list(extend.T.rref()[1]),:]
    basis = Matrix.hstack(W,P*dual.inv())
    inv = basis.inv()
    assert inv[0,:] == alpha and inv[3*k:5*k,:] == Matrix.vstack(*rows)
    law = {}
    for i in range(n):
        op = sum((basis[j,i]*left[j] for j in range(n)),Matrix.zeros(n))
        full = inv*op*basis
        for j in range(n):
            law[i,j] = list(full[:,j])
    return law


if __name__ == '__main__':
    count = 0
    for n,k,short in [(6,1,True),(7,1,True),(8,1,False),(9,1,False),
                      (16,2,False),(19,2,False),(24,3,False)]:
        law = {(i,j): [0 if h in omitted(n,k,short,i,j) else 1+h+n*(i+n*j)
                        for h in range(n)] for i,j in product(range(n),repeat=2)}
        count += check(n,k,short,law)
    # Both quotient maps have just the same left eigenline. The second
    # coordinate is a generalized eigenfunctional for right multiplication.
    for n in (6,7):
        J = eye(n-1)
        for i in range(1,n-1):
            J[i,i-1] = 1
        law = {(i,j): [1]+[int(i+j == h) for h in range(1,n)]
               for i,j in product(range(n),repeat=2)}
        for j in range(1,n):
            law[0,j] = [2]+list(J[:,j-1])
            law[j,0] = [3]+list((J+eye(n-1))[:,j-1])
        count += check(n,1,True,law)
    for n,k in [(8,1),(9,1),(16,2)]:
        count += check(n,k,False,dense(n,k))
    print('Seven routing tests with two Jordan examples and three dense basis changes passed,',count,'ordered slots')
