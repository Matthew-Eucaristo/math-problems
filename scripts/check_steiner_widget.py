"""Exercise the embedded certificate offline, including a damaged negative control."""
from argparse import ArgumentParser
from base64 import b64encode
from pathlib import Path
from shutil import which
from struct import unpack_from
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def test(page, table, width):
    page.set_viewport_size({'width': width, 'height': 850})
    page.evaluate("location.hash='steiner-2047'")
    page.wait_for_selector('#tripleY')
    assert page.evaluate('document.documentElement.scrollWidth') <= width
    for a, b in [(1024, 1025), (2047, 2046), (1024, 2047), (1533, 1534),
                 (1783, 1784), (1925, 1926), (1987, 1988)]:
        y, z = sorted([a, b])
        index = (z-1024)*(z-1025)//2 + y-1024
        x, = unpack_from('<H', table, 2*index)
        page.fill('#tripleY', str(a))
        page.fill('#tripleZ', str(b))
        labels = page.locator('#tripleView span').all_text_contents()
        old = 11-x.bit_length()
        new = [1+sum(v >= bound for bound in (1534, 1784, 1926, 1988)) for v in (y, z)]
        assert labels == [f'{v}Color {c}' for v, c in
                          zip([x, y, z]*2, [old, *new, old, 11, 11])]
    for a, b in [(1024, 1024), (1023, 1024), (2047, 2048), (1050.5, 1051)]:
        page.fill('#tripleY', str(a))
        page.fill('#tripleZ', str(b))
        assert 'different whole numbers' in page.inner_text('#tripleView')
    page.click('#tripleTest')
    assert 'Passed.' in page.inner_text('#tripleStatus')
    with page.expect_download() as download:
        page.click('#tripleSave')
    assert download.value.path().read_bytes() == table
    print(width, 'px, labels, validation, full check and binary download passed.', flush=True)


def main():
    parser = ArgumentParser()
    parser.add_argument('page', type=Path, nargs='?', default=ROOT/'docs/research.html')
    html = parser.parse_args().page.read_text()
    table = (ROOT/'certificates/Steiner-2047-factors.bin').read_bytes()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(90000)
        page.set_content(html, wait_until='domcontentloaded')
        for width in (1280, 390):
            test(page, table, width)
        damaged = b64encode(bytes(2)+table[2:]).decode()
        page.goto('about:blank')
        page.set_content(html.replace(b64encode(table).decode(), damaged), wait_until='domcontentloaded')
        page.evaluate("location.hash='steiner-2047'")
        page.click('#tripleTest')
        assert 'Check failed.' in page.inner_text('#tripleStatus')
        assert not errors, errors
        print('Invalid first factor rejected.')
        browser.close()


if __name__ == '__main__':
    main()
