"""Start with the eight original vertices, then extract every m-th coefficient."""
from itertools import product


def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in A[1:]])
               for i,a in enumerate(A[0]) if a)


def numerator(rays,strict=None):
    # Choose [0,1) on each ray, or (0,1] at a removed facet.
    index=abs(det(rays))
    assert index in (2,4)
    counts=[0]*8
    for residues in product(range(index),repeat=len(rays)):
        if strict is not None and residues[strict]==0:
            residues=residues[:strict]+(index,)+residues[strict+1:]
        coords=[sum(a*b for a,b in zip(residues,col)) for col in zip(*rays)]
        if all(x%index==0 for x in coords):
            counts[coords[-1]//index]+=1
    assert sum(counts)==index
    return counts


def geometric(f,m,sgn):
    out=[]
    for k in range(len(f)+m-1):
        x=sgn*out[-1] if out else 0
        if k<len(f):
            x+=f[k]
        if k>=m:
            x-=sgn**m*f[k-m]
        out.append(x)
    return out


def extract(f,m,q):
    for j in range(7):
        f=geometric(f,m,-1 if j<q else 1)
    return f[::m][:7]


def differences(values):
    from math import comb
    return [sum((-1)**(j-i)*comb(j,i)*values[i] for i in range(j+1)) for j in range(7)]


if __name__=='__main__':
    orbit=[(1,0,0,0,0,0),(0,0,1,0,0,0),(0,1,0,1,1,0),(0,0,1,1,1,0)]
    V=[y+(1,) for x in orbit for y in (x,x[3:]+x[:3])]
    assert all(a+b==c+d for a,b,c,d in zip(V[0],V[4],V[1],V[5]))
    first=numerator(V[1:])
    second=numerator(V[:4]+V[5:],strict=0)
    h=[x+y for x,y in zip(first,second)]
    H=numerator([tuple(x[i]+x[i+3] for i in range(3))+(2,) for x in orbit])
    trace=[]
    for c in H:
        trace.append(c-(trace[-1] if trace else 0))
    assert h==[1,1,0,1,1,0,0,0] and H==[1,0,1,1,0,1,0,0]
    assert trace==[1,-1,2,-1,1,0,0,0]
    rows=[]
    for m in range(3,204,2):
        a,b=extract(h,m,0),extract(trace,m,3)
        assert all(u>=abs(v) and (u-v)%2==0 for u,v in zip(a,b))
        rows.append([(u+e*v)//2 for e in (1,-1) for u,v in zip(a,b)])
    for k,col in enumerate(zip(*rows)):
        diff=differences(col)
        assert min(diff)>=0
        print(("trivial","sign")[k//7],k%7,*diff)
