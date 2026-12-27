"""Recover actual profiles by searching partitions without the cut criterion."""

import runpy
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run():
    construct = runpy.run_path(str(ROOT / "verify.py"))["construct"]
    # The earlier solver knows only about inversion neighborhoods.
    possible = runpy.run_path(str(ROOT.parent / "profile-sums" / "independent.py"))[
        "possible"
    ]
    cases = pairs = 0
    for n in [*range(2, 41), 48, 60, 72, 105]:
        ds = [d for d in range(2, n) if not n % d]
        tested = 0
        for bits in product([False, True], repeat=len(ds)):
            desired = {d for d, on in zip(ds, bits) if on}
            # Restrict to profiles closed under all representable sums,
            # allowing intermediate values that are not divisors.
            sums = {0}
            for v in range(1, n):
                if any(v - d in sums for d in desired):
                    sums.add(v)
            if sums.intersection(ds) != desired:
                continue
            minimal = tuple(
                d
                for d in sorted(desired)
                if not any(d != a and d % a == 0 for a in desired)
            )
            if n == 60 and len(minimal) > 2:
                continue
            word = construct(n, minimal)
            assert sorted(word) == list(range(1, n + 1))
            actual = {d for d in ds if possible(word, d)}
            assert actual == desired, (n, minimal, actual, desired)
            pairs += len(ds)
            tested += 1
        cases += tested
        print(n, tested, flush=True)
    print(cases, "permutations,", pairs, "independent decisions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
