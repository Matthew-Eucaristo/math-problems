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

# Each triple: code, positive block, negative block
ROWS = [
    ("31:17",(2,2),(5,5)), ("53:33",(7,),(2,2)),
    ("54:32",(10,),(3,3)), ("55:17",(3,),(4,4)),
    ("57:31",(5,),(2,2)), ("72:55",(3,3),(2,2)),
    ("74:32",(7,7),(3,3)), ("35:33",(10,10),(5,5)),
    ("51:17",(3,),(4,4)), ("55:33",(9,),(2,2)),
    ("76:31",(4,4),(2,2)),
    ("76:33",(7,7),(2,2)), ("76:55",(3,3),(2,2)),
]

def check_orders():
    for code,positive,negative in ROWS:
        g = sequence(code,max(positive+negative))
        for block,direction in [(positive,1),(negative,-1)]:
            val = Z
            for h in block:
                val = add(val,g[h])
            if direction<0:
                val = neg(val)
            assert le(U,val) and le(val,E(8)),(code,block)
        print(code,"bounds checked",flush=True)

def outcomes(code,n):
    @cache
    def moves(h,left):
        out = set()
        for k,d in enumerate(map(int,code.split(":")[0 if left else 1]),1):
            if d&1 and h==k:
                out.add(())
            if d&2 and h>k:
                out.add((h-k,))
            if d&4:
                out.update((i,h-k-i) for i in range(1,(h-k)//2+1))
        return tuple(sorted(out))

    @cache
    def wins(m,left):
        for i,h in enumerate(m):
            if i and h==m[i-1]:
                continue
            t = m[:i]+m[i+1:]
            if any(not wins(tuple(sorted(t+a)),not left) for a in moves(h,left)):
                return True
        return False

    return "".join("PRLN"[2*wins((h,),True)+wins((h,),False)] for h in range(1,n+1))

def check_singles():
    for code,start,end,side in [("31:17",11,12,"R"),("53:33",7,8,"L"),
                                ("54:32",10,17,"L"),("55:17",21,42,"L"),
                                ("57:31",3,4,"L"),("72:55",16,32,"R"),
                                ("74:32",5,6,"L")]:
        s = outcomes(code,end)
        assert ("L" if side=="R" else "R") not in s
        assert s[start-1:]==side*(end-start+1)
        if code=="54:32":
            assert s[6]=="P"
        if code=="55:17":
            assert s[2]=="L"
        if code=="72:55":
            assert s[1]=="R"
        print(code,s,flush=True)

if __name__ == "__main__":
    check_singles()
    check_orders()
