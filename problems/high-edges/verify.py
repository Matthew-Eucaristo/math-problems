"""Exact checks using direct mex states and a separate packed-bit recurrence."""
from itertools import combinations


def literal(moves):
    x, y, z = moves
    g, seen = bytearray(), {}
    while True:
        n = len(g)
        options = {g[n-s] for s in moves if s <= n}
        g.append(min({0, 1, 2, 3} - options))
        if len(g) < z:
            continue
        word = bytes(g[-z:])
        if word in seen:
            start = seen[word]
            return g, start, len(g)-z-start
        seen[word] = len(g)-z


def planes(moves, length):
    """Plane j has bit i set when heap i has Grundy value j."""
    width = moves[0]
    # All options lie strictly in earlier blocks of this width.
    mask = (1 << width) - 1
    blocks = [[] for _ in range(4)]
    for k in range((length+width-1)//width):
        remaining = mask
        for b in blocks:
            present = 0
            for move in moves:
                # A negative block index represents illegal options.
                j, r = divmod(k*width-move, width)
                if j >= 0:
                    present |= b[j] >> r
                if r and j+1 >= 0:
                    present |= b[j+1] << (width-r)
            b.append(remaining & ~present)
            remaining &= present
        assert remaining == 0

    def join(row):
        if len(row) == 1:
            return row[0]
        i = len(row)//2
        return join(row[:i]) | (join(row[i:]) << (i*width))

    return [join(b) & ((1 << length)-1) for b in blocks]


def certificate(moves, period, mu, grundy):
    x, y, z = moves
    a = planes(moves, grundy+period+z)
    # Set bits mark failures of the proposed shift. The bit length
    # records one plus the last failure, or zero for no failures.
    valid = (1 << (grundy+z)) - 1
    errors = [((p >> period) ^ p) & valid for p in a]
    assert errors[0].bit_length() == mu
    assert max(e.bit_length() for e in errors) == grundy
    # A complete matching window of z heaps proves eventual periodicity.
    # The circular losing word is primitive if no nonzero rotation fixes it.
    unit = (1 << period)-1
    word = (a[0] >> mu) & unit
    doubled = word | (word << period)
    assert all(((doubled >> s) & unit) != word for s in range(1, period))
    high = a[2] | a[3]
    cycle = (high >> grundy) & unit
    shift = y % period
    assert not (cycle & ((cycle | (cycle << period)) >> shift))


def small():
    total = 0
    worst = (0, 1)
    for moves in combinations(range(1, 41), 3):
        x, y, z = moves
        g, u, q = literal(moves)
        v = u
        while v and (g[v-1] == 0) == (g[v+q-1] == 0):
            v -= 1
        if z <= 14:
            a = planes(moves, len(g))
            assert all((a[b] >> i) & 1 for i, b in enumerate(g))
        assert all(g[i] < 2 or g[i-y] < 2 for i in range(u+z, u+z+q))
        for n in range(y, len(g)):
            if min(g[n], g[n-y]) >= 2:
                assert n >= x+y+z and g[n-y-z] == 1
        if any((x+s) % q == 0 for s in (y, z)):
            assert u-v <= x+y
        if (u-v)*worst[1] > z*worst[0]:
            worst = u-v, z
        total += 1
    assert worst == (38, 23)
    print(total, "literal state cycles through z = 40, largest ratio 38/23")


if __name__ == "__main__":
    small()
    certificate((99, 204, 220), 424, 7139, 7640)
    for k in (7, 8, 12, 16, 26, 32, 64, 128, 256):
        x = 16*k+3
        moves = x, 2*x+6, 2*x+22
        q = moves[1]+moves[2]
        mu = 144*k*k+301*k+149
        u = mu+5*x+6
        certificate(moves, q, mu, u)
        print(moves, "least period", q, "preperiods", u, mu, "gap", u-mu)
