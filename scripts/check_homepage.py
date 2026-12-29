"""Run with Python 3.10+, Playwright, Chromium and a full Git checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import re
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
docs = root / 'docs'


def read(name):
    return json.loads((docs / name).read_text())


records = read('records.json')
questions = read('questions.json')['questions']
cases = read('../problems/empirical-series/cases.json')
assert read('series-index.json') == [
    {k: row[k] for k in ('id', 'source', 'group', 'author')} for row in cases
]
cards = {'q'+str(q['number']): q['status'] for q in questions}
cards.update({c['id']: 'Identity' for c in cases})
ids = set(re.findall(' id="([^"]+)"', (docs / 'research.html').read_text()))
assert cards.keys() <= ids
paths = [(r.get('revision') or 'HEAD') + ':problems/' + r['slug'] + '/' + f
         for r in records for f in r['files']]
objects = subprocess.check_output(['git', 'cat-file', '--batch-check'], cwd=root,
                                  text=True, input='\n'.join(paths)+'\n')
for path, result in zip(paths, objects.splitlines(), strict=True):
    assert ' blob ' in result, path
print(len(paths), 'source file references resolved in Git')


def serve(route):
    url = urlsplit(route.request.url)
    assert url.netloc == 'test.invalid'
    path = docs / (url.path[1:] or 'index.html')
    assert path.is_file(), path
    route.fulfill(path=path)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=shutil.which('chromium'))
    page = b.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.route('**/*', serve)
    home = 'https://test.invalid/'
    reading = read('leads.json')
    leads = reading['leads']
    expected = [
        f"https://arxiv.org/pdf/{x['paper']}v{reading['papers'][x['paper']]['version']}#page={x['page']}"
        for x in leads
    ]
    for width in (1280, 390):
        page.set_viewport_size({'width': width, 'height': 860})
        page.goto(home)
        page.click('a[href="leads.html"]')
        page.wait_for_selector('article')
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        assert page.locator('article .source a').evaluate_all('xs=>xs.map(x=>x.href)') == expected
        visible = page.locator('article:not([hidden])')
        assert visible.count() == len(leads)
        page.select_option('#area', 'G')
        page.select_option('#method', 'F')
        assert visible.count() == sum(x['area']=='G' and x['method']=='F' for x in leads)
        page.fill('input[type=search]', 'no-such-paper')
        assert visible.count() == 0
        page.click('.counter button')
        page.fill('input[type=search]', leads[0]['paper'])
        assert visible.count() == sum(x['paper']==leads[0]['paper'] for x in leads)
        page.goto(home+'leads.html#'+leads[-1]['id'])
        assert page.locator('article:target').is_visible()
        page.goto(home)
        page.wait_for_selector('.catalog')
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        for status in ['Answer', 'Partial', 'Identity', 'Open', 'All']:
            page.click(f'[data-status="{status}"]')
            actual = page.locator('.entry').evaluate_all('xs=>xs.map(x=>x.getAttribute("href"))')
            assert sorted(actual) == sorted('explore/'+key+'.html' for key, s in cards.items()
                                            if status in (s, 'All'))
        for release in read('questions.json')['releases']:
            numbers = sorted(q['number'] for q in questions if q.get('round')==release['round'])
            assert numbers == list(range(numbers[0],numbers[-1]+1))
            assert release['range'] == f'Q{numbers[0]}-Q{numbers[-1]}'
            page.click(f'#summary a[href*="{release["range"]}"]')
            page.wait_for_selector('.catalog')
            assert set(page.locator('.entry').evaluate_all('xs=>xs.map(x=>x.getAttribute("href"))')) == {
                f'explore/q{i}.html' for i in numbers}
        page.fill('#search', 'Q323-Q337')
        page.click('[data-status="Partial"]')
        assert page.locator('.entry').get_attribute('href') == 'explore/q330.html'
        page.click('[data-status="All"]')
        for query, target in [('Q178', 'q178'), ('Q222', 'q222'), ('Q180', 'q180'), ('Q182', 'q182'),
                              ('Q221', 'q221'), ('Q220', 'q220'), ('Q13', 'q13'), ('Q218', 'q218'), ('Q219', 'q219'),
                              ('Q124', 'q124'), ('Q085', 'q85'), ('Q136', 'q175'),
                              ('Q137', 'q177'), ('A389066', 'A389066')]:
            page.fill('#search', query)
            assert page.locator('.entry').get_attribute('href') == 'explore/'+target+'.html'
        page.reload()
        page.wait_for_selector('.catalog')
        assert page.locator('.entry').count() == 1
        page.click('#clear')
        page.click('#notes-view')
        assert page.locator('.entry').count() == len(records)
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        page.click('[data-filter="Verified"]')
        assert page.locator('.entry').count() == sum(bool(r.get('theorem')) for r in records)
        for target in ('exactBudget', 'board', 'fullRook', 'cartesian'):
            page.fill('#search', 'SlowColor.'+target)
            assert page.locator('.entry').get_attribute('href') == '#slow-claw-free'
        page.goto(home+'?filter=New')
        page.wait_for_selector('.entry')
        assert page.locator('.entry').count() == sum(
            bool(r.get('theorem')) and r.get('edition') == 'December 2026' for r in records)
        page.goto(home+'#four-pair-path')
        page.wait_for_selector('dialog[open]')
        assert page.locator('dialog a[href="research.html#four-pair-path"]').count()
        page.click('#close')
        links = page.evaluate("""()=>records.map(r=>{
          const a=document.createElement('article');
          showRecord(a,r);
          return Array.from(a.querySelectorAll('a'),x=>x.getAttribute('href'));
        })""")
        for record, targets in zip(records, links, strict=True):
            key = record['slug']
            for f in record['files']:
                embedded = key + '-' + f
                if embedded in ids:
                    assert 'research.html#'+embedded in targets
                else:
                    rev = record.get('revision') or 'main'
                    assert f'https://github.com/Matthew-Eucaristo/math-problems/blob/{rev}/problems/{key}/{f}' in targets, (key,f,rev,targets)
            assert any(t.startswith('explore/') for t in targets)
            assert all((docs/t).is_file() for t in targets if t.startswith('explore/'))
            assert all(t.split('#')[1] in ids for t in targets if t.startswith('research.html#'))
        print(width, 'px, all status filters, aliases, legacy routes and note links passed')
    page.goto(home+'research.html#four-pair-path', timeout=150000)
    page.wait_for_selector('#bagChoices')
    for width in (1280, 390):
        page.set_viewport_size({'width': width, 'height': 860})
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        page.click('#reusePair')
        assert 'Fails' in page.inner_text('#bagVerdict')
        page.locator('#bagChoices button').nth(15).click()
        assert 'Appears once' in page.inner_text('#bagVerdict')
        page.click('#freshPair')
        assert 'Appears once' in page.inner_text('#bagVerdict')
    page.goto(home+'research.html#triangular-stacks', timeout=150000)
    page.wait_for_selector('#stackSize')
    board_sizes = read('../problems/triangular-stacks/moves.json')
    assert page.locator('#stackSize option').evaluate_all('xs=>xs.map(x=>x.value)') == list(board_sizes)
    for value in board_sizes:
        page.locator('#stackSize').select_option(value)
        assert f'Triangle with {value} rows.' in page.locator('#stackBoard').get_attribute('aria-label')
    page.goto(home+'research.html#index', timeout=150000)
    page.wait_for_selector('#round')
    for batch in read('questions.json')['releases']:
        page.locator('#round').select_option(str(batch['round']))
        actual = page.locator('#cards > section.card:not([hidden])').evaluate_all("xs=>xs.map(x=>x.id)")
        assert set(actual) == {'q'+str(q['number']) for q in questions if q.get('round')==batch['round']}
    print('All board sizes and round filters passed.')
    assert not errors, errors
    print('Both path colorings passed at both sizes.')
    b.close()
