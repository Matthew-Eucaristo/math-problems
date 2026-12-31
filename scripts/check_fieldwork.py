"""Audit the fieldwork article, its two data exports and the interactive witnesses."""
import csv
from collections import Counter
from pathlib import Path
import json
import shutil
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
work = docs / "fieldwork"
base = "https://test.invalid/"
with (work / "targets.csv").open() as f:
    records = list(csv.DictReader(f))
results = json.loads((work / "results.json").read_text())
samples = [list(map(int, x.split())) for x in (work / "basis.txt").read_text().splitlines()]
assert len(records) == len({r['ID'] for r in records}) == 50
assert len({r['OEIS'] for r in records}) == 49
assert Counter(r["Outcome"] for r in records) == {
    "Partial result": 2, "Scope warning": 2, "Source review": 6, "Finite check": 40,
}
assert len(results) == 44 and len(samples) == 7
assert 'href="fieldwork/"' in (docs / "index.html").read_text()


def serve(route):
    url = urlsplit(route.request.url)
    assert url.netloc == "test.invalid"
    file = docs / url.path.lstrip("/")
    if file.is_dir():
        file /= "index.html"
    assert file.is_file()
    route.fulfill(path=file)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", serve)
    page.goto(base + "fieldwork/")
    assert page.locator("header img").evaluate("el => el.complete && el.naturalWidth > 0")
    cards = page.locator("article").evaluate_all("""els => els.map(e => ({
        id:e.id, title:e.querySelector('h3').textContent, text:e.textContent,
        status:e.dataset.status, links:Array.from(e.querySelectorAll('a'), a=>a.href)
    }))""")
    assert len(cards) == len(records)
    for n, (row, card) in enumerate(zip(records, cards), 1):
        assert str(n) == row["Index"] and card["id"] == row["ID"]
        assert row["Question"] == card["title"] and row["Outcome"] == card["status"]
        assert row["Argument or limitation"] in card["text"]
        assert row["Checked result"] == results.get(str(n), "") and row["Checked result"] in card["text"]
        assert card["links"][:4] == [row[x] for x in ("OEIS", "Lean at snapshot", "Left to Solve", "Brief")]
        assert card["links"][1].endswith("/statements/" + row["ID"] + ".lean")
    for url in page.locator("a").evaluate_all("links => links.map(a=>a.href)"):
        link = urlsplit(url)
        if link.netloc == "test.invalid":
            assert (docs / link.path[1:]).exists()
            if link.fragment:
                assert page.locator("#"+link.fragment).count() == 1
        else:
            assert link.scheme == "https" and link.netloc in {"github.com", "oeis.org", "lefttosolve.com"}
    for width in (320, 390, 1280):
        page.set_viewport_size({"width":width, "height":860})
        for b, end, _, _, *w in samples:
            page.locator("#thresholds button").nth(b).click()
            assert page.locator("#A").inner_text() == "A = {" + ", ".join(map(str, w)) + "}"
            cells = page.locator("#grid button")
            assert cells.count() == end and page.locator("#grid .many").count() == b
            labels = cells.evaluate_all("els => els.map(e => e.getAttribute('aria-label'))")
            assert labels == [f"{s} with {d} pair" + ("s" if d != 1 else "")
                              for s in range(end) for d in [sum(x <= s-x and s-x in w for x in w)]]
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
        page.locator("#grid button").nth(20).click()
        assert page.locator("#pairs").inner_text() == "20 = 0 + 20 = 4 + 16 = 9 + 11"
        page.fill("input", "A281409")
        assert page.locator("article:visible").count() == 2
        page.select_option("select", "Source review")
        assert page.locator("article:visible").count() == 1
        page.click("#filters button")
        page.wait_for_function("document.querySelector('#matches').textContent==='50 of 50 targets'")
        print(width, "px, all basis witnesses and filters passed")
    assert not errors, errors
    browser.close()
