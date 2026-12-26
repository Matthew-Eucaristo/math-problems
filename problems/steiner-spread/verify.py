"""Integer interval certificate, plus a separate max-flow test on sample inputs."""
from itertools import combinations
from math import isqrt
from collections import deque

M = 10**10
I = tuple(range(8))
ERR = M // 10**7


def bounds(low, high):
    # Input endpoints are multiplied by 2*M, output bounds by M.
    def root(z):
        num = (256*2*M)**2 - z*z
        num -= 3*sum((x*2*M)**2 for x in (32, 16, 8, 4, 2))
        num -= 3*(4*M-z)**2
        rad = 2*num - 3*(192*2*M)**2
        return isqrt(rad // 48)  # M * sqrt(2Q - 192^2) / 2, rounded down

    lo, hi = root(low), root(high)+1
    assert 0 <= low <= high <= 2*M and lo <= hi
    return ([96*M+lo, 96*M-hi] + [x*M for x in (32, 16, 8, 4, 2)] + [2*M-(high+1)//2],
            [96*M+hi, 96*M-lo] + [x*M for x in (32, 16, 8, 4, 2)] + [2*M-low//2])


def certificate(low, high):
    a, A = bounds(2*low, 2*high)
    u, U = bounds(low, high)
    b = [2*x-y-3*ERR for x, y in zip(u, A)]
    B = [2*x-y+3*ERR for x, y in zip(U, a)]
    a = [x-ERR for x in a]
    assert min(a+b) > 0
    assert all(a[i]*b[j]+a[j]*b[i] > B[i]*B[j] for i, j in combinations(I, 2))
    values = []
    for mask in range(1, 255):
        J = [i for i in I if mask >> i & 1]
        need = sum(B[i]*B[j] for i, j in combinations(J, 2))
        forced = sum(B[i] for i in J)*sum(max(0, B[j]-a[j]) for j in I if j not in J)
        values.append(sum(a[i]*b[i] for i in J) - need - forced)
    assert min(values) > 0, (low, high, min(values))
    return min(values)


def maxflow(a, b):
    # Independent test of orientability by augmenting paths.
    graph = {}

    def edge(i, j, w):
        graph.setdefault(i, {})[j] = w
        graph.setdefault(j, {})[i] = 0

    for i, j in combinations(I, 2):
        edge('s', (i, j), b[i]*b[j])
        edge((i, j), i, a[i]*b[j])
        edge((i, j), j, a[j]*b[i])
    for i in I:
        edge(i, 't', a[i]*b[i])
    while True:
        parent = {'s': None}
        queue = deque(['s'])
        while queue:
            i = queue.popleft()
            for j, w in graph[i].items():
                if w and j not in parent:
                    parent[j] = i
                    queue.append(j)
        if 't' not in parent:
            break
        v, path = 't', []
        while v != 's':
            path.append((parent[v], v))
            v = parent[v]
        size = min(graph[i][j] for i, j in path)
        for i, j in path:
            graph[i][j] -= size
            graph[j][i] += size
    return sum(graph['s'].values()), sum(graph[i]['t'] for i in I)


def sample(n):
    # Calculate at a different precision directly from the two moment equations.
    scale = 10**16
    tail = [x*n for x in (32, 16, 8, 4, 2)] + [2*n-1]
    second = ((256*n)**2-1)//3 - sum(x*x for x in tail)
    delta = isqrt((2*second-(192*n)**2)*scale**2)
    x = (192*n*scale+delta)//2
    return [x, 192*n*scale-x]+[z*scale for z in tail]


if __name__ == '__main__':
    boxes = [(M >> i, M >> i) for i in range(10)] + [(0, M >> 10)]
    assert M % 1024 == 0
    slack = min(certificate(*box) for box in boxes)
    print(len(boxes)*254, "proper cuts, lower bound in units of 1/M^2:", slack)
    for i in range(40):
        a = sample(2**i)
        b = [y-x for x, y in zip(a, sample(2**(i+1)))]
        supply, demand = maxflow(a, b)
        assert min(supply, demand) == 0
        assert max(supply, demand) < 10000 * 2**i * 10**16
    print("40 sample flows saturate the smaller total up to the stated rounding test.")
