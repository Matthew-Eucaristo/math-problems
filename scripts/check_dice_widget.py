"""Verify all nine letter pairs and both swaps in the portable dice example."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright


def check(page):
    page.evaluate("location.hash='dice-density'")
    page.wait_for_selector('#diceRow')
    faces = [(2,3,5), (1,4,5), (1,3,6)]
    for i, j in product(range(3), repeat=2):
        page.select_option('#diceRow', str(i))
        page.select_option('#diceCol', str(j))
        x, y = faces[i], faces[j]
        assert page.locator('#diceGrid thead th').all_text_contents()[1:] == list(map(str,y))
        assert page.locator('#diceGrid tbody th').all_text_contents() == list(map(str,x))
        expected = ['Win' if a > b else 'Tie' if a == b else 'Loss' for a in x for b in y]
        assert page.locator('#diceGrid td').all_text_contents() == expected
        w = 3 + int(i != j)
        assert expected.count('Win') == w
        assert page.locator('#diceGrid .scoreWin').count() == w
        assert page.inner_text('#diceScore').startswith(f'{w} of 9 wins.')
    for crossed in (False, True, False):
        if page.get_attribute('#diceCross','aria-pressed') != str(crossed).lower():
            page.click('#diceCross')
        dest = ['110','201'][::-1 if crossed else 1]
        pairs = list(zip(['000','121'], dest))
        lines = page.locator('#diceSwap div').all_text_contents()
        assert [' '.join(line.split()) for line in lines] == [f'{x} → {y} +2 wins' for x,y in pairs]
        for k,(x,y) in enumerate(pairs):
            extra = [b for a,b in zip(x,y) if a != b]
            assert len(extra) == 2
            assert page.locator('#diceSwap div').nth(k).locator('b').all_text_contents() == extra
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('page', nargs='?', type=Path,
                        default=Path(__file__).resolve().parents[1]/'docs/research.html')
    html = parser.parse_args().page.read_text()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_content(html, wait_until='domcontentloaded')
        for width in (1280, 390):
            page.set_viewport_size({'width':width,'height':850})
            check(page)
            print(width, 'px, 81 comparisons and both exchange states passed.')
        browser.close()
        assert not errors, errors
