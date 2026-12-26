"""Factor-pair matching and independent signed overpartition counts."""
from math import isqrt, comb

def multiply(z,w):
    a,b=z
    x,y=w
    return a*x-2*b*y,a*y+b*x

def factors(n):
    p=3
    while p*p<=n:
        while n%p==0:
            yield p
            n//=p
        p+=2
    if n>1: yield n

def target(n,d):
    u,v=d,n//d
    a,b=1,1
    z=(1,0)
    balanced=True
    fs=list(factors(n))
    odd=sorted(p for p in set(fs) if p%8 in (5,7) and fs.count(p)%2)
    for p in sorted(set(fs)):
        i=j=0
        while u%p==0: i+=1; u//=p
        while v%p==0: j+=1; v//=p
        if p%8 in (5,7):
            if not odd or p==odd[0]:
                a*=p**j
                b*=p**i
                if i!=j: balanced=False
            else:
                a*=p**i
                b*=p**j
            z=multiply(z,(p**i,0))
        else:
            a*=p**i
            b*=p**j
            x,y=next((isqrt(p-2*y*y),y) for y in range(1,isqrt(p//2)+1)
                     if isqrt(p-2*y*y)**2+2*y*y==p)
            for _ in range(i): z=multiply(z,(x,y))
            for _ in range(j): z=multiply(z,(x,-y))
    if not balanced: return min(a,b)
    x,y=map(abs,z)
    assert x*x+2*y*y==n and x*y>0
    return (x,y,y)

def check(n):
    pairs={d:target(n,d) for d in range(1,isqrt(n)+1) if n%d==0}
    fixed=[]
    for d,t in pairs.items():
        assert target(n,n//d)==t
        if isinstance(t,int): assert t!=d and pairs[t]==d, (n,d,t,pairs)
        else: fixed.append(t)
    expected={(isqrt(n-2*y*y),y,y) for y in range(1,isqrt(n//2)+1)
              if isqrt(n-2*y*y)**2+2*y*y==n}
    assert sorted(fixed)==sorted(expected)
    return len(fixed)

# Count directly by largest part. For every smaller missing size take sign -1,
# and for each present size count the two possible overline choices.
def signed(N):
    T=[1]+[0]*N
    ans=T.copy()
    for x in range(1,N+1):
        U=[0]*(N+1)
        for n in range(x,N+1):
            U[n]=U[n-x]+2*T[n-x]
            ans[n]+=U[n]
        T=[a-b for a,b in zip(U,T)]
    return ans

def run():
    t=sum(check(n) for n in range(3,20004,8))
    print('2,501 inputs through 20,003,',t,'matched diagonal triples')
    N=131
    M=signed(N)
    Q=[1]+[0]*N
    for k in range(1,33):
        Q=[sum(Q[n-i]*M[i] for i in range(n+1)) for n in range(N+1)]
        if k%4: continue
        modulus=16*(k&-k)
        for n in range(3,N+1,8):
            r3=sum(1 for a in range(1,isqrt(n)+1)
                   for b in range(1,isqrt(n-a*a)+1)
                   if (c:=isqrt(n-a*a-b*b)) and a*a+b*b+c*c==n)
            assert M[n]%16==8*(check(n)%2)
            assert (k*M[n]+8*comb(k,3)*r3)%modulus==0
            assert Q[n]%modulus==0
    print('136 direct signed checks for k = 4, 8, ..., 32 and N = 3, 11, ..., 131')

if __name__=='__main__':
    run()
