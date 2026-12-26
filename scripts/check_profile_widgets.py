"""Check every control value in the edited-word, Baxter and graph examples offline."""
from argparse import ArgumentParser
from itertools import product
from math import sqrt
from pathlib import Path
from runpy import run_path
from shutil import which
from statistics import NormalDist

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def profiles(page, code):
    page.evaluate("location.hash='hofstadter-gaussian-rate'")
    page.wait_for_selector('#archMode')
    normal = NormalDist()
    target = [0] + [normal.pdf(normal.inv_cdf(i/256)) for i in range(1,256)] + [0]

    def check_curve(data, values):
        coords = [list(map(float,p.split())) for p in data[1:].split("L")]
        assert len(coords) == 257
        for i,(x,y) in enumerate(coords):
            assert x == 34+1.5*i and abs(y-(184-320*values[i])) <= .000051

    check_curve(page.get_attribute('#archLimit','d'),target)
    for mode in 'ABS':
        page.select_option('#archMode',mode)
        word = '01'
        for k in range(1,17):
            word = code['half'](word,mode,k-1)
            h = code['heights'](word)
            n = len(word)
            values = []
            for i in range(256):
                t,r = divmod(i*n,256)
                values.append(((256-r)*h[t]+r*h[t+1])*sqrt(k)/(n*256))
            values.append(0)
            error = max(abs(a-b) for a,b in zip(values,target))
            data,info,ok = page.evaluate("""k=>{
                const el=document.querySelector('#archStep');
                el.value=k;
                el.dispatchEvent(new Event('input'));
                return [document.querySelector('#archData').getAttribute('d'),
                  document.querySelector('#archResult').textContent,
                  document.documentElement.scrollWidth<=innerWidth];
            }""", k)
            assert ok and info == f"{n} letters · sample error {error:.6f}"
            check_curve(data,values)


def faces(page, code):
    page.evaluate("location.hash='baxter-face-bijection'")
    page.wait_for_selector('#arcExample')
    for i in range(1,4):
        page.select_option('#arcExample',index=i-1)
        assert page.locator('#arcChoices select').count() == i
        for options in product(('*','TB','BT'),repeat=i):
            gaps,info,paths,ok = page.evaluate("""opts=>{
                document.querySelectorAll('#arcChoices select').forEach((s,j)=>{
                  s.value=opts[j];s.dispatchEvent(new Event('change'));
                });
                return [document.querySelector('#arcGaps').textContent,
                  document.querySelector('#arcResult').textContent,
                  Array.from(document.querySelectorAll('#arcPlot path'),s=>[
                    s.getAttribute('stroke'),s.getPointAtLength(0).x,s.getPointAtLength(s.getTotalLength()).x]),
                  document.documentElement.scrollWidth<=innerWidth];
            }""",list(options))
            row = tuple(gaps.removeprefix("Gaps  ").split(' · '))
            expected = code['forward'](row)
            assert tuple(v for v in row if v in ('*','TB','BT')) == options
            assert info.startswith(f"Dimension {options.count('*')} · ") and ok
            points = []
            for color,x,y in paths:
                a,b = (1+round((v-18)*len(row)/360) for v in (x,y))
                name = {'var(--red)':'red','#215492':'blue'}[color]
                assert f'{name} {a}–{b}' in info
                points.append((a,b,name[0]))
            assert tuple(sorted(points)) == expected


def theta(page):
    page.evaluate("location.hash='mixed-cycle-obstructions'")
    page.wait_for_selector('#thetaResult')
    page.click('#thetaFull')
    assert '27/27' in page.inner_text('#thetaResult')
    page.click('#thetaLocal')
    assert '20/27' in page.inner_text('#thetaResult')
    page.click('#thetaClear')
    # Traverse subsets in Gray order, toggling a single vertex at each step.
    counts = page.evaluate("""()=>{
      const nodes=document.querySelectorAll('#thetaBoard button'), result=[];
      for(let i=0;i<8192;i++){
        if(i)nodes[Math.log2(i&-i)].click();
        const text=document.querySelector('#thetaResult').textContent;
        result.push(text.match(/([0-9]+)\\//g).map(v=>parseInt(v)));
      }
      return result;
    }""")
    vertices = range(1,14)
    edges = [(1,3),(3,4),(4,5),(5,2),(1,6),(6,7),(7,8),(8,2),
             (1,9),(9,10),(10,11),(11,12),(12,13),(13,2)]
    d = {(a,b):0 if a==b else 1 if (a,b) in edges or (b,a) in edges else 20
         for a in vertices for b in vertices}
    for k in vertices:
        for a in vertices:
            for b in vertices:
                d[a,b] = min(d[a,b],d[a,k]+d[k,b])
    objects = [(i,) for i in vertices]+edges
    codes = [[min(d[v,u] for u in obj) for v in vertices] for obj in objects]
    for i,row in enumerate(counts):
        gray = i ^ (i >> 1)
        bits = [j for j in range(13) if gray >> j & 1]
        values = [tuple(c[j] for j in bits) for c in codes]
        assert row == [len({v for obj,v in zip(objects,values) if 1 in obj}), len(set(values))]
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument('page',nargs='?',type=Path,default=ROOT/'docs/research.html')
    path = args.parse_args().page
    folder = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    arch = run_path(str(folder/'hofstadter-gaussian-rate'/'verify.py'))
    arcs = run_path(str(folder/'baxter-face-bijection'/'verify.py'))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content(path.read_text(),wait_until='domcontentloaded')
        for width in (1280,390):
            page.set_viewport_size({'width':width,'height':850})
            profiles(page,arch)
            faces(page,arcs)
            theta(page)
            print(width,'px, 48 profiles, 39 faces and 8192 graph subsets passed.')
        assert not errors,errors
        browser.close()


if __name__ == '__main__':
    main()
