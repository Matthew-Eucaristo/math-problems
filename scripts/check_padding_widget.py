"""Verify the profile explorer, padding and partition examples."""

import hashlib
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


def check_lengths(page, full):
    page.evaluate("location.hash='q178'")
    page.click("#q178 .cta")
    page.wait_for_selector("#gridChoice")
    if full:
        survey = runpy.run_path(str(ROOT / "problems" / "profile-blocks" / "survey.py"))
        candidates = [r[0] for r in survey["candidates"](survey["LIMIT"])]
        assert len(candidates) == 105023
        assert page.evaluate("""ns=>ns.every(n=>{
            const a=profileDecision(n);
            if(n===11190218702501||n===11376897279593)
                return a.status==='unknown' && a.yes===null;
            return a.status==='finite' && a.yes;
        })""", candidates)
        seen = page.evaluate("""()=>{
            const slider=document.getElementById('gridChoice');
            const result=[];
            for(let i=1;i<=862;i++){
                slider.value=i;slider.dispatchEvent(new Event('input'));
                result.push(Array.from(document.querySelectorAll('#gridLines>div'),
                                       e=>!!e.querySelector('i')));
            }
            return result;
        }""")
        for i, flags in enumerate(seen, start=1):
            cell = i * 179339 // 863
            expected = []
            for j in (863, 17161, 50653):
                lo = cell * j // 179339
                hi = ((cell + 1) * j - 1) // 179339
                expected.append(hi > lo)
            assert flags == expected and flags[0] and not all(flags)
        print("All 105023 residual lengths and 862 boundary cells match.")
    for n, expected in (
        (1, "general"), (30, "pair"), (315, "general"), (210, "pair"),
        (2448677, "finite"), (138707503, "triple"), (23589476713, "finite"),
        (750168042778, "pair"), (750168042779, "finite"),
        (11190218702501, "unknown"), (11376897279593, "unknown"),
        (100000000000000, "general"),
        (0, "invalid"), ("-1", "invalid"), ("2.5", "invalid"),
        (100000000000001, "invalid"), ("", "invalid"),
    ):
        page.fill("#powerN", str(n))
        assert page.locator("#powerVerdict").get_attribute("data-state") == expected, n
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator("#powerExamples").get_by_text("138,707,503", exact=True).click()
    assert "2,783 = 1 × 1,331 + 2 × 529 + 2 × 197" in page.inner_text("#powerReason")
    for j in [863, 17161, 50653, 179339]:
        btn = page.locator(f'#slotCounts button[value="{j}"]')
        btn.click()
        assert btn.get_attribute("aria-pressed") == "true"
        assert page.locator('#slotCounts [aria-pressed="true"]').count() == 1
        fees = [1 + t*j//179339 for t in (2078, 3532, 173727)]
        assert page.inner_text("#slotMath") == " + ".join(
            f"{b:,}" for b in fees) + f" = {sum(fees):,}"
        assert page.locator("#profileSlotResult").get_attribute("data-short") == str(j == 179339).lower()
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator("#gridChoice").focus()
    page.keyboard.press("Home")
    assert page.inner_text("#gridIndex") == "1"
    page.keyboard.press("End")
    assert page.inner_text("#gridIndex") == "862"
    page.click('#powerDemo a[href="#profile-cuts"]')
    page.wait_for_selector("#lengthDots")
    if full:
        bits = page.evaluate("""()=>{
            const out=new Uint8Array(1000001);
            for(let n=1;n<=1000000;n++){
                const v=profileLength(n);
                if(v.powers.reduce((x,y)=>x*y,1)!==n)throw Error("factorization "+n);
                if(!v.yes){
                    const [d,a,b,x,y]=v.forced;
                    if(x*a+y*b!==d || x<1 || y<1 || n%d || n%a || n%b || d%a===0 || d%b===0 || d>=n)
                        throw Error("invalid obstruction "+n);
                }
                out[n-1]=v.yes?49:48;
            }
            out[1000000]=10;
            return new TextDecoder().decode(out);
        }""")
        assert (
            hashlib.sha256(bits.encode()).hexdigest()
            == "f158b52187c015f01f9bc8d5ae2cddec834530f8a8abfb01e05bd66d56a5c340"
        )
        print("All 1,000,000 browser decisions match the Python and C++ digest.")
    for n, reason in (
        (30, "5 = 1 × 2 + 1 × 3"),
        (72, "at most two"),
        (105, "All 18"),
        (210, "forces 35"),
        (315, "finite survey"),
    ):
        page.locator("#lengthExamples").get_by_text(str(n), exact=True).click()
        assert page.input_value("#lengthN") == str(n)
        assert reason in page.inner_text("#lengthReason"), (
            n,
            page.inner_text("#lengthReason"),
        )
        assert page.locator("#lengthDots button").count() == 20
        assert (
            page.locator("#lengthDots [aria-pressed=true]")
            .get_attribute("aria-label")
            .startswith(f"{n} ·")
        )
    page.fill("#lengthN", "1000000")
    assert "Every upward" in page.inner_text("#lengthResult")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator("#lengthDots button").first.click()
    assert page.input_value("#lengthN") == "999981"
    for bad in ("0", "1.5", "1000001", ""):
        page.fill("#lengthN", bad)
        assert page.locator("#lengthN").get_attribute("aria-invalid") == "true"
        assert not page.locator("#lengthDots button").count()
    page.fill("#lengthN", "1")
    assert "empty profile" in page.inner_text("#lengthReason")
    page.fill("#lengthN", "30")
    page.click('#lengthDemo a[href="#profile-sums"]')


def check_tables(page):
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
            check_lengths(page, width == 390)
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
