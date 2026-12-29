"""Symbolic elimination for the proposed counterexample. Requires SymPy."""
from itertools import product, permutations
from sympy import Matrix, QQ, groebner, rem, symbols

x,y,w = symbols('x y w')
phi = w*w+w+1


def mul(i,j):
    if i < 3 and j < 3:
        return (i+j) % 3
    if i == 3:
        return 1 if j == 3 else (1-j) % 3
    return -i % 3


def project(a,b):
    values = [0]*4
    for i,j in product(range(4), repeat=2):
        values[mul(i,j)] += a[i]*b[j]
    assert sum(values) == 0
    return Matrix([rem(sum(values[i]*w**(r*i) for i in range(3)),phi,w)
                   for r in (1,2)])


def check():
    e = Matrix([1,1,1,0])/3
    a,b,c,z = [Matrix.eye(4)[:,i]-e for i in range(4)]
    for i,u in enumerate((a,b,c)):
        assert project(z,u) == Matrix([rem(w**((1-i)%3),phi,w),rem(w**((i-1)%3),phi,w)])
        assert project(u,z) == Matrix([rem(w**(-i%3),phi,w),rem(w**i,phi,w)])
    assert project(z,z) == Matrix([w,-1-w])
    for i,j in product(range(3), repeat=2):
        assert project((a,b,c)[i],(a,b,c)[j]) == Matrix(
            [rem(w**((i+j)%3),phi,w),rem(w**((-i-j)%3),phi,w)])
    line = [Matrix(p) for p in [(1,0),(0,1),(1,1),(1,-1)]]
    for i,j in [(0,1),(2,0),(2,1),(2,3)]:
        basis = Matrix.hstack(line[i],line[j])
        outputs = [Matrix([w+(w+1)*y+x*x, w*w+(w*w+1)*x+y*y])]
        for u,v in (line[i],line[j]):
            outputs.extend([Matrix([x*u+w*v,y*v+w*w*u]),Matrix([x*u+v,y*v+u])])
        equations = [phi]
        for vector in outputs:
            r,s = basis.inv()*vector
            equations.append(r*s)
        assert list(groebner(equations,x,y,w,domain=QQ)) == [1]
    latin = {t for t in product(permutations(range(3)),repeat=3)
             if all(len(set(col)) == 3 for col in zip(*t))}
    assert latin == {tuple(tuple((u*i+v*j+d)%3 for j in range(3)) for i in range(3))
                     for u,v,d in product((1,2),(1,2),range(3))}
    print('Four unit ideals, Fourier coordinates and', len(latin), 'Latin tables checked.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    check()
