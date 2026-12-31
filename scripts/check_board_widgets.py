"""Check the 150 illustrated recurrences with local Chromium and Playwright."""
import csv
import json
from pathlib import Path
import runpy
import shutil
from urllib.parse import urlsplit
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
docs = root / 'docs'
guides = runpy.run_path(str(root / 'scripts/strip_guides.py'))
lib = guides['lib']
data = json.loads((docs / 'questions.json').read_text())
cards = [q for q in data['questions'] if q['slug'] == guides['SLUG']]
assert sorted(cards, key=lambda q: q['number']) == [q for q, _ in guides['cards']]
base = 'https://test.invalid/'


def serve(route):
    url = urlsplit(route.request.url)
    assert url.netloc == 'test.invalid'
    route.fulfill(path=docs / (url.path[1:] or 'index.html'))


def counts(bits, rows, cols, rule):
    grid = [bits[i:i + cols] for i in range(0, rows*cols, cols)]
    marks = []
    for x in range(rows):
        for y in range(cols):
            n = sum((grid[x][y] != grid[x+dx][y+dy]) == rule['different']
                    for dx, dy in lib['moves'](rule)
                    if 0 <= x+dx < rows and 0 <= y+dy < cols)
            marks.append(('' if n in rule['allowed'] else '×')+str(n))
    return marks


exercise = """strip => {
    const buttons = [...strip.querySelectorAll('[data-bit]')];
    const read = () => [buttons.map(b=>b.dataset.bit).join(''),
        buttons.map(b=>b.querySelector('small').textContent),
        strip.querySelector('output').textContent];
    const initial = read();
    buttons[0].click();
    if (!buttons[0].disabled || read()[0] !== initial[0]) throw Error('Corner changed');
    buttons[1].click();
    const flipped = read();
    strip.querySelector('[data-restore]').click();
    const restored = read();
    strip.querySelector('summary').click();
    const input = strip.querySelector('input');
    const values = Array.from({length:100}, (_,i)=>{
        input.value=i+1;
        input.dispatchEvent(new Event('input',{bubbles:true}));
        return strip.querySelector('.stripvalue').textContent;
    });
    const jumps = [...strip.querySelectorAll('button[data-jump]')].map(b=>{
        b.click();
        return strip.querySelector('[data-residue]').textContent;
    });
    return {initial, flipped, restored, values, jumps, afterJump:read(), formula:strip.querySelector('details').open};
}"""


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page()
    page.route('**/*', serve)
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    paths = {f"explore/q{q['number']}.html" for q in cards}
    for width in (390, 1280):
        page.set_viewport_size(dict(width=width, height=850))
        page.goto(base)
        assert page.locator('#summary a[href="binary-boards.zip"]').count() == 1
        page.locator('#summary a[href*="binary+boards"]').click()
        page.wait_for_selector('#results .entry')
        assert set(page.locator('#results .entry').evaluate_all(
            'links=>links.map(a=>a.getAttribute("href"))')) == paths
    for q in cards:
        key = q['id']
        rule = lib['parse'](guides['sources'][key])
        _, _, examples = lib['examples'](guides['sources'][key])
        rows, cols = len(examples[0]), len(examples[0][0])
        bits = ''.join(examples[0])
        alt = '0'+str(1-int(bits[1]))+bits[2:]
        page.goto(base+f"explore/q{q['number']}.html")
        source = page.locator('a[href*="raw.githubusercontent.com/oeis/"]').get_attribute('href')
        assert source.endswith(f'/seq/{key[:4]}/{key}.seq'), key
        result = page.locator('.strip').evaluate(exercise)
        assert result['formula'] and result['initial'] == result['restored'], key
        for state, target in [('initial', bits), ('flipped', alt)]:
            marks = counts(target, rows, cols, rule)
            bad = sum(mark.startswith('×') for mark in marks)
            label = (f'{bad} cells fail.' if bad > 1 else '1 cell fails.' if bad
                     else f'All {len(bits)} cells pass.')
            assert result[state] == [target, marks, label], key
        assert result['afterJump'] == result['initial']
        cert = guides['results'][key]
        residues = []
        for n in (1000, 10**12):
            residue = lib['extract'](n, cert['numerator'], [1]+[-v for v in rule['lag']], 10**9+7)
            residues.append(f'a({n:,}) mod 1,000,000,007 = {residue}')
        assert result['jumps'] == residues, (key, result['jumps'], residues)
        reference = lib['count'](rule, 100)
        assert result['values'] == [f'a({n}) = {reference[n]}' for n in range(1,101)], key
        for width in (390, 1280):
            page.set_viewport_size(dict(width=width, height=850))
            assert page.evaluate('document.documentElement.scrollWidth') <= width, (width, key)
    with ZipFile(docs/'binary-boards.zip') as z:
        assert z.testzip() is None
        for f in ('README.md','count.py','verify.py','reverse.mjs','sources.txt','results.json'):
            assert z.read(f) == (guides['folder']/f).read_bytes(), f
        assert [r['OEIS'] for r in csv.DictReader(z.read('index.csv').decode().splitlines())] == [
            q['id'] for q in cards]
        offline = browser.new_page(offline=True, viewport=dict(width=390,height=850))
        offline.on('pageerror', lambda err: errors.append(str(err)))
        offline.set_content(z.read('index.html').decode())
        assert offline.locator('.case .strip').count() == 150
        for n in (263, 272, 437):
            offline.click(f'a[href="#q{n}"]')
            strip = offline.locator(f'#q{n}[open] .strip')
            strip.locator('input').press('End')
            q = next(q for q in cards if q['number'] == n)
            rule = lib['parse'](guides['sources'][q['id']])
            assert strip.locator('.stripvalue').inner_text() == f"a(100) = {lib['count'](rule,100)[100]}"
        assert offline.evaluate('document.documentElement.scrollWidth') <= 390
        offline.close()
    assert not errors, errors
    browser.close()
print('Verified 150 boards, flips, resets, 15,000 counts, 300 large-index residues, expanded formulas and catalog links.')
