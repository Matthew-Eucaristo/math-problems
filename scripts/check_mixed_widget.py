"""Check both interval demonstrations against continued fraction matrices."""
from argparse import ArgumentParser
from fractions import Fraction
from math import isclose
from pathlib import Path
from runpy import run_path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def trace(code, denominator):
    target = Fraction(1, denominator)
    if denominator == 4:
        yield from code['sums'](target, 10)
    else:
        yield from code['sums'](target, 2)
        node = code['Node']
        i, j = node((1, 1)), node((), 7)
        yield i, j
        for _ in range(5):
            i, j = code['move'](i, j, target, 1)
            yield i, j


def check(page, code, denominator):
    page.select_option('#cfTarget', str(denominator))
    target = Fraction(1, denominator)
    nodes = list(trace(code, denominator))
    for n, (i, j) in enumerate(nodes):
        if n:
            page.click('#cfNext')
        a = code['affine'](i)
        b = code['affine'](j, target)
        assert code['good'](a, b)
        lo, hi = min(a[0], b[0]), max(a[1], b[1])
        u, v = max(a[0], b[0]), min(a[1], b[1])
        assert page.inner_text('#cfStep') == f'{n} / {len(nodes)-1}'
        assert page.is_disabled('#cfPrev') == (n == 0)
        assert page.is_disabled('#cfNext') == (n == len(nodes)-1)
        bars = page.locator('#cfTrack i').evaluate_all(
            'xs=>xs.map(x=>[parseFloat(x.style.left),parseFloat(x.style.width)])')
        segments = []
        for side, shift in [(i, 0), (j, target)]:
            for child in [side.left(), side.right()]:
                segments.append(code['affine'](child, shift)[:2])
        segments.append((u, v))
        for (left, width), (start, end) in zip(bars, segments, strict=True):
            assert isclose(left, (100*(start-lo)/(hi-lo)).approx(), abs_tol=0.0001)
            assert isclose(width, (100*(end-start)/(hi-lo)).approx(), abs_tol=0.0001)
        shown = float(page.inner_text('#cfWidth').split()[-1])
        assert isclose(shown, (v-u).approx(), rel_tol=0.00001)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.click('#cfPrev')
    assert page.inner_text('#cfStep') == f'{len(nodes)-2} / {len(nodes)-1}'


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    html = parser.parse_args().page.read_text()
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    data = run_path(str(folder/'mixed-continued-fractions'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until='domcontentloaded')
        page.evaluate("location.hash='mixed-continued-fractions'")
        page.wait_for_selector('#cfTrack')
        for width in (1280, 390):
            page.set_viewport_size({'width': width, 'height': 850})
            for d in [4, 2]:
                check(page, data, d)
            print(width, 'px, 20 interval states matched the exact matrix check.')
        assert not errors, errors
        browser.close()
