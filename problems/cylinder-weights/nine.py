"""Height nine, heavy check. Run separately from the small certificate tests."""

import argparse
import runpy
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def patterns(reverse):
    canonical = runpy.run_path(str(ROOT / "verify.py"))["catalogue"](9)
    alternate = runpy.run_path(str(ROOT / "crosscheck.py"))["patterns"](9)

    # Reversing the nine rows inside each slice is an involution.
    def flip(mask):
        return sum(
            1 << (i + 8 - 2 * (i % 9))
            for i in range(mask.bit_length())
            if mask >> i & 1
        )

    assert {(p, flip(t)) for p, t in alternate} == canonical
    return alternate if reverse else canonical


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="use incoming branches, reverse row order and prefix costs",
    )
    args = parser.parse_args()
    name = "reverse" if args.reverse else "nine"
    tiles = patterns(args.reverse)
    print(
        f"{name}: {len(tiles)} verified patterns. Building transfer graph.", flush=True
    )
    with tempfile.TemporaryDirectory() as temp:
        exe = Path(temp) / name
        subprocess.run(
            [
                "g++",
                "-std=c++20",
                "-O3",
                "-Wall",
                "-Wextra",
                "-Werror",
                str(ROOT / (name + ".cpp")),
                "-o",
                str(exe),
            ],
            check=True,
        )
        subprocess.run(
            [exe],
            input="".join(f"{p} {m}\n" for p, m in sorted(tiles)),
            text=True,
            check=True,
        )


if __name__ == "__main__":
    main()
