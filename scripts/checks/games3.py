"""Reproduce all finite claims in the December games collection, including partial results.

Each cited proof directory contains its own standalone checker. Running each
in an isolated interpreter also keeps caches local to the corresponding proof.
"""
from pathlib import Path
import subprocess
import sys

CHECKS = (
    ("2612.39958, 2612.39905", "wildfire-queue"),
    ("2612.39958", "wildfire-layers"),
    ("2612.39905, 2612.39958", "wildfire-trees"),
    ("2612.31793", "linkstones-blocks"),
    ("2612.33204", "octal-inert-singleton"),
    ("2612.33204", "octal-semilinear"),
    ("2612.33204", "octal-up-tail"),
    ("2612.33204", "octal-growth"),
)

def main():
    root = Path(__file__).resolve().parents[2] / "problems"
    for paper, slug in CHECKS:
        print(f"Checking {slug} ({paper})", flush=True)
        subprocess.run([sys.executable, "-I", "verify.py"], cwd=root / slug, check=True)
    print(f"Passed {len(CHECKS)} local Python verifiers.")

if __name__ == "__main__":
    main()
