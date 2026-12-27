"""Check every displayed state against an independent sequential replay."""

import json
from argparse import ArgumentParser
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(page, n, plans):
    page.select_option("#stackSize", str(n))
    moves = [p for group in plans for p in group]
    page.click("#stackZoom")
    assert page.locator("#stackViewport").evaluate("e=>e.scrollWidth>e.clientWidth")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.click("#stackZoom")
    assert page.locator("#stackViewport").evaluate("e=>e.scrollWidth<=e.clientWidth+1")
    page.click("#stackFirst")
    page.click("#stackNext")
    assert page.input_value("#stackStep") == "1"
    page.click("#stackBack")
    assert page.input_value("#stackStep") == "0"
    result = page.evaluate(
        """moves => {
        const board = document.querySelector('#stackBoard'),
              slider = document.querySelector('#stackStep'),
              message = document.querySelector('#stackStatus'),
              labels = Array.from(board.querySelectorAll('text')),
              cells = Array.from(board.querySelectorAll('polygon'));
        const mass = labels.map(()=>1);
        let count = 0;
        for (let i=0;i<=moves.length;i++){
            slider.value = i;
            slider.dispatchEvent(new Event('input'));
            if (!message.textContent.startsWith('Move '+i+' of '+moves.length+' · '+(mass.length-i)+' stacks'))
                throw Error('counter at '+i);
            for (let j=0;j<mass.length;j++){
                if (labels[j].textContent!==String(mass[j]||'')) throw Error('pile '+j+' at '+i);
            }
            if (i<moves.length){
                const [a,b]=moves[i];
                if (cells[a].getAttribute('fill')!=='#fa7647' || cells[b].getAttribute('fill')!=='#176653')
                    throw Error('endpoints at '+i);
                if (!mass[a] || mass[b]<mass[a]) throw Error('illegal move');
                mass[b]+=mass[a];mass[a]=0;
            }
            count++;
        }
        return [count,mass.length,mass.filter(Boolean).length];
    }""",
        moves,
    )
    assert result == [len(moves) + 1, n * n, len(plans)]
    page.click("#stackFirst")
    page.click("#stackEnd")
    assert page.input_value("#stackStep") == str(len(moves))
    page.select_option("#stackMode", "tips")
    assert not page.is_visible("#stackControls")
    counts = {23: [7327, 984, 0], 24: [10967, 1205, 653, 0], 29: [1252, 1876, 1008, 0]}
    if n in counts:
        assert page.is_visible("#stackBands")
        for width, remaining in enumerate(counts[n], 4 if n == 29 else 3):
            page.select_option("#stackWidth", str(width))
            assert (
                page.inner_text("#stackStatus")
                == f"Width {width} · {remaining:,} surviving {'trace pairs' if n == 29 else 'corner profiles'}"
            )
            for axis in range(3):
                page.select_option("#stackSide", str(axis))
                fills = page.locator("#stackBoard polygon").evaluate_all(
                    "xs=>xs.map(x=>x.getAttribute('fill'))"
                )
                for r in range(n):
                    for j in range(2 * r + 1):
                        x = (n - r - 1, j // 2, r - (j + 1) // 2)
                        if max(x) >= n - (14 if n == 29 else 11):
                            want = ["#86ceba", "#fbc786", "#a9bfee"][x.index(max(x))]
                        else:
                            want = "#e98068" if x[axis] < width else "#f5f4ed"
                        assert fills[r * r + j] == want
    else:
        assert not page.is_visible("#stackBands")
        fills = page.locator("#stackBoard polygon").evaluate_all(
            "xs=>xs.map(x=>x.getAttribute('fill'))"
        )
        for r in range(n):
            for j in range(2 * r + 1):
                a, b, c = n - r - 1, j // 2, r - (j + 1) // 2
                if n == 17:
                    cols = (a >= 10, b >= 10, c >= 10, r >= 15)
                else:
                    cols = (a >= 14, b >= 13, c >= 13, b >= 10 or c >= 10)
                want = next(
                    col
                    for ok, col in zip(
                        cols + (True,),
                        ("#86ceba", "#fbc786", "#a9bfee", "#e98068", "#f5f4ed"),
                    )
                    if ok
                )
                assert fills[r * r + j] == want
    page.select_option("#stackMode", "moves")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "html", nargs="?", type=Path, default=ROOT / "docs/research.html"
    )
    html = parser.parse_args().html.read_text()
    data = json.loads(
        (ROOT / "problems" / "triangular-stacks" / "moves.json").read_text()
    )
    assert {key: sum(map(len, plans)) for key, plans in data.items()} == {
        "17": 247,
        "22": 417,
        "23": 456,
        "24": 497,
        "29": 728,
    }
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=which("chromium"))
        page = b.new_page(offline=True)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_default_timeout(120000)
        page.set_content(html, wait_until="domcontentloaded")
        page.evaluate("location.hash='q18'")
        page.click("#q18 .cta")
        page.wait_for_selector("#stackDemo")
        for width in (1280, 390):
            page.set_viewport_size({"width": width, "height": 880})
            for key, plans in data.items():
                check(page, int(key), plans)
            print(
                width,
                "px, 2,350 board states and 35 region diagrams matched.",
                flush=True,
            )
        assert not errors, errors
        b.close()
