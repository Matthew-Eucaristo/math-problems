"""Finite checks only. Period exclusions on one interval do not decide the tail."""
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

def reduced(code,h):
    return {tuple(a for a in move if a!=1) for move in moves(code,h)}

def check():
    for group,count in [(("0.6","0.61","0.62","0.63"),31),
                        (("0.64","0.65","0.66","0.67"),94)]:
        g = [0]
        for h in range(1,1025):
            common = reduced(group[0],h)
            assert all(reduced(c,h)==common for c in group[1:])
            options = set()
            for move in common:
                z = 0
                for a in move:
                    z ^= g[a]
                options.add(z)
            v = 0
            while v in options:
                v += 1
            g.append(v)
        assert len(set(g[1:]))==count
        assert all(g[513:1025-p]!=g[513+p:] for p in range(1,257))
        print(f"{group[0]} has {count} values and no period up to 256 on [513,1024].")

if __name__ == "__main__":
    check()
