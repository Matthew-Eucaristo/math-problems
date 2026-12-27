"""Replay the seven- and nine-row cylinders in an offline browser, including the seam."""

import json
from argparse import ArgumentParser
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def seven(m):
    # Build a separate list of sizes by peeling off a seven until 2..8 remain.
    parts = []
    remaining = m
    while remaining > 8:
        parts.append(7)
        remaining -= 7
    parts.extend(
        {2: [2], 3: [3], 4: [2, 2], 5: [3, 2], 6: [2, 2, 2], 7: [7], 8: [8]}[remaining]
    )
    return parts


def model(m, h, blocks):
    # Independent explicit table of block orders for the 24 choices.
    nine = [
        [2],
        [3],
        [2, 2],
        [5],
        [2, 2, 2],
        [2, 5],
        [8],
        [9],
        [2, 8],
        [9, 2],
        [12],
        [2, 9, 2],
        [9, 5],
        [9, 2, 2, 2],
        [2, 9, 5],
        [9, 8],
        [9, 9],
        [2, 9, 8],
        [9, 9, 2],
        [12, 9],
        [2, 9, 9, 2],
        [9, 9, 5],
        [12, 12],
        [2, 9, 9, 5],
    ]
    parts = seven(m) if h == 7 else nine[m - 2]
    assert sum(parts) == m
    total = 2 * h * m
    offset = 0
    moves = []
    groups = [None] * total
    k = 0
    for z, n in enumerate(parts):
        for plan in blocks[str(n)]:
            for x, y in plan:
                i, j = (x + offset) % total, (y + offset) % total
                a, b = sorted((i, j))
                assert b - a in (h, total - h) or (
                    b - a == 1 and a % 2 == 1 and a // h == b // h
                )
                moves.append([i, j])
                for u in (i, j):
                    assert groups[u] in (None, [z, k])
                    groups[u] = [z, k]
            k += 1
        offset += 2 * h * n
    expected = (13 * m + 6) // 7 if h == 7 else (7 * m + 2) // 3 + int(m in (3, 6, 15))
    assert k == expected and len(moves) + k == total
    assert all(groups)
    return groups, moves


TEST = """({m,h,groups,moves})=>{
 const $=id=>document.getElementById(id);
 const cells=Array.from($('cylBoard').querySelectorAll('polygon'));
 const labels=Array.from($('cylBoard').querySelectorAll('text'));
 const slider=$('cylStep'), total=2*h*m, mass=Array(total).fill(1);
 const check=(v,msg)=>{if(!v)throw new Error('m='+m+', '+msg)};
 check(cells.length===total && labels.length===total,'board size');
 check(+slider.max===moves.length,'slider range');
 for(let i=0;i<total;i++){
    check(+cells[i].dataset.block===groups[i][0] && +cells[i].dataset.pile===groups[i][1],'cell '+i);
 }
 const select=$('cylColor');
 select.value='pile';
 select.dispatchEvent(new Event('change'));
 for(let i=0;i<total;i++){
   for(const delta of [1,h]){
     if(delta===1 && (i%2===0 || i%h===h-1))continue;
     const j=(i+delta)%total;
     if(groups[i][1]!==groups[j][1])
       check(cells[i].getAttribute('fill')!==cells[j].getAttribute('fill'),'color collision '+i);
   }
 }
 select.value='block';
 select.dispatchEvent(new Event('change'));
 for(let step=0;step<=moves.length;step++){
   if(step){
     const [a,b]=moves[step-1];
     check(mass[a]>0 && mass[b]>=mass[a],'illegal transfer '+step);
     mass[b]+=mass[a];mass[a]=0;
   }
   slider.value=step;
   slider.dispatchEvent(new Event('input'));
   for(let i=0;i<total;i++)check(+labels[i].textContent===mass[i],'cell '+i+' at '+step);
   const result=$('cylResult').textContent;
   check(result.startsWith((total-step)+' stacks · minimum '+(total-moves.length)+' · '),'output '+step);
   check($('cylStart').disabled===(step===0) && $('cylEnd').disabled===(step===moves.length),'buttons');
 }
 return moves.length+1;
}"""


def run(html, blocks):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page(offline=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until="domcontentloaded")
        page.evaluate("location.hash='q25'")
        page.click("#q25 .cta")
        page.wait_for_selector("#cylDemo")
        options = page.locator("#cylM option").all_text_contents()
        assert list(map(int, options)) == list(range(2, 26))
        for width in (1280, 390):
            page.set_viewport_size({"width": width, "height": 880})
            for h in (9, 7):
                page.select_option("#cylH", str(h))
                count = 0
                for m in range(2, 26):
                    groups, moves = model(m, h, blocks[h])
                    page.select_option("#cylM", str(m))
                    assert ("extra stack suffices" in page.inner_text("#cylWhy")) == (
                        h == 9 and m in (3, 6, 15)
                    )
                    count += page.evaluate(
                        TEST, {"m": m, "h": h, "groups": groups, "moves": moves}
                    )
                page.select_option("#cylM", "15")
                assert page.inner_text("#cylParts") == (
                    "7 + 8 columns · 13 + 15 stacks"
                    if h == 7
                    else "9 + 2 + 2 + 2 columns · 21 + 5 + 5 + 5 stacks"
                )
                page.click("#cylNext")
                assert page.input_value("#cylStep") == "1"
                page.click("#cylBack")
                assert page.input_value("#cylStep") == "0"
                page.click("#cylEnd")
                assert page.input_value("#cylStep") == ("182" if h == 7 else "234")
                page.select_option("#cylColor", "pile")
                assert (
                    page.locator("#cylBoard polygon").evaluate_all(
                        "xs=>new Set(xs.map(x=>x.getAttribute('fill'))).size"
                    )
                    >= 7
                )
                page.click("#cylZoom")
                assert page.locator("#cylWindow").evaluate(
                    "e=>e.scrollWidth>e.clientWidth"
                )
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.click("#cylZoom")
                assert page.locator("#cylWindow").evaluate(
                    "e=>e.scrollWidth<=e.clientWidth+1"
                )
                page.click("#cylStart")
                assert page.input_value("#cylStep") == "0"
                page.select_option("#cylColor", "block")
                print(
                    f"{width} px, height {h}, {count:,} board states, 24 circumferences and both color modes passed.",
                    flush=True,
                )
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "html", nargs="?", type=Path, default=ROOT / "docs/research.html"
    )
    run(
        parser.parse_args().html.read_text(),
        {
            h: json.loads((ROOT / "problems" / "cylinder-weights" / file).read_text())
            for h, file in [(7, "blocks.json"), (9, "nine.json")]
        },
    )
