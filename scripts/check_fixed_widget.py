"""Compare the 360 offline Q219 displays with the arithmetic example file."""
from argparse import ArgumentParser
import json
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(page, data):
    result = page.evaluate("""() => {
      const [r,pair,op,t]=[...document.querySelectorAll('#fixedChoices select')];
      const out={};
      function letters(block){
        return [...block.querySelectorAll('span')].map(chip=>{
          const [ch,n]=chip.textContent.split(' × ');
          return ch.repeat(n||1);
        }).join('');
      }
      for(const a of r.options) for(const b of pair.options)
        for(const c of op.options) for(const d of t.options){
          const key=[a,b,c,d].map(el=>el.value);
          [r.value,pair.value,op.value,t.value]=key;
          t.dispatchEvent(new Event('change',{bubbles:true}));
          const words=[...document.querySelectorAll('#fixedWords>div')].map(row=>({
            sign:row.querySelector('b').textContent.endsWith('positive')?1:-1,
            prefix:letters(row.querySelector('.prefix')),
            period:letters(row.querySelector('.period'))
          }));
          out[key.join(' ')]=[document.querySelector('#fixedVerdict').textContent,words];
        }
      return out;
    }""")
    assert set(result) == set(data)
    for k, v in data.items():
        verdict = 'Yes' if v['yes'] else 'No'
        assert result[k] == [f"{verdict} · {v['states']} reachable states examined", v.get('words', [])], k
    for element, value in [('fixedPair', 'EE'), ('fixedOp', 'product'), ('fixedT', '2/11')]:
        page.select_option('#'+element, value)
    for r, expected in [(2, 'Yes'), (3, 'No')]:
        page.select_option('#fixedR', str(r))
        assert page.inner_text('#fixedVerdict').startswith(expected)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('html', nargs='?', type=Path, default=ROOT/'docs/research.html')
    html = parser.parse_args().html.read_text()
    data = json.loads((ROOT/'problems'/'fixed-parity'/'examples.json').read_text())
    assert len(data) == 360
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        page.set_default_timeout(120000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_content(html, wait_until='domcontentloaded')
        page.evaluate("location.hash='q219'")
        page.click('#q219 .cta')
        page.wait_for_selector('#fixedDemo')
        for width in (1280, 390):
            page.set_viewport_size({'width': width, 'height': 850})
            check(page, data)
            print(width, 'px, 360 verdicts, signs and periodic words matched.')
        assert not errors, errors
        browser.close()
