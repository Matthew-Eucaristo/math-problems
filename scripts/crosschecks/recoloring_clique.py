"""Extra boundary cases for the individual recoloring threshold.

Use the direct labeled BFS from the note for a clique with one extra vertex.
There is one isomorphism type for each degree of that vertex. For seven
colors also check the exact distance formula against every BFS target.
"""
from itertools import combinations
from pathlib import Path
from runpy import run_path


def main():
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    root = Path(__file__).resolve().parents[2]
    folder = root/'problems' if (root/'problems').is_dir() else root
    direct = run_path(str(folder/'recoloring-threshold'/'verify.py'))['direct']
    pairs = 0
    for degree in range(5):
        edges = list(combinations(range(5), 2)) + [(5, j) for j in range(degree)]
        # Matching number two for an isolated extra vertex, three otherwise.
        for k in (6, 7):
            diameter, count = direct(6, edges, k)
            assert diameter == (8 if degree == 0 else 9)
            pairs += count
            print('degree', degree, 'palette', k, 'diameter', diameter,
                  'distance checks', count, flush=True)
    assert pairs == 277200
    print(pairs, 'pairwise distances checked.')


if __name__ == '__main__':
    main()
