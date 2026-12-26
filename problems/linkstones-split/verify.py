"""Independent game-tree checks of the LinkStones criteria, using only Python."""

from functools import cache
from itertools import combinations, product


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def game(adj):
    board = (1 << len(adj)) - 1

    def available(stones):
        return sum(1 << x for x in bits(board ^ stones) if adj[x] & stones)

    @cache
    def losing(stones):
        choices = available(stones)
        move = choices
        while move:
            if losing(stones | move):
                return False
            move = (move - 1) & choices
        return True

    return board, available, losing


def winning_moves(stones, available, losing):
    choices = available(stones)
    move = choices
    while move:
        if losing(stones | move):
            yield move
        move = (move - 1) & choices


def all_graphs(n):
    """All connected labelled graphs, including non-split ones."""
    edges = list(combinations(range(n), 2))
    graphs = states = 0
    for mask in range(1 << len(edges)):
        adj = [0] * n
        for j in bits(mask):
            u, v = edges[j]
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        board, available, losing = game(adj)
        comp = 1
        while more := available(comp):
            comp |= more
        if comp != board:
            continue
        graphs += 1
        for stones in range(1, board + 1):
            black = available(stones)
            white = board ^ (black | stones)
            if any(adj[x] & white for x in bits(white)):
                continue
            states += 1
            idle = sum(1 << x for x in bits(black) if not (adj[x] & white))
            assert losing(stones) == (idle == 0), (adj, stones)
            assert list(winning_moves(stones, available, losing)) == ([idle] if idle else [])
    return graphs, states


def split_graphs(n):
    """Every nonempty split up to ordering the clique vertices first."""
    boards = openings = 0
    for k in range(1, n):
        clique = (1 << k) - 1
        other = ((1 << n) - 1) ^ clique
        for rows in product(range(1, clique + 1), repeat=n - k):
            adj = [clique ^ (1 << c) for c in range(k)] + list(rows)
            for v in range(k, n):
                for c in bits(adj[v]):
                    adj[c] |= 1 << v
            _, available, losing = game(adj)
            bare = [c for c in range(k) if adj[c] & other == 0]
            private = {i: sum(1 << c for c in range(k)
                              if adj[c] & other == 1 << i)
                       for i in range(k, n)}
            for c in range(k):
                assert losing(1 << c) == (bare == [c]), (adj, c)
            for i in private:
                win = bool(bare) or private[i] == 0
                assert losing(1 << i) == win, (adj, i)
                if not win:
                    assert list(winning_moves(1 << i, available, losing)) == [private[i]]
            boards += 1
            openings += n
    return boards, openings


if __name__ == "__main__":
    tests = [all_graphs(n) for n in range(1, 6)]
    graphs, states = map(sum, zip(*tests))
    print(f"{graphs:,} connected labelled graphs, {states:,} independent-white states")
    tests = [split_graphs(n) for n in range(2, 8)]
    boards, openings = map(sum, zip(*tests))
    print(f"{boards:,} split incidence tables, {openings:,} openings")
