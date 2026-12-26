"""Rebuild into an isolated directory and audit the labels with the standalone reader."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory


def main():
    here = Path(__file__).resolve().parent
    with TemporaryDirectory() as tmp:
        output = Path(tmp)/'factors.bin'
        for step in ('construct.py', 'check_triples.py'):
            run([sys.executable, '-I', '-B', str(here/step), str(output)], check=True)
        if sha256(output.read_bytes()).hexdigest() != '5feddced6270398b9b8d0a39e63f99e917c0a7968ed51cc1be22fb138bd81387':
            raise ValueError('Unexpected certificate digest')


if __name__ == '__main__':
    main()
