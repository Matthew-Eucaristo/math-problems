"""Check all ordered tours in the portable walker diagram against known optima."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import which
import re

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

# Same vertex numbering and expected joint/individual optima as mobile-spans.
def cycle(n):
    return [(i, (i+1) % n) for i in range(n)]


examples = {
    "cycle": (4, cycle(4), [2, 2, 2, 2, 1, 1]),
    "path": (5, cycle(5)[:-1], [2, 1, 2, 1, 2, 0]),
    "net": (6, cycle(3)+[(0, 3), (1, 4), (2, 5)], [2, 2, 1, 1, 2, 2]),
    "nine": (9, cycle(6)+[(6, 7), (7, 8), (8, 6), (0, 6), (2, 7), (4, 8)],
             [3, 3, 2, 2, 2, 2]),
}


def distances(n, edges):
    result = []
    for root in range(n):
        row = {root: 0}
        queue = [root]
        for v in queue:
            for x, y in edges:
                if v in (x, y) and (w := x+y-v) not in row:
                    row[w] = row[v]+1
                    queue.append(w)
        result.append(row)
    return result


def check(tab, width):
    tab.set_viewport_size(dict(width=width, height=860))
    tests = steps = 0
    for graph, (n, edges, limits) in examples.items():
        tab.select_option('#spanGraph', graph)
        dist = distances(n, edges)
        radius = min(max(row.values()) for row in dist)
        assert tab.locator('#spanLimit option').count() == radius
        for k, rule in enumerate(('strong', 'active', 'lazy')):
            tab.select_option('#spanRule', rule)
            for j, goal in enumerate(('joint', 'each')):
                tab.select_option('#spanGoal', goal)
                for threshold in range(1, radius+1):
                    tab.select_option('#spanLimit', str(threshold))
                    verdict, frames, span = tab.evaluate("""() => {
                      const text=()=>document.querySelector('#spanInfo').textContent;
                      const press=s=>document.querySelector('#span'+s).click();
                      const frames=[];
                      for(let k=0;k<2000;k++){
                        frames.push([text(),Array.from(document.querySelectorAll('#spanPlot text'),
                                                       t=>t.textContent)]);
                        if(document.querySelector('#spanNext').disabled) break;
                        press('Next');
                      }
                      if(frames.length>1){
                        press('Prev');
                        if(text()!==frames.at(-2)[0])throw Error('Back failed');
                      }
                      press('Reset');
                      if(text()!==frames[0][0])throw Error('Restart failed');
                      return [document.querySelector('#spanVerdict').textContent,frames,
                              document.documentElement.scrollWidth];
                    }""")
                    assert span <= width
                    feasible = threshold <= limits[2*k+j]
                    assert verdict.startswith("Possible." if feasible else "Impossible.")
                    visited, prev = set(), None
                    for t, (text, labels) in enumerate(frames):
                        pos, end, x, y, gap, done, total = map(int, re.findall(r'\d+', text))
                        x, y = x-1, y-1
                        assert (pos, end) == (t, len(frames)-1)
                        assert len(labels) == n and labels[x] == f'A{x+1}' and labels[y] == f'B{y+1}'
                        assert dist[x][y] == gap >= threshold
                        if prev:
                            u, v = prev
                            a, b = dist[x][u], dist[y][v]
                            assert max(a, b) == 1
                            assert rule == 'strong' or a+b == (2 if rule == 'active' else 1)
                            steps += 1
                        visited.update((x, y+j*n))
                        assert (done, total) == (len(visited), n*(1+j))
                        prev = x, y
                    assert (done == total) == feasible and f'{done} of {total}' in verdict
                    tests += 1
    print(width, 'px,', tests, 'configurations and', steps, 'legal steps checked.')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('page', nargs='?', type=Path, default=ROOT/'docs/research.html')
    path = parser.parse_args().page
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        tab = browser.new_page(offline=True)
        tab.set_default_timeout(120000)
        errors = []
        tab.on('pageerror', lambda error: errors.append(str(error)))
        tab.set_content(path.read_text(encoding='utf-8'), wait_until='domcontentloaded')
        tab.evaluate("location.hash='mobile-spans'")
        tab.wait_for_selector('#spanGraph')
        for width in (1280, 390):
            check(tab, width)
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    main()
