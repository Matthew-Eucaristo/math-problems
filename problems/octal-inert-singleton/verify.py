"""Finite certificates for periodic mex sequences of the five common games."""
ROWS = [
    ("0.42","0.4",54,34),
    ("0.43","0.41",34,34),
    ("0.46","0.44",143,24),
    ("0.47","0.45",498,20),
    ("4.6","4.4",72,12),
]

def moves(code,h):
    for k,ch in enumerate(code.replace(".","")):
        d = int(ch)
        if d & 1 and h == k:
            yield ()
        if d & 2 and h > k:
            yield (h-k,)
        if d & 4:
            for a in range(1,(h-k)//2+1):
                yield (a,h-k-a)

def erased(code,h):
    return {tuple(a for a in move if a!=1) for move in moves(code,h)}

def check():
    for left,right,s,p in ROWS:
        end = 2*s+2*p+1
        g = [0]
        for h in range(1,end+1):
            assert erased(left,h)==erased(right,h)
            options = set()
            for move in moves(right,h):
                assert h<=2 or len(move)==2
                z = 0
                for a in move:
                    assert 0 < a < h
                    z ^= g[a]
                options.add(z)
            v = 0
            while v in options:
                v += 1
            g.append(v)
        assert max(g)<16
        assert all(g[n]==g[n+p] for n in range(s,2*s+p+2))
        print(f"{left}:{right}  start {s}, period {p}, checked through {end}, max {max(g)}")

if __name__ == "__main__":
    check()
