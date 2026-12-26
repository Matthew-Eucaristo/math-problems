"""Exact Lister–Painter minimax and chromatic sums on 4-by-n rook boards."""
from functools import cache
from itertools import permutations, combinations_with_replacement
from collections import Counter

# One bit per short-side coordinate. A position is a sorted tuple of its
# long-side masks. Sorting and permuting bits are rook graph isomorphisms.
SHUFFLES = tuple(tuple(sum(((mask >> i) & 1) << p[i] for i in range(4))
                       for mask in range(16)) for p in permutations(range(4)))


@cache
def canonical(board):
    return max(tuple(sorted(perm[x] for x in board)) for perm in SHUFFLES)


def responses(board):
    # Compress cells to consecutive bit positions in column-major order.
    def walk(j, used, marked, offset):
        if j == len(board):
            if marked:
                yield marked, canonical(tuple(sorted(rem)))
            return
        x = board[j]
        nxt = offset + x.bit_count()
        yield from walk(j + 1, used, marked, nxt)
        free = x & ~used
        while free:
            bit = free & -free
            free ^= bit
            rem[j] ^= bit
            index = offset + (x & (bit - 1)).bit_count()
            yield from walk(j + 1, used | bit, marked | (1 << index), nxt)
            rem[j] ^= bit
    rem = list(board)
    yield from walk(0, 0, 0, 0)


@cache
def layers(k):
    # Bit M in item t is set precisely when the mark set M has size t.
    if not k:
        return (1,)
    prev = layers(k-1)
    return tuple(a | (b << (1 << (k-1)))
                 for a, b in zip((*prev, 0), (0, *prev)))


@cache
def incidence(k):
    # Bit M in item i is set precisely when cell i is marked in M.
    if not k:
        return ()
    shift = 1 << (k-1)
    return (*(x | (x << shift) for x in incidence(k-1)), ((1 << shift)-1) << shift)


def minimax(k, options):
    eligible = incidence(k)
    sizes = layers(k)
    covered = score = 0
    # Process responses in ascending cost to assign each M its minimum.
    for cost, mask in sorted(options):
        choices = eligible[(mask & -mask).bit_length()-1]
        mask &= mask-1
        while mask:
            choices &= eligible[(mask & -mask).bit_length()-1]
            mask &= mask-1
        fresh = choices & ~covered
        covered |= choices
        if fresh:
            size = next(s for s in range(k, 0, -1) if sizes[s] & fresh)
            score = max(score, size + cost)
    assert covered == (1 << (1 << k)) - 2
    return score


@cache
def evaluate(board):
    k = sum(x.bit_count() for x in board)
    if not k:
        return 0, 0
    sigma = k*k+1
    options = []
    for mask, remaining in responses(board):
        f, g = evaluate(remaining)
        options.append((f, mask))
        sigma = min(sigma, k + g)
    score = minimax(k, options)
    assert sigma <= score <= k*(k+1)//2
    return score, sigma


def check(n):
    results = Counter()
    for shape in combinations_with_replacement(range(5), n):
        board = tuple((1 << x) - 1 for x in shape)
        f, g = evaluate(canonical(board))
        results[f - g] += 1
        assert f == g, (shape, f, g)
    assert evaluate((15,)*n) == (2*n*(n+1),)*2
    print(n, results, evaluate((15,)*n), evaluate.cache_info())


if __name__ == "__main__":
    check(4)
    check(5)
