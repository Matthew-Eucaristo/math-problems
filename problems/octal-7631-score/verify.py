"""Independent minimax on all partitions through a fixed total size."""
from functools import cache

DIGITS = {"L": (7,6), "R": (3,1)}

@cache
def options(h, player):
    out = set()
    for k, digit in enumerate(DIGITS[player], start=1):
        if digit & 1 and h == k:
            out.add(())
        if digit & 2 and h > k:
            out.add((h-k,))
        if digit & 4:
            for a in range(1,(h-k)//2+1):
                out.add((a,h-k-a))
    return tuple(sorted(out))

@cache
def wins(heaps, player):
    other = "R" if player=="L" else "L"
    for i,h in enumerate(heaps):
        if i and heaps[i-1]==h:
            continue
        rest = heaps[:i]+heaps[i+1:]
        for replacement in options(h,player):
            if not wins(tuple(sorted(rest+replacement)), other):
                return True
    return False

def partitions(n, lo=1):
    if not n:
        yield ()
    for h in range(lo,n+1):
        for rest in partitions(n-h,h):
            yield (h,)+rest

def rule(heaps):
    k = sum(h-3 for h in heaps if h>=2)
    odd = sum(heaps)%2 == 1
    big = any(h>=2 for h in heaps)
    return ((k>=0 and big) or (k>=-1 and odd),
            k<0 or (k==0 and odd))

def check():
    tally = 0
    for total in range(27):
        for heaps in partitions(total):
            result = (wins(heaps,"L"), wins(heaps,"R"))
            assert result == rule(heaps), (heaps,result,rule(heaps))
            assert (result==(False,False)) == (
                all(h==1 for h in heaps) and total%2==0)
            tally += 1
    print(f"Both starters checked on {tally} positions through 26 tokens.")

if __name__ == "__main__":
    check()
