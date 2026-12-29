"""Backward positive-column supports, with a separate literal input."""
from pathlib import Path
import runpy

# Each digit is a column index in hexadecimal. A dash is a zero row.
ROWS = {'R': '0003336688A',
        '1': '12-3456789A',
        '2': '--045-6789A',
        '3': '--0--37-89A',
        '4': '--0--3-69-A',
        'T': '--0--1-3-68'}


def compute():
    cols = {name: tuple(sum(1 << i for i, pos in enumerate(text)
                            if pos == format(j, 'X')) for j in range(11))
            for name, text in ROWS.items()}
    full = (1 << 11)-1
    layer = {1 << j for j in range(11)}
    seen = set(layer)
    distance = 0
    while layer and full not in layer:
        following = set()
        for goal in layer:
            for col in cols.values():
                preimage = 0
                for j, mask in enumerate(col):
                    if goal & (1 << j):
                        preimage |= mask
                if preimage and preimage not in seen:
                    following.add(preimage)
        layer = following
        seen.update(layer)
        distance += 1
    assert full in layer
    return distance, len(seen)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    distance, masks = compute()
    assert distance == 104
    print(masks, 'nonempty column supports through distance', distance)
    # Compare input tables only after the independent computation.
    source = runpy.run_path(str(Path(__file__).with_name('verify.py')))
    states, maps = source['letters']()
    assert ROWS == {name: ''.join(format(states.index(f[x]), 'X') if x in f else '-'
                                 for x in states) for name, f in maps.items()}
    print('The fixed table agrees with the separate mixed-radix construction.')
