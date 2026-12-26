"""Decide rational targets for Q219. No truncation or floating point.
Example: python3 -I -B solve.py 3 EE product 2/11
"""
from argparse import ArgumentParser
from collections import deque
from fractions import Fraction
from itertools import product
import json


def grammar(r, parity, sign):
    """Integer prefix R*, optional reflection prefix, then alternating runs.
    After reflection O becomes L R^(r-1) E and E becomes L R* O.
    Nodes count the remaining letters of a run. + may loop or end.
    """
    start = [('R', '*')]
    if sign < 0:
        start += [('L', 1), ('R', r-1 if parity == 'O' else '*')]
        parity = 'O' if parity == 'E' else 'E'
    cycle = [('L', r), ('R', '+')] if parity == 'O' else [('L', '+'), ('R', r)]
    runs = start + cycle
    offsets = [0]
    for _, count in runs:
        offsets.append(offsets[-1] + (1 if isinstance(count, str) else count))
    edges = [[] for _ in range(offsets[-1])]
    # First build nonempty runs, then inline the exit of each R*.
    for i, (letter, count) in enumerate(runs):
        a, b = offsets[i:i+2]
        after = b if i+1 < len(runs) else offsets[len(start)]
        if count == '*':
            continue
        for j in range(a, b-1):
            edges[j].append((letter, j+1))
        edges[b-1].append((letter, after))
        if count == '+':
            edges[a].append((letter, a))
    for i, (letter, count) in enumerate(runs):
        if count == '*':
            a, b = offsets[i:i+2]
            edges[a] = [(letter, a)] + edges[b]
    return edges


def step(matrix):
    """Return the selected axis, and the two substitutions on that axis."""
    a, b, c, d = matrix
    if (a*c > 0 or b*d > 0) and a*b <= 0 and c*d <= 0:
        return 1, (a+b, b, c+d, d), (a, a+b, c, c+d)
    return 0, (a+c, b+d, c, d), (a, b, a+c, b+d)


def graph(initial, streams):
    """Only reachable mixed-sign states. Edge labels 0,1,2,3 are xL,xR,yL,yR."""
    if not min(initial) < 0 < max(initial):
        return [], []
    a, b, c, d = initial
    determinant = a*d-b*c
    assert determinant
    bound = max(abs(determinant), *map(abs, initial))
    queue = [(initial, 0, 0)]
    index = {queue[0]: 0}
    parent = [None]
    adj = []
    for vertex, (m, i, j) in enumerate(queue):
        side, left, right = step(m)
        edges = []
        for letter, state in streams[side][(i, j)[side]]:
            z = left if letter == 'L' else right
            a, b, c, d = z
            assert a*d-b*c == determinant and max(map(abs, z)) <= bound
            if not min(z) < 0 < max(z):
                continue
            key = (z, i, state) if side else (z, state, j)
            label = 2*side + int(letter == 'R')
            if key not in index:
                index[key] = len(queue)
                queue.append(key)
                parent.append((vertex, label))
            edges.append((index[key], label))
        adj.append(edges)
    return adj, parent


def accepting(adj):
    """Iterative Kosaraju search for an SCC containing all four internal labels."""
    reverse = [[] for _ in adj]
    seen, order = set(), []
    for v, edges in enumerate(adj):
        for u, label in edges:
            reverse[u].append(v)
        if v in seen:
            continue
        stack = [v]
        while stack:
            w = stack.pop()
            if w < 0:
                order.append(~w)
            elif w not in seen:
                seen.add(w)
                stack.append(~w)
                stack.extend(u for u, _ in adj[w])
    while order:
        v = order.pop()
        if v not in seen:
            continue
        component = {v}
        seen.remove(v)
        stack = [v]
        while stack:
            for u in reverse[stack.pop()]:
                if u in seen:
                    seen.remove(u)
                    component.add(u)
                    stack.append(u)
        labels = {k for w in component for u, k in adj[w] if u in component}
        if len(labels) == 4:
            return component
    return None


def trace(parent, v):
    result = []
    while parent[v] is not None:
        v, label = parent[v]
        result.append(label)
    return result[::-1]


def witness(component, adj, parent, signs):
    """Walk to the component, then find a closed walk using both letters per side."""
    base = min(component)
    prefix = trace(parent, base)
    todo = deque([(base, 0)])
    previous = {(base, 0): None}
    while todo:
        v, mask = todo.popleft()
        if (v, mask) == (base, 15):
            break
        for u, label in adj[v]:
            nxt = (u, mask | (1 << label))
            if u in component and nxt not in previous:
                previous[nxt] = ((v, mask), label)
                todo.append(nxt)
    period = trace(previous, (base, 15))

    def project(word, side):
        return ''.join('LR'[k % 2] for k in word if k//2 == side)
    return [dict(sign=sign, prefix=project(prefix, i), period=project(period, i))
            for i, sign in enumerate(signs)]


def decide(r, pair, op, target):
    if not isinstance(r, int) or r < 2 or pair not in ('OO', 'OE', 'EO', 'EE'):
        raise ValueError('Use r >= 2 and OO, OE, EO or EE')
    if op not in ('sum', 'product'):
        raise ValueError('Use sum or product')
    t = Fraction(target)
    p, q = t.numerator, t.denominator
    total = 0
    if op == 'product' and not p:
        return dict(yes=False, states=0)
    for i, j in product((1, -1), repeat=2):
        matrix = (0, q*i, q*j, -p) if op == 'sum' else (q*i*j, 0, 0, -p)
        streams = (grammar(r, pair[0], i), grammar(r, pair[1], j))
        adj, parent = graph(matrix, streams)
        total += len(adj)
        comp = accepting(adj)
        if comp:
            return dict(yes=True, states=total, words=witness(comp, adj, parent, (i, j)))
    return dict(yes=False, states=total)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('r', type=int)
    parser.add_argument('pair', choices=('OO', 'OE', 'EO', 'EE'))
    parser.add_argument('operation', choices=('sum', 'product'))
    parser.add_argument('target', type=Fraction, help='use -- before a negative fraction')
    args = parser.parse_args()
    print(json.dumps(decide(args.r, args.pair, args.operation, args.target), indent=2))
