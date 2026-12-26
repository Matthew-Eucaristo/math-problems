"""Run independent enumeration and minimax checks using Python 3.10+ and g++."""
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT


def main():
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    series = runpy.run_path(str(BASE/'increasing-cycle-series/verify.py'))['series']
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/'cycles'
        subprocess.run(['g++', '-std=c++17', '-O2', '-Wall', '-Wextra', '-Werror',
                        str(HERE/'cycles.cpp'), '-o', str(exe)], check=True)
        lines = subprocess.check_output([str(exe)], text=True).splitlines()
    assert len(lines) == 16
    for i, line in enumerate(lines):
        n, total, *counts = map(int, line.split())
        refined = series(n)
        assert i == n and counts == [refined[j] for j in range(3)]
        print(f'n={n}, {total} avoiders, increasing cycles by triple count {counts}', flush=True)
    subprocess.run([sys.executable, '-I', '-B', str(HERE/'octal.py')], check=True)


if __name__ == '__main__':
    main()
