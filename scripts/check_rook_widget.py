"""Test the live controls of the slow-coloring example offline."""
from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def verify(page, code):
    page.evaluate("location.hash='slow-claw-free'")
    page.wait_for_selector('#rookBoard button')
    assert page.inner_text('#rookReply').startswith('Take A4, B2, C1. 6 marks.')
    page.click('#rookReset')
    page.click('#rookClear')
    assert page.is_disabled('#rookGo')
    # Gray order toggles exactly one button for every nonempty set of marks.
    states = page.evaluate("""() => {
        const buttons=Array.from(document.querySelectorAll('#rookBoard button'));
        let old=0,out=[];
        for(let i=1;i<4096;i++){
            const mask=i^(i>>1);
            buttons[Math.log2(old^mask)].click();
            old=mask;
            const read=attr=>buttons.reduce((m,b,j)=>m|(b.getAttribute(attr)==='true'?1<<j:0),0);
            out.push([read('aria-pressed'),read('data-reply'),
                document.getElementById('rookReply').textContent]);
        }
        return out;
    }""")
    assert set(s[0] for s in states) == set(range(1,4096))
    schedule = [sum(1 << (4*i+(i+t)%4) for i in range(3)) for t in range(4)]
    adj = tuple(sum(1 << j for j in range(12) if i != j and
                    (i//4 == j//4 or i%4 == j%4)) for i in range(12))
    for choices, take, text in states:
        expected, plan, _ = code['sweep'](adj, schedule, choices)
        assert take == expected and take and (take & ~choices) == 0
        assert code['independent'](adj, take)
        new = code['price'](plan)
        assert new + choices.bit_count() <= 30
        assert text.endswith(f'{choices.bit_count()} marks. The plan drops from 30 to {new}, saving {30-new}.')
    page.click('#rookReset')
    page.click('#rookTrace summary')
    assert page.locator('#rookRows tr').count() == 4
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.click('#rookGo')
    assert page.inner_text('#rookBudget') == 'Scored 6 / 30 · Plan cost 22'
    assert page.locator('#rookBoard button:disabled').count() == 3
    page.click('#rookReset')
    points = 0
    for k in range(4):
        page.click('#rookAll')
        assert page.locator('#rookBoard [data-reply=true]').count() == 3
        page.click('#rookGo')
        points += 12-3*k
        assert page.inner_text('#rookBudget') == f'Scored {points} / 30 · Plan cost {30-points}'
    assert 'Finished with 30 points.' in page.inner_text('#rookReply')
    assert page.is_disabled('#rookGo') and page.is_disabled('#rookAll')
    page.click('#rookReset')
    page.click('#rookTrace summary')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    html = parser.parse_args().page.read_text()
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    code = run_path(str(folder/'slow-claw-free'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until='domcontentloaded')
        for width in (1280, 390):
            page.set_viewport_size({'width':width,'height':850})
            verify(page, code)
            print(width, 'px, 4095 markings and a complete 30-point game passed.', flush=True)
        browser.close()
        assert not errors, errors
