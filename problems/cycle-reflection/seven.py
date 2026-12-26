"""Optional size-seven experiment. Use python3 -I -B seven.py with 3 GiB free."""
from pathlib import Path
import runpy
import tempfile
from itertools import permutations
from collections import Counter, defaultdict

tools = runpy.run_path(str(Path(__file__).with_name("verify.py")))
orbit, successor = tools['orbit'], tools['successor']


def seven():
    pats = list(permutations(range(7)))
    with tempfile.TemporaryDirectory() as folder:
        raw = tools['compile_run'](folder, 'delete', options=('--seven',))
    values = list(map(int, raw.split()))
    assert len(values) == 4*len(pats)
    rows = {p: tuple(values[i::len(pats)]) for i, p in enumerate(pats)}
    groups = defaultdict(list)
    for p, v in rows.items():
        assert v == rows[orbit(p)]
        if p == orbit(p):
            groups[v].append(p)
    assert sum(map(len, groups.values())) == 1388
    assert [len({v[:k] for v in groups}) for k in range(1, 5)] == [11, 158, 1104, 1357]
    origins = Counter()
    exceptional = {orbit(successor([tuple(int(i)-1 for i in s)]))
                   for s in ('1357246', '1473625')}
    for v, patterns in groups.items():
        if len(patterns) == 1:
            continue
        a, b = patterns
        if set(patterns) == exceptional:
            print('Unresolved single-cycle profile', v)
            continue
        for head in [(0,), (0, 1), (1, 0)]:
            r = len(head)
            if a[:r] != head:
                continue
            tail = tuple(x-r for x in a[r:])
            if len(list(tools['cycles'](tail))) != 1:
                continue
            assert orbit(tools['joined'](head, tools['mirror'](tail))) == b
            origins[head] += 1
            break
        else:
            raise AssertionError((a, b))
    assert origins == {(0,): 22, (0, 1): 4, (1, 0): 4}
    print('1,357 profiles. Reflections explain 30 of 31 ties.', origins)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    seven()
