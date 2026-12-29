"""Newton certificates from lattice-point counts in Clarke's Example 5.6."""
from math import comb


def ordinary(k):
    return sum(comb(k+6-i,6) for i in (0,1,3,4))


def fixed(k):
    return sum(comb((k-i)//2+3,3) for i in (0,2,3,5) if (k-i)%2==0)


def multiplicities(m):
    a=[sum((-1)**i*comb(7,i)*ordinary(m*(k-i)) for i in range(k+1))
       for k in range(7)]
    # (1-t)^4 (1+t)^3 = (1-t) (1-t^2)^3
    b=[sum((-1)**(i+j)*comb(3,i)*fixed(m*(k-2*i-j))
           for i in range(4) for j in range(2) if 2*i+j<=k)
       for k in range(7)]
    assert all((u-v)%2==0 for u,v in zip(a,b))
    return [[(u+e*v)//2 for u,v in zip(a,b)] for e in (1,-1)]


def newton(vals):
    row=[]
    while vals:
        row.append(vals[0])
        vals=[b-a for a,b in zip(vals,vals[1:])]
    return row


if __name__=='__main__':
    assert multiplicities(1)==[[1,0,1,0,1,0,0],[0,1,-1,1,0,0,0]]
    table=[multiplicities(3+2*i) for i in range(101)]
    for e,name in enumerate(("trivial","sign")):
        for k in range(7):
            vals=[v[e][k] for v in table]
            row=newton(vals[:7])
            assert min(row)>=0
            assert all(sum(comb(i,j)*c for j,c in enumerate(row))==v
                       for i,v in enumerate(vals))
            print(name,k,*row)
