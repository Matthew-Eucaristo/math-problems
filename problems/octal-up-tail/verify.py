"""Compare raw finite short games via the standard recursive order.
No canonical-form simplification or heuristic evaluation is used.
"""
from functools import cache

games = []
@cache
def node(L,R):
    games.append((L,R))
    return len(games)-1

def mk(L=(), R=()):
    return node(tuple(sorted(set(L))), tuple(sorted(set(R))))

@cache
def le(x,y):
    return not any(le(y,l) for l in games[x][0]) and not any(le(r,x) for r in games[y][1])

def eq(x,y):
    return le(x,y) and le(y,x)

@cache
def add(x,y):
    if not x or not y:
        return x+y
    if x>y:
        return add(y,x)
    return mk(*([add(a,y) for a in games[x][i]]+[add(x,a) for a in games[y][i]]
                for i in (0,1)))

@cache
def neg(x):
    return mk([neg(r) for r in games[x][1]], [neg(l) for l in games[x][0]])

Z=mk()
S=mk([Z],[Z])
U=mk([Z],[S])
V=add(U,S)
A=mk([Z],[neg(V)])
B=mk([Z],[A])
C=mk([Z,S],[neg(U)])

@cache
def E(t):
    return add(E(t-1),V) if t else Z

def sequence(code,N):
    g = [Z]
    for h in range(1,N+1):
        both = []
        for digits in code.split(":"):
            opts = []
            for k,d in enumerate(map(int,digits),1):
                if d & 1 and h==k:
                    opts.append(Z)
                if d & 2 and h>k:
                    opts.append(g[h-k])
                if d & 4:
                    for a in range(1,(h-k)//2+1):
                        opts.append(add(g[a],g[h-k-a]))
            both.append(opts)
        g.append(mk(*both))
    return g

def check():
    assert eq(V,mk([S,Z],[Z]))
    assert le(Z,U) and not le(U,Z)
    assert le(Z,E(2)) and not le(E(2),Z)
    assert le(Z,E(3)) and not le(E(3),Z)
    for x in (V,S,C):
        assert not le(Z,x) and not le(x,Z)
    for x in (A,B):
        assert le(Z,x) and not le(x,Z)
    for code,base in (("72:31",[Z,S,neg(U),C]),
                      ("53:31",[Z,S,neg(V),A]),
                      ("55:31",[Z,S,neg(V),A,B])):
        d = len(base)
        heaps = sequence(code,2*d+1)
        for h in range(1,len(heaps)):
            assert eq(heaps[h], base[h] if h<d else E(h-d)), (code,h)
        for k,digit in enumerate(map(int,code.split(":")[0]),1):
            if digit & 4:
                for i in range(1,d):
                    assert not le(E(i+k),heaps[i]),(code,k,i)
        print(f"{code} base through {2*d+1} and exceptional split comparisons checked")

def table(m,n,k,e):
    if k <= -2:
        return "R"
    if k == -1:
        return "N" if e else "R"
    if k == 0:
        return "N" if e else ("L" if m+n else "P")
    if k == 1 and e and not n and m<2:
        return "N"
    return "L"

def sums():
    def sign(x):
        return "NRLP"[int(le(x,Z))+2*int(le(Z,x))]
    Y = add(B,neg(V))
    W = add(U,V)
    assert sign(Y)==sign(W)=="L"
    assert sign(add(A,V))=="N" and sign(add(add(A,A),V))=="L"
    d = Z
    for n in range(3):
        a = d
        for m in range(4):
            for k in range(-3,4):
                g = a
                for _ in range(abs(k)):
                    g = add(g,U if k>0 else neg(U))
                for e in (0,1):
                    assert sign(add(g,S) if e else g)==table(m,n,k,e),(m,n,k,e)
            a = add(a,A)
        d = add(d,Y)
    print("One-counter rule verified on 168 small sums by raw game order.")

if __name__ == "__main__":
    check()
    sums()
