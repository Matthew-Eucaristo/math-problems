"""Q124 finite experiment. P8 with two independent twins per vertex.

A simple path is determined for this test by its vertex set. Enumerate
reachable (last vertex, used set) states, then group the sets by their
rightmost fiber. Color from the left. Test a path when its last missing
colors become available. New color names can be assigned in first-use
order, and twins may be swapped without changing any adjacency.
"""
from functools import cache
from itertools import combinations_with_replacement

ORDER = 8
LIMIT = 6


def path_masks():
    masks = [set() for _ in range(ORDER)]
    neighbors = [[w for w in range(2*ORDER) if abs(v//2-w//2) == 1]
                 for v in range(2*ORDER)]

    @cache
    def visit(last, used):
        masks[(used.bit_length()-1)//2].add(used)
        for w in neighbors[last]:
            if not used & (1 << w):
                visit(w, used | (1 << w))

    for v in range(2*ORDER):
        visit(v, 1 << v)
    return [sorted(group, key=int.bit_count) for group in masks]


def linear(colors, paths):
    return all(any((mask & color).bit_count() == 1 for color in colors) for mask in paths)


def run():
    paths = path_masks()
    counts = [0]*(ORDER+1)

    def extend(i, colors):
        counts[i] += 1
        if i == ORDER:
            raise AssertionError(('six-color witness', colors))
        available = range(min(len(colors)+2, LIMIT))
        for a, b in combinations_with_replacement(available, 2):
            if a > len(colors) or b > max(a+1, len(colors)):
                continue
            new = colors + [0]*max(0, b+1-len(colors))
            new[a] |= 1 << (2*i)
            new[b] |= 1 << (2*i+1)
            if linear(new, paths[i]):
                extend(i+1, new)

    extend(0, [])
    # Distinct colors on both copies of the separators at three levels.
    # The remaining individual fibers are independent.
    levels = [0, 1, 0, 2, 0, 1, 0, 3]
    witness = [0]*7
    for i, level in enumerate(levels):
        for j in range(2):
            witness[2*level-1+j if level else 0] |= 1 << (2*i+j)
    assert all(linear(witness, p) for p in paths)
    print('Path supports', sum(map(len, paths)), 'prefix counts', counts)
    print('P8 with two independent twins has linear chromatic number seven.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    run()
