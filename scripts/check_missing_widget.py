"""Compare every displayed missing color with the constructed edge coloring."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
from runpy import run_path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(page, width, source):
    page.set_viewport_size({"width": width, "height": 850})
    count = 0
    for m, n in product((5, 7, 9), repeat=2):
        vertex, edges = source['construct'](m, n)
        source['validate'](m, n, False, vertex, edges)
        seen = {p: {color} for p, color in vertex.items()}
        for (u, v), color in edges.items():
            seen[u].add(color)
            seen[v].add(color)
        palette = set(range((m-1)*(n-1)+2))
        expected = []
        for p in sorted(seen):
            missing, = palette-seen[p]
            expected.append('★' if missing == m else str(missing))
        page.select_option('#missingM', str(m))
        page.select_option('#missingN', str(n))
        cells = page.locator('#missingGrid button')
        assert cells.all_text_contents() == expected
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        # Each selection must mark exactly its non-neighbors and shared misses.
        cells.evaluate_all("""(cells,n)=>{
          for(let i=0; i<cells.length; ++i){
            cells[i].click();
            cells.forEach((b,k)=>{
              const shared=cells[i].textContent===b.textContent;
              const adjacent=i%n!==k%n && Math.floor(i/n)!==Math.floor(k/n);
              if ((shared && adjacent) || b.classList.contains('shared')!==shared ||
                  b.classList.contains('aligned')!==(!adjacent && !shared) ||
                  b.getAttribute('aria-pressed')!==String(i===k)) throw Error([n,i,k]);
            });
          }
        }""", n)
        count += len(expected)
    print(width, 'px,', count, 'cells and selections agree with full edge colorings.')


def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    path = args.parse_args().page
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    source = run_path(str(folder/'odd-clique-products'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        page.set_default_timeout(150000)
        errors = []
        page.on('pageerror', lambda err: errors.append(str(err)))
        page.set_content(path.read_text(encoding='utf-8'), wait_until='domcontentloaded')
        page.evaluate("location.hash='odd-clique-products'")
        page.wait_for_selector('#missingM')
        for width in (1280, 390):
            check(page, width, source)
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    main()
