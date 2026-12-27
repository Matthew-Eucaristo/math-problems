"""Compare every interaction to the inversion graph of the offline example."""

import runpy
import shutil
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "problems" / "mixed-staircase" / "verify.py"
READER = ROOT / "docs/research.html"


def check(page, source, k):
    page.select_option("#stairK", str(k))
    m, blocks = source["blocks"](k)
    pos, val = source["orders"](blocks)
    ranks = {u: i for i, u in enumerate(val)}
    target = {}
    for i, b in pos:
        u = (i, b)
        conflicts = [
            v for v in pos if (pos.index(u) - pos.index(v)) * (ranks[u] - ranks[v]) < 0
        ]
        target[f"{i}/{b}"] = [blocks[u], sorted(f"{j}/{c}" for j, c in conflicts)]
    assert page.inner_text("#stairSize") == f"{m:,} per row · {m * k:,} entries"
    results = page.evaluate("""()=>{
      const cells=[...document.querySelectorAll('#stairGrid button')];
      const key=c=>c.dataset.i+'/'+c.dataset.b;
      const result={};
      for(const c of cells){
        c.click();
        const bad=cells.filter(v=>v.classList.contains('clash'));
        const pressed=cells.filter(v=>v.getAttribute('aria-pressed')==='true');
        if(pressed.length!==1 || pressed[0]!==c)throw Error('selection');
        if(c.classList.contains('odd')!==(Math.abs(+c.dataset.b)%2===1))throw Error('side');
        const sum=bad.reduce((s,v)=>s+Number(v.textContent),0);
        if(!document.querySelector('#stairInfo').textContent.endsWith('('+sum.toLocaleString('en-US')+' entries)'))throw Error('total');
        result[key(c)]=[Number(c.textContent),bad.map(key).sort()];
      }
      return result;
    }""")
    assert results == target
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    return len(target)


def run():
    source = runpy.run_path(str(SOURCE))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=shutil.which("chromium"))
        page = b.new_page(offline=True)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_default_timeout(90000)
        page.set_content(READER.read_text(), wait_until="domcontentloaded")
        page.evaluate("location.hash='q221'")
        page.click("#q221 .cta")
        page.wait_for_selector("#stairDemo")
        assert page.input_value("#stairK") == "4"
        for width in (390, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            count = sum(check(page, source, k) for k in range(3, 7))
            print(
                f"{width}px, {count} blocks and every inversion neighborhood verified."
            )
        assert not errors, errors
        b.close()


if __name__ == "__main__":
    run()
