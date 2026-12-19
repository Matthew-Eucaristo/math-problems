from itertools import combinations, combinations_with_replacement, permutations


def tables(size, palette, n):
    result = {(0, 0, 0)}
    for _ in range(n):
        nxt = set()
        for mask, inner, prev in result:
            for w in palette:
                if w == prev:
                    continue
                for edge in range(1, size + 1):
                    v = w - inner - edge
                    if 1 <= v <= size and edge != v:
                        pair = 1 << (edge-1) | 1 << (v-1)
                        if not mask & pair:
                            nxt.add((mask | pair, edge, w))
        result = nxt
    return result


def test(shape, palette):
    size = 2*sum(shape)+1
    rows = {n: tables(size, palette, n) for n in set(shape)}
    for hub in palette:
        states = {(0, 0)}
        for n in shape:
            states = {(a | b, subtotal + e) for a, subtotal in states
                      for b, e, w in rows[n] if w != hub and not a & b and subtotal + e < hub}
        for used, subtotal in states:
            last = hub - subtotal
            if 1 <= last <= size and used | (1 << (last-1)) == (1 << size)-1:
                return True
    return False


def direct(shape, labels):
    offset = 1
    hub = labels[0]
    for n in shape:
        hub += labels[offset]
        offset += 2*n
    palette = {hub}
    offset = 1
    for n in shape:
        prev = hub
        for j in range(n):
            w = labels[offset] + labels[offset+1]
            if j+1 < n:
                w += labels[offset+2]
            if w == prev:
                return None
            palette.add(w)
            prev = w
            offset += 2
    return tuple(sorted(palette))


def compare(shape):
    size = 2*sum(shape)+1
    seen = {w for p in permutations(range(1, size+1)) if (w := direct(shape, p))}
    best = min(seen, key=len)
    assert test(shape, best)
    cap = size*(size+1)//2
    two = {w for w in combinations(range(1, cap+1), 2) if test(shape, w)}
    assert two == {w for w in seen if len(w) == 2}
    print(f"{shape} minimum {len(best)}, {len(two)} feasible pairs")


if __name__ == "__main__":
    for k in range(1, 5):
        for s in combinations_with_replacement(range(1, 5), k):
            if sum(s) <= 4:
                compare(s)
    p = [8, 9, 13, 1, 19, 5, 18, 2, 17, 4, 10, 11, 12, 6, 14, 3, 15, 7, 16]
    assert sorted(p) == list(range(1, 20))
    assert direct((3, 3, 3), p) == (23, 25)
    for k in range(3, 301):
        p = [k+1]
        for i in range(k):
            p.extend([k+2+i, 3*k+2+i, 8*k-2*i, 2*k+2+i, 1+i, 8*k+1-2*i, 4*k+2+i, 6*k+1-i])
        assert sorted(p) == list(range(1, 8*k+2))
        assert direct((4,)*k, p) == tuple(sorted({10*k+3, 12*k+4, (3*k*k+5*k+2)//2}))
    print("Three length-3 legs verified with two weights, length 4 checked for k = 3 to 300")
