"""Replay the padding and partition examples against the Python proofs."""

import runpy
import shutil
from math import factorial
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAD = ROOT / "problems" / "quantified-roots" / "verify.py"
SLOTS = ROOT / "problems" / "chain-counts" / "verify.py"
READER = ROOT / "docs/research.html"


def check_padding(page, pad):
    page.evaluate("location.hash='q180'")
    page.click("#q180 .cta")
    page.wait_for_selector("#padWord")
    tests = 0
    for word in ("2143", "2341"):
        w = tuple(map(int, word))
        page.select_option("#padInput", word)
        for P, M in ((2, 4), (3, 3), (4, 2), (5, 5)):
            page.select_option("#padTarget", f"{P},{M}")
            cells = page.locator("#padWord span").evaluate_all(
                "xs=>xs.map(e=>[Number(e.firstChild.textContent),e.dataset.group,e.dataset.role,e.lastElementChild.innerText])"
            )
            out = pad["pad"](w, 2, P, M)
            assert [v for v, _, _, _ in cells] == list(out)
            assert [role for _, _, role, _ in cells] == ["input"] * 4 + ["fill"] * (
                2 * M - 4
            ) + ["low"] * (P - 2) + ["end"] * ((P - 2) * (M - 1))
            count = pad["partitions"](w, 2) * 2 ** (M - 2) * factorial(P - 2) ** (M - 1)
            if P * M <= 9:
                assert pad["partitions"](out, P) == count
            assert (
                page.inner_text("#padResult")
                == f"{count:,} partitions into {P} classes of length {M}."
            )
            if count:
                assert all("ABCDE"[int(g)] == letter for _, g, _, letter in cells)
                for j in range(P):
                    chain = [v for v, g, _, _ in cells if g == str(j)]
                    assert len(chain) == M and chain == sorted(chain)
            else:
                assert all(g == "" and letter == "·" for _, g, _, letter in cells)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            tests += 1
    page.evaluate("location.hash='q222'")
    page.click("#q222 .cta")
    page.wait_for_selector("#padWord")
    return tests


def check_counts(page, slots):
    page.evaluate("location.hash='q182'")
    page.click("#q182 .cta")
    page.wait_for_selector("#slotDemo")
    tests = 0
    for word in ("123456", "456123", "123654", "3412", "1234", "2341"):
        w = tuple(map(int, word))
        page.select_option("#slotInput", word)
        assert page.locator("#slotK option").nth(1).evaluate(
            "option=>option.disabled"
        ) == (len(w) == 4)
        if len(w) == 4:
            assert page.input_value("#slotK") == "2"
        for k in (2, 3) if len(w) == 6 else (2,):
            page.select_option("#slotK", str(k))
            m = len(w) // k
            rows = page.locator("#slotRows span").all_text_contents()
            count = slots["weighted"](w, k)
            assert len(rows) == count == slots["direct"](w, m)
            seen = set()
            for row in rows:
                parts = tuple(
                    sorted(tuple(map(int, s.split())) for s in row.split("/"))
                )
                assert len(parts) == k and parts not in seen
                assert sorted(x for part in parts for x in part) == sorted(w)
                for part in parts:
                    assert len(part) == m and sorted(part) == list(part) == sorted(
                        part, key=w.index
                    )
                seen.add(parts)
            label = "partition" if count == 1 else "partitions"
            assert (
                page.inner_text("#slotResult")
                == f"{count} {label} into {k} classes of length {m}."
            )
            weight = str(count * factorial(m) ** k) if count else "zero"
            assert page.inner_text("#slotReason").endswith(f"weight is {weight}.")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            tests += 1
    return tests


def check_tables(page):
    page.evaluate("location.hash='q178'")
    page.click("#q178 .cta")
    page.wait_for_selector("#hallGrid")
    cases = page.evaluate("""()=>{
      const input=document.querySelector('#hallTable');
      const counts=[];
      for(const option of input.options){
        input.value=option.value;
        input.dispatchEvent(new Event('change'));
        const cells=Array.from(document.querySelectorAll('#hallGrid div'),el=>el.textContent);
        if(document.documentElement.scrollWidth>innerWidth) throw Error('table overflow');
        counts.push([input.value,cells,document.querySelector('#hallCount').textContent]);
      }
      return counts;
    }""")
    seen = set()
    for label, cells, total in cases:
        a = tuple(map(int, label.split(",")))
        assert a not in seen and sum(a) == 15 and len(a) == 3
        seen.add(a)
        assert len(cells) == 6 and all(0 <= v <= 10 for v in a)
        for i, cell in enumerate(cells):
            row, column = divmod(i, 3)
            assert len(cell) == (10 - a[column] if row else a[column])
            assert set(cell) <= {"AB"[row], "CDE"[column]}
        assert all("".join(cells).count(x) == 6 for x in "ABCDE")
        assert total == "  ·  ".join(x + " = 6" for x in "ABCDE")
    assert len(seen) == 91
    return len(seen)


def run():
    pad = runpy.run_path(str(PAD))
    slots = runpy.run_path(str(SLOTS))
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=shutil.which("chromium"))
        page = browser.new_page(offline=True)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_default_timeout(90000)
        page.set_content(READER.read_text(), wait_until="domcontentloaded")
        for width in (390, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            a = check_padding(page, pad)
            b = check_counts(page, slots)
            c = check_tables(page)
            print(
                f"{width}px, {a} padding examples, {b} partition lists and {c} matching tables checked."
            )
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
