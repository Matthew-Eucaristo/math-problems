"""Exercise the Q220 cover offline and compare every row to the arithmetic replay."""
from argparse import ArgumentParser
from fractions import Fraction
from math import isclose
from pathlib import Path
from runpy import run_path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(page, rows):
    x = Fraction(2, 3)
    for n, (a, b, j, lo, hi) in enumerate(rows, 1):
        if n > 1:
            page.click('#parityNext')
        state = page.evaluate("""() => {
            const label = id => document.getElementById('parity'+id).textContent;
            const width = id => parseFloat(document.getElementById('parity'+id).style.width)/100;
            return [label('Label'), label('Left'), label('Right'), label('Info'), label('Digits'),
                    label('Note'), width('Past'), width('New'), width('Repeat')];
        }""")
        assert state[:4] == [f'Row {n} of 32', str(lo), str(hi), f'From {x} up to {hi} (excluded)']
        def start(digits):
            return '[0; ' + ', '.join(map(str, digits)) + ', …]'
        assert state[4] == f'Start with {start(a)} + {start(b)}' + (' − 1.' if j else '.')
        assert ('meet exactly' in state[5]) == (x == lo)
        if x > lo:
            assert str(x-lo) in state[5]
        for value, exact in zip(state[6:], [3*x-2, 3*(hi-x), (x-lo)/(hi-lo)]):
            assert isclose(value, float(exact), abs_tol=1e-6), (n, value, exact)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        x = hi
    assert x == 1 and page.is_disabled('#parityNext')
    page.click('#parityBack')
    assert page.input_value('#parityRow') == '31'
    page.press('#parityRow', 'Home')
    assert page.is_disabled('#parityBack')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('html', nargs='?', type=Path, default=ROOT/'docs/research.html')
    html = parser.parse_args().html.read_text()
    code = run_path(str(ROOT/'problems'/'parity-bounds'/'verify.py'))
    rows = list(code['intervals']('chain'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until='domcontentloaded')
        page.evaluate("location.hash='parity-bounds'")
        page.wait_for_selector('#parityDemo')
        for width in (1280, 390):
            page.set_viewport_size({'width': width, 'height': 850})
            check(page, rows)
            print(width, 'px, 32 interval rows matched the exact prefix check.')
        assert not errors, errors
        browser.close()
