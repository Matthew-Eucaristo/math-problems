"""Independent minimax checks for trees of cliques."""
from functools import cache

def sub(s):
    t = s
    while t:
        yield t
        t = (t-1)&s

def bits(s):
    while s:
        yield s & -s
        s &= s-1

def constructions(n):
    full = (1<<n)-1
    seen = set()

    def add(covered, blocks):
        if covered == full:
            key = tuple(sorted(blocks))
            if key not in seen:
                seen.add(key)
                yield key
            return
        for anchor in bits(covered):
            for new in sub(full ^ covered):
                yield from add(covered | new,blocks+[anchor | new])
    yield from add(1,[])

def covering(full, blocks):
    for choice in sub((1<<len(blocks))-1):
        once = twice = 0
        selected = [b for i,b in enumerate(blocks) if choice >> i & 1]
        for block in selected:
            twice |= once & block
            once |= block
        if once == full and all((b & ~twice).bit_count() >= 2 for b in selected):
            return True
    return False

def compare(full, blocks):
    @cache
    def message(v,b):
        return not any(message(w,d) for d in blocks if v&d and d!=b for w in bits(d^v))

    @cache
    def minimax(s):
        frontier = move = 0
        for b in blocks:
            if s & b:
                frontier |= b & ~s
                for v in bits(b & ~s):
                    if message(v,b):
                        move |= v
        wins = [t for t in sub(frontier) if not minimax(s | t)]
        assert (move in wins) if wins else (move == 0)
        return bool(wins)

    after = [minimax(v) for v in bits(full)]
    assert all(after) == covering(full,blocks)
    minimax.cache_clear()
    message.cache_clear()

def check():
    for n in range(1,7):
        count = 0
        for blocks in constructions(n):
            compare((1<<n)-1,blocks)
            count += 1
        print(f"order {n}: {count} labeled block graphs agree")

if __name__ == "__main__":
    check()
