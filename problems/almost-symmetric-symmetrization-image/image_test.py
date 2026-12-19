from itertools import product

from verify import gen_semigroups, is_symmetric_set, phi, pseudo_frobenius


def targets(f):
    for choices in product((False, True), repeat=f//2):
        inside = [i if choose else f-i for i, choose in enumerate(choices, 1)]
        yield (0, *sorted(inside), f+1)


def witnesses(max_f):
    images = {}
    count = 0
    for F in range(1, 2*max_f+1):
        for source in gen_semigroups(F):
            pf, gaps = pseudo_frobenius(source, F)
            if 2*len(gaps) != F+len(pf):
                continue
            count += 1
            result = phi(source, pf)
            f = result[-1]-1
            assert is_symmetric_set(result)
            assert 1 not in result
            assert F - source[1] <= f
            if F > 2*f:
                assert all(a+b > f for a in result[1:] for b in result[1:])
                assert result in images and images[result][0] == list(result)
            if f <= max_f and F <= 2*f:
                images.setdefault(result, (source, pf[:-1]))
    return images, count


if __name__ == "__main__":
    images, count = witnesses(13)
    total = 0
    for f, expected in zip(range(1, 14, 2), [1, 1, 2, 3, 4, 7, 9]):
        candidates = set(targets(f))
        assert len(candidates) == 2**(f//2)
        assert all(is_symmetric_set(t) for t in candidates)
        assert len(candidates & images.keys()) == expected
        total += len(candidates)
    assert images[(0, 3, 5, 7, 8, 10)] == ([0, 3, 6, 8, 9, 11], [5])
    print(f"{count} sources, {len(images)} of {total} symmetric targets attained")
