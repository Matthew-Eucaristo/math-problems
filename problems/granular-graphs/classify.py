"""Decide the classification in the note for a finite simple graph.

Pass a JSON object {"n": 5, "edges": [[0,1],[1,2],[2,3],[3,4]]} on stdin.
Vertices are numbered from 0 to n-1, including isolates.
"""
from collections import deque
import json
import sys


def criterion(n, edges):
    if type(n) is not int or n < 0:
        raise ValueError('Expected a nonnegative integer order')
    adj = [set() for _ in range(n)]
    for i, j in edges:
        if any(type(v) is not int or not 0 <= v < n for v in (i, j)):
            raise ValueError('Vertex outside 0 to n-1')
        if i == j or i in adj[j]:
            raise ValueError('Expected a simple graph')
        adj[i].add(j)
        adj[j].add(i)
    unseen = set(range(n))
    while unseen:
        pending = [unseen.pop()]
        block = set()
        while pending:
            v = pending.pop()
            block.add(v)
            new = adj[v] & unseen
            unseen.difference_update(new)
            pending.extend(new)
        if not connected(adj, block):
            return False
    return True


def connected(adj, vs):
    # Peel off all leaves at once, round by round.
    degree = {v: len(adj[v]) for v in vs}
    ends = deque(v for v in vs if degree[v] <= 1)
    while ends:
        v = ends.popleft()
        del degree[v]
        for u in adj[v]:
            if u in degree:
                degree[u] -= 1
                if degree[u] == 1:
                    ends.append(u)
    branches = {v for v in vs if len(adj[v]) >= 3}
    if not degree:
        if len(branches) < 2:
            return True
        if len(branches) != 2:
            return False
        x, y = branches
        return bool(adj[x] & adj[y])

    if branches - degree.keys():
        return False
    core = {v: adj[v] & degree.keys() for v in degree}
    marks = {v: len(adj[v])-degree[v] for v in degree if len(adj[v]) > degree[v]}
    special = [v for v in degree if degree[v] > 2]
    n = len(core)
    if not special:
        if max(marks.values(), default=0) > 3:
            return False
        if len(marks) <= 1:
            return True
        if n == 4 and len(marks) == 2:
            a, b = marks
            if b not in core[a]:
                return True
        if max(marks.values()) > 1:
            return False
        if n <= 4:
            return True
        if n == 6:
            return all(not (core[v] & marks.keys()) for v in marks)
        if len(marks) != 2:
            return False
        a, b = marks
        return bool(core[a] & core[b])

    if any(count > 1 for count in marks.values()):
        return False
    roots = set(marks)
    degs = sorted(degree.values())
    if degs == [3]*4:
        return len(roots) <= 1
    if degs == [2, 2, 3, 3, 4]:
        # After deleting the universal vertex, degrees 1,1,2,2 force a path.
        return all(degree[i] == 4 for i in roots)
    if degs == [2]*3 + [4]*3:
        # The three high vertices must form a triangle. The remaining
        # six edge ends at those vertices consume all low-vertex ends.
        return not roots
    if len(special) != 2 or any(degree[i] != 3 for i in special):
        return False
    a, b = special
    if a not in core[b]:
        return False
    common = core[a] & core[b]
    if not common:
        return False
    # With the edge ab and a two-edge route fixed, the remaining path
    # joins a and b by connectedness and the degrees.
    k = n-2
    if k == 2:
        return len(roots & common) <= 1 and len(roots & {a, b}) <= 1
    if k == 3:
        u, = core[a] - common - {b}
        v, = core[b] - common - {a}
        return roots <= {a, v} or roots <= {b, u} or roots <= {u, v}
    if k == 4:
        return not roots or (len(roots) == 1 and not roots & (core[a] | core[b]))
    return not roots


if __name__ == '__main__':
    data = json.load(sys.stdin)
    print('granular' if criterion(data['n'], data['edges']) else 'not granular')
