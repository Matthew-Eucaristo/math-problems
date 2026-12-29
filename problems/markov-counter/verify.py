"""Shortest positive-column product by forward images and ordinary matrix products."""
from collections import deque
from math import prod

BASES = (3, 3, 2, 2, 1)


def letters(bases=BASES):
    assert len(bases) >= 2 and min(bases) >= 1 and bases[0] >= 2
    states = [(i, v) for i, b in enumerate(bases) for v in range(b)]
    result = {'R': {(i, v): (i, 0) for i, v in states}}
    for j, b in enumerate(bases):
        if b == 1:
            continue
        change = {}
        for i, v in states:
            if i < j and v == bases[i]-1:
                change[i, v] = (i, 0)
            if i == j and v+1 < b:
                change[i, v] = (i, v+1)
            if i > j:
                change[i, v] = (i, v)
        result[str(j+1)] = change
    result['T'] = {(i, b-1): ((0, i) if i < 2 else (i-1, 0))
                   for i, b in enumerate(bases)}
    return states, result


def shortest(states, functions):
    start = frozenset(states)
    seen = {start}
    todo = deque([(start, ())])
    while todo:
        current, prefix = todo.popleft()
        if len(current) == 1:
            return prefix
        for name, step in functions.items():
            if all(x in step for x in current):
                following = frozenset(step[x] for x in current)
                if following not in seen:
                    seen.add(following)
                    todo.append((following, prefix+(name,)))
    raise ValueError('no positive column')


def length(bases):
    return len(bases)+sum(prod(bases[:r]) for r in range(2, len(bases)+1))


def replay(bases=BASES):
    states, functions = letters(bases)
    word = shortest(states, functions)
    assert len(word) == length(bases)
    return word


def matrix_run():
    states, functions = letters()
    word = replay()
    matrices = {name: [[int(f.get(x) == y) for y in states] for x in states]
                for name, f in functions.items()}
    result = [[int(x == y) for y in states] for x in states]
    trace = []
    for name in word:
        result = [[sum(a*b for a, b in zip(row, col)) for col in zip(*matrices[name])]
                  for row in result]
        assert all(sum(row) == 1 for row in result)
        trace.append(tuple(j for j, col in enumerate(zip(*result)) if any(col)))
    assert all(row[0] == 1 for row in result)
    assert len(word) == 104 > (len(states)-1)**2
    assert len(matrices) == 6
    return states, matrices, word, trace


def compositions(n):
    if n == 0:
        yield ()
    for i in range(1, n+1):
        for tail in compositions(n-i):
            yield (i,)+tail


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    q, a, word, trace = matrix_run()
    print(len(q), 'states,', len(a), 'letters, minimum length', len(word))
    print(''.join(word))
    count = 0
    for n in range(3, 13):
        for bases in compositions(n):
            if len(bases) >= 2 and bases[0] >= 2:
                replay(bases)
                count += 1
    print(count, 'ordered block-size lists passed.')
