"""Compare every displayed tree with the construction in the order-13 example."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from runpy import run_path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def verify(page, code):
    G, S, initial = code['example']()
    transferred = {v: N.copy() for v, N in initial.items()}
    for child in (1, 5):
        code['cut'](transferred, 4, child)
        code['edge'](transferred, 0, child)
    final = code['finish'](G, S, {v: N.copy() for v, N in initial.items()}, Counter())
    page.evaluate("location.hash='ore-odd-tree'")
    page.wait_for_selector('#oreSteps')
    for i in [0, 1, 2, 1, 0]:
        expected = [initial, transferred, final][i]
        page.locator('#oreSteps button').nth(i).click()
        assert page.locator('#oreSteps [aria-pressed=true]').count() == 1
        screen = page.locator('#oreTree').evaluate("""svg=>({
          edges:[...svg.querySelectorAll('line')].map(e=>e.dataset.edge),
          nodes:[...svg.querySelectorAll('[data-vertex]')].map(e=>
           [+e.dataset.vertex,+e.dataset.degree,!!e.querySelector('circle')]),
          description:svg.getAttribute('aria-label')
        })""")
        T = {}
        for name in screen['edges']:
            code['edge'](T, *map(int, name.split('-')))
        assert T == expected
        code['check'](G, S, T)
        assert screen['nodes'] == [[v, len(T.get(v, ())), v in S] for v in range(13)]
        omitted = G.keys() - T.keys()
        linked = sum(len(N) == 1 and bool(G[v] & omitted) for v, N in T.items())
        assert page.inner_text('#oreStats').startswith(f'{len(T)} of 13 vertices · {linked} leaves')
        assert page.inner_text('#oreDetail') == screen['description']
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    html = parser.parse_args().page.read_text()
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    code = run_path(str(folder/'ore-odd-tree'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until='domcontentloaded')
        for width in (1280, 390):
            page.set_viewport_size({'width': width, 'height': 850})
            verify(page, code)
            print(width, 'px, three trees matched the constructor and degree checks.', flush=True)
        browser.close()
        assert not errors, errors
