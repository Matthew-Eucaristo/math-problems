"""Directly reduce the homogeneous quotient of the reflected square over Q."""
from fractions import Fraction
from itertools import product


def monomials(d):
    return [a for a in product(range(d+1),repeat=4) if sum(a)==d]


def eliminate(vectors):
    basis={}
    for row in vectors:
        row=list(map(Fraction,row))
        for pivot,b in sorted(basis.items()):
            if row[pivot]:
                row=[x-row[pivot]*y for x,y in zip(row,b)]
        if any(row):
            j=next(i for i,x in enumerate(row) if x)
            basis[j]=[x/row[j] for x in row]
    return basis


def test(d):
    mon=monomials(d)
    relations=[]
    # AD-BC, A+B, C-D and the sum of the four squares.
    for f in [[(1,'AD'),(-1,'BC')],[(1,'A'),(1,'B')],[(1,'C'),(-1,'D')],
              [(1,'AA'),(1,'BB'),(1,'CC'),(1,'DD')]]:
        for m in monomials(d-len(f[0][1])):
            v=[0]*len(mon)
            for c,word in f:
                a=tuple(t+word.count(letter) for t,letter in zip(m,'ABCD'))
                v[mon.index(a)]+=c
            relations.append(v)
    basis=eliminate(relations)
    tr=0
    for i,(a,b,c,d0) in enumerate(mon):
        if i in basis:
            continue
        v=[0]*len(mon)
        v[mon.index((b,a,d0,c))]=1
        for j,row in sorted(basis.items()):
            v=[x-v[j]*y for x,y in zip(v,row)]
        tr+=v[i]
    return len(mon)-len(basis),tr


if __name__=='__main__':
    values=[test(d) for d in range(6)]
    assert values==[(1,1),(2,0),(1,1),(0,0),(0,0),(0,0)]
    print("Dimension and trace:",[(a,int(b)) for a,b in values])
