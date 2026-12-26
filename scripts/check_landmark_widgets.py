"""Check the two interactive figures offline. Requires Playwright and Chromium."""
from argparse import ArgumentParser
from itertools import combinations, product
from pathlib import Path
from random import Random
from shutil import which

from playwright.sync_api import sync_playwright


def signatures(positions):
    marks = [(i//5, i % 5) for i in positions]
    points = list(product(range(4), range(5)))
    vertices = [tuple(abs(x-r)+abs(y-c) for r, c in marks) for x, y in points]
    edges = [tuple(map(min, vertices[i], vertices[j]))
             for i, j in combinations(range(20), 2)
             if sum(abs(a-b) for a, b in zip(points[i], points[j])) == 1]
    v, e, m = [len(set(ls)) for ls in (vertices, edges, vertices+edges)]
    return f'Distinct reports · vertices {v}/20 · edges {e}/31 · mixed {m}/51'


def test(page):
    page.evaluate("location.hash='grid-landmark-profiles'")
    page.wait_for_selector('#gridCells')
    for name, marks, hint in [('Top corners', [0, 4], 'boundary'),
                              ('Interior row', [5, 9], 'interior'),
                              ('Three corners', [0, 4, 19], 'unique'),
                              ('Empty grid', [], 'begin'),
                              ('Opposite corners', [0, 19], 'diagonal')]:
        page.select_option('#gridPreset', label=name)
        assert page.inner_text('#gridResult strong') == signatures(marks)
        assert hint in page.inner_text('#gridResult')
    page.locator('#gridCells button').nth(4).click()
    assert 'unique' in page.inner_text('#gridResult')
    rng = Random(855250)
    cases = [list(s) for k in range(3) for s in combinations(range(20), k)]
    cases.extend(rng.sample(range(20), rng.randrange(3, 21)) for _ in range(250))
    reports = page.evaluate("""cases => {
      const cells = document.querySelectorAll('#gridCells button');
      return cases.map(indices => {
        cells.forEach((b,i) => {
          if (indices.includes(i) !== (b.getAttribute('aria-pressed')==='true')) b.click();
        });
        return document.querySelector('#gridResult strong').textContent;
      });
    }""", cases)
    assert reports == list(map(signatures, cases))
    print(len(cases), 'grid configurations plus presets passed.')
    page.evaluate("location.hash='minimum-landmark-variance'")
    page.wait_for_selector('#varianceN')
    for n in range(3, 51):
        page.eval_on_selector('#varianceN', '(el,n)=>{el.value=n;el.dispatchEvent(new Event("input"))}', n)
        assert int(page.inner_text('#varianceOrder')) == n
        expected = 'Both tie' if n == 3 else 'path' if n in (4, 6, 8, 10) else 'cycle'
        assert expected in page.inner_text('#varianceWinner')
        p, c = 3*(n-2)/(n-1)**2, n/(n-1)**2 if n % 2 else 2*n/(n-2)**2
        assert abs(float(page.inner_text('#pathValue'))-p) < 0.0000051
        assert abs(float(page.inner_text('#cycleValue'))-c) < 0.0000051
    print('All 48 path and cycle comparisons passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('reader', type=Path, nargs='?',
                        default=Path(__file__).resolve().parents[1]/'docs/research.html')
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        tab = browser.new_page(offline=True, viewport={'width': 390, 'height': 860})
        errors = []
        tab.on('pageerror', lambda e: errors.append(str(e)))
        tab.set_default_timeout(120000)
        tab.set_content(args.reader.read_text(encoding='utf-8'), wait_until='domcontentloaded')
        test(tab)
        assert not errors, errors
        browser.close()
