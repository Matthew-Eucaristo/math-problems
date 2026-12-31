"""Finite checks of the slice reduction for closed three-dimensional boxes."""
from itertools import product
from math import prod


def check(shape):
    points = list(product(*map(range, shape)))
    boxes = list(product(*(range(1 << n) for n in shape)))

    def contained(x, y):
        return all(a & b == a for a, b in zip(x, y))

    masks = {x: sum(1 << k for k, v in enumerate(points)
                    if all(x[i] >> j & 1 for i, j in enumerate(v))) for x in boxes}
    above = {x: [masks[y] for y in boxes if x != y and contained(x, y)] for x in boxes}
    extensions = {(x, i): [masks[x[:i]+(x[i] | (1 << j),)+x[i+1:]]
                            for j in range(n) if not x[i] >> j & 1]
                  for x in boxes for i, n in enumerate(shape)}
    active = {x: sum(k.bit_count() > 1 for k in x) for x in boxes}
    slabs = [[sum(1 << k for k, v in enumerate(points) if v[i] == j)
              for j in range(n)] for i, n in enumerate(shape)]
    total = 0
    for ones in range(1 << prod(shape)):
        def full(mask):
            return ones & mask == mask

        assert all(sum((ones & slab).bit_count() for slab in family) == ones.bit_count()
                   for family in slabs)
        closed = {x for x in boxes if full(masks[x]) and not any(map(full, above[x]))}
        via_steps = set()
        slice_count = extras = 0
        for x in boxes:
            if not full(masks[x]):
                continue
            can = [i for i in range(3) if any(map(full, extensions[x, i]))]
            if not can:
                via_steps.add(x)
            if min(x) == 0 or active[x] != 2:
                continue
            i = next(j for j in range(3) if x[j].bit_count() == 1)
            if any(j != i for j in can):
                continue
            slice_count += 1
            if can:
                extras += 1
                # The rectangle stays maximal in each supporting intersection.
                for j in range(shape[i]):
                    if x[i] >> j & 1:
                        continue
                    y = x[:i]+(x[i] | (1 << j),)+x[i+1:]
                    if full(masks[y]):
                        assert not any(full(mask) for h in range(3) if h != i
                                       for mask in extensions[y, h])
        assert via_steps == closed
        assert slice_count-extras == sum(min(x) > 0 and active[x] == 2 for x in closed)
        total += len(closed)
    # Independent first moment. An empty side is maximal only if every slice along it has a zero.
    theory = sum(((1 << (prod(shape)//n))-1)**n for n in shape)
    for x in boxes:
        if not min(x):
            continue
        size = prod(v.bit_count() for v in x)
        free = prod(shape)-size
        ways = 1
        for v, n in zip(x, shape):
            cells = size//v.bit_count()
            ways *= ((1 << cells)-1)**(n-v.bit_count())
            free -= cells*(n-v.bit_count())
        theory += ways << free
    assert total == theory
    print(shape, 1 << prod(shape), 'tables, total closed boxes', total)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    check((2, 2, 2))
    check((2, 2, 3))
