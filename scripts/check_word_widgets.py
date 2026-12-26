"""Compare both interactive word examples with independent Python computations."""
from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path
from shutil import which
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check_cycles(page, code):
    page.evaluate("location.hash='cycle-reflection'")
    page.wait_for_selector('#flipStart')
    for tail in ('23465','23546','23645','24536'):
        page.select_option('#flipStart', tail)
        # The theorem's Python code uses zero-based labels.
        words = ((0,)+tuple(map(int,tail)),(1,7))
        for _ in range(2):
            changed = code['flip'](words, (0,))
            tiles = page.locator('#flipTiles span').all_text_contents()
            for i,w in enumerate((words,changed)):
                assert list(map(int, tiles[i::2])) == [a+1 for a in w[0]]
            def pattern(w):
                selected = code['restrict'](w, range(1,7))
                return ''.join('('+''.join(str(v+1) for v in c)+')' for c in code['cycles'](selected))
            assert page.inner_text('#flipResult') == pattern(words)+' → '+pattern(changed)
            page.click('#flipStep')
            words = changed
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


def check_palindromes(page, code):
    page.evaluate("location.hash='shortest-palindrome-witness'")
    page.wait_for_selector('#palSize')
    total = 0
    for n in range(1,19):
        x,y = code['witness'](n)
        costs = code['direct'](x+y)
        rows = page.evaluate("""n=>{
          const set=(id,v)=>{
            const el=document.getElementById(id);
            el.value=v;el.dispatchEvent(new Event('input'));
          };
          set('palSize',n);
          const words=Array.from(document.querySelectorAll('#palWord span'),s=>s.textContent);
          const first=document.querySelector('#palWord b')?.textContent || '';
          const last=Number(document.getElementById('palCut').max);
          const spans=[];
          for(let i=0;i<=last;i++){
            set('palCut',i);
            const s=document.getElementById('palDetail').textContent;
            spans.push(i?s.split(' · ')[1].split(' | '):[]);
          }
          return {words,first,spans,ok:document.documentElement.scrollWidth<=innerWidth};
        }""",n)
        assert rows['ok'] and rows['first'] == x
        parts = rows['words']
        assert ''.join(parts) == y and len(parts) == 2*n-1
        assert all(p and p == p[::-1] for p in parts)
        assert len(rows['spans']) == len(costs)
        for i,parts in enumerate(rows['spans']):
            assert len(parts) == costs[i] and ''.join(parts) == (x+y)[:i]
            assert all(p and p == p[::-1] for p in parts)
            total += 1
    return total


def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    path = args.parse_args().page
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    ref = run_path(str(folder/'cycle-reflection'/'verify.py'))
    pal = run_path(str(folder/'shortest-palindrome-witness'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        page.set_default_timeout(150000)
        errors = []
        page.on('pageerror', lambda err: errors.append(str(err)))
        page.set_content(path.read_text(encoding='utf-8'), wait_until='domcontentloaded')
        for width in (1280,390):
            page.set_viewport_size({'width':width,'height':850})
            check_cycles(page,ref)
            count = check_palindromes(page,pal)
            print(width,'px, 8 reflections and',count,'prefix cuts including the empty prefix.')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    main()
