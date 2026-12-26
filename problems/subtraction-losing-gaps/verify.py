"""Check the claimed bounds from full Grundy states, including transients."""

from itertools import combinations


def check(x, y, z, bounds):
    labels = bytearray()
    seen = {}
    last = [None] * x
    target = []
    if y % x == 0 and z == y + x:
        k = y // x
        target.append((2 * ((k - 1) // 2) * x, k + 2))
    if y % (2 * x) == 0 and z == 2 * y:
        k = y // x
        target.append(((2 * k - 1) * x, k + 1))
    limit = min(bounds)
    end = None
    while end is None or len(labels) < end:
        n = len(labels)
        if n >= z and end is None:
            state = bytes(labels[-z:])
            if state in seen:
                # Every forbidden run fits in a window of limit*x+1 terms.
                # This many extra terms cover starts just before the repeat.
                end = n + limit * x
            else:
                seen[state] = n
        options = {labels[n - d] for d in (x, y, z) if n >= d}
        labels.append(next(i for i in range(4) if i not in options))
        if labels[n] == 0:
            last[n % x] = n
        previous = last[n % x]
        assert previous is not None and n - previous < limit * x, (x, y, z, n)
    for t, b in target:
        window = labels[t:t + b * x + 1:x]
        assert len(window) == b + 1 and window[0] == window[-1] == 0
        assert 0 not in window[1:-1], (x, y, z, t, b)
    return len(target)


if __name__ == "__main__":
    games = sharp = 0
    for x, y, z in combinations(range(1, 76), 3):
        bounds = [m // x + 2 for m in (y, z) if m % x == 0]
        if (z - y) % (2 * x) == 0:
            bounds.append((z - y) // x + 1)
        if bounds:
            games += 1
            sharp += check(x, y, z, bounds)
    print(f"{games:,} triples through z = 75, {sharp:,} sharp examples")
