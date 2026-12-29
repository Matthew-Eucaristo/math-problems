"""Generate the four extensions and check a wider class by a separate construction."""
from itertools import permutations, combinations


def check(rows):
    assert all(sorted(row)==list(range(1,len(row)+1)) for row in rows)
    for j in range(len(rows[-1])):
        a = [row[j] for row in rows if len(row)>j]
        assert len(set(a))==len(a)


def generate(k):
    """Bottom first. Unfilled positions are numbered starting at zero."""
    assert k>=5
    def extend(rows):
        if len(rows[-1])==k:
            yield rows
            return
        n = len(rows[-1])+1
        for front in permutations(range(n-2,n+1)):
            if any(front[j] in {row[j] for row in rows} for j in range(3)):
                continue
            last = rows[-1][-1]
            for a,b in permutations(sorted({1,2,3}-{last})):
                row = front+tuple(range(n-3,3,-1))+(last,a,b)
                yield from extend(rows+[row])

    for p in permutations((1,2,3)):
        for shift in (1,2):
            q = p[shift:]+p[:shift]
            missed = [6-u-v for u,v in zip(p,q)]
            for j,a in enumerate(missed):
                four = tuple(4 if i==j else v for i,v in enumerate(missed))+(a,)
                for pair in permutations((4,5)):
                    b = iter(pair)
                    front = tuple(a if i==j else next(b) for i in range(3))
                    for end in permutations(sorted({1,2,3}-{a})):
                        yield from extend([p,q,four,front+end])


def build(b,repetitions,upper):
    """All rows longer than the repeated shortest length b are distinct."""
    assert list(upper)==sorted(set(upper)) and all(n>b for n in upper)
    shape = [b]*repetitions+list(upper)
    if sum(max(2*b-n,0) for n in shape)>b*b:
        return None
    slots = iter((i,1+(i+s)%b) for s in range(b) for i in range(b))
    rows = []
    used = [set() for _ in range(shape[-1])]
    for n in shape:
        t = n-b
        line = [0]*n
        for _ in range(max(0,b-t)):
            col,sym = next(slots)
            assert not line[col] and sym not in line
            line[col] = sym
        for sym in range(max(b,t)+1,n+1):
            col = next(j for j in range(b) if not line[j] and sym not in used[j])
            line[col] = sym
        remain = set(range(1,t+1)) if t>=b else set(range(1,b+1))-set(line)
        for col in range(b,n):
            sym = min(remain-used[col])
            line[col] = sym
            remain.remove(sym)
        for j,sym in enumerate(line):
            assert sym not in used[j]
            used[j].add(sym)
        rows.append(tuple(line))
    check(rows)
    return rows


if __name__=='__main__':
    for k in range(5,10):
        seen=set()
        for rows in generate(k):
            check(rows)
            key=tuple(rows)
            assert key not in seen
            seen.add(key)
        assert len(seen)==9*4**(k-3)
        print(k,len(seen))
    tested=success=0
    for b in range(1,9):
        for r in range(1,b+2):
            for m in range(b+3):
                for seq in combinations(range(b+1,2*b+3),m):
                    tested += 1
                    if build(b,r,seq):
                        success += 1
    print(tested, "shapes,", success, "successful constructions")
    print("Witness for (8,7,5,4,4,4)")
    for row in reversed(build(4,3,(5,7,8))):
        print(*row)
