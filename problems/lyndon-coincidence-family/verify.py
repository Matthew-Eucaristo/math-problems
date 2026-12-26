"""Inspect all contiguous Lyndon subwords, including the full words."""
from functools import cache


@cache
def lyndon(w):
    return all(w < w[i:] for i in range(1, len(w)))


def verify(m):
    w = "a"+"c"*m+"ba"+"c"*(m+1)
    assert lyndon(w)
    n = len(w)
    for i in range(n):
        for j in range(i+2, n+1):
            v = w[i:j]
            if lyndon(v):
                left = max(t for t in range(1, len(v)) if lyndon(v[:t]))
                right = min(t for t in range(1, len(v)) if lyndon(v[t:]))
                assert left == right, v
    column = "".join(x[-1] for x in sorted(w[t:]+w[:t] for t in range(n)))
    assert column.startswith("cbc")
    if m <= 3:
        print(w, column)


if __name__ == "__main__":
    for m in range(1, 41):
        verify(m)
