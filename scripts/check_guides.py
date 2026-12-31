"""Audit every generated guide and run the interactive examples in Chromium."""
from html import unescape
from fractions import Fraction
from math import exp, pi, fsum, isclose
import json
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
docs = root/'docs'
folder = docs/'explore'
base = 'https://matthew-eucaristo.github.io/math-problems/'
test = 'https://test.invalid/'
data = json.loads((docs/'questions.json').read_text())
cases = json.loads((root/'problems/empirical-series/cases.json').read_text())
names = {'q'+str(q['number']):q['status'] for q in data['questions']}
slugs = {q['slug'] for q in data['questions']}
records = json.loads((docs/'records.json').read_text())
names.update({'n-'+r['slug']:r['kind'] for r in records if r['slug'] not in slugs})
names.update({c['id']:'Series' for c in cases})
reader = (docs/'research.html').read_text()
ids = set(re.findall(' id="([^"]+)"', reader))
index = (folder/'index.html').read_text()
assert {p.stem for p in folder.glob('*.html')} == set(names)|{'index'}
assert set(re.findall('href="([Aqn][^"]+)\\.html"', index)) == set(names)
sitemap = [x.text for x in ET.parse(docs/'sitemap.xml').iterfind('.//{*}loc')]
assert len(sitemap) == len(names)+6 == len(set(sitemap))
assert set(sitemap) == {base,base+'research.html',base+'leads.html',base+'fieldwork/',base+'cerita/desember.html'} | {base+'explore/'+k+'.html' for k in set(names)|{'index'}}
feed = ET.parse(docs/'feed.xml')
picks = json.loads((docs/'guide-map.js').read_text().split(' = ',1)[1].strip()[:-1])['daily']
assert [x.text for x in feed.iterfind('.//{*}entry/{*}id')] == [base+'explore/'+p['key']+'.html' for p in picks]
assert len(picks)%3 == 0 and len(set(r['key'] for r in picks)) == len(picks)
paths, previews, bodies = set(),set(),{}
for key, status in names.items():
    doc = (folder/(key+'.html')).read_text()
    canonical = base+'explore/'+key+'.html'
    assert f'rel="canonical" href="{canonical}"' in doc
    assert f'property="og:url" content="{canonical}"' in doc
    assert doc.count('<h1>') == doc.split('</head>')[0].count('<title>') == 1, key
    assert doc.count('<figure class="viz">') == int(status!='Open'), key
    if status=='Open':
        assert 'Open here' in doc and 'What to test' in doc and 'Read the argument' not in doc
    elif status=='Series':
        assert 'CC BY-SA 4.0' in doc and 'empirical-series-verify.py' in doc
    else:
        assert 'What was checked' in doc and 'Code &amp; files' in doc
    preview = re.search('property="og:image" content="([^"]+)"',doc)[1]
    assert preview.startswith(base)
    previews.add(docs/preview[len(base):])
    links = [unescape(x) for x in re.findall('(?:href|src)="([^"]+)"',doc)]
    shares = [urlsplit(url) for url in links if 'twitter.com/intent/' in url]
    assert len(shares)==1 and parse_qs(shares[0].query)['url'] == [canonical]
    for link in links:
        u = urlsplit(link)
        if u.netloc:
            assert u.scheme == 'https'
            if u.netloc=='github.com' and '/problems/' in u.path:
                revision, name = u.path.split('/')[4], u.path.split('/problems/')[1]
                paths.add(('HEAD' if revision=='main' else revision)+':problems/'+name)
        elif u.path=='../research.html':
            assert u.fragment in ids, link
        elif u.path=='../index.html':
            assert u.fragment in {r['slug'] for r in records}
        elif u.path!='../':
            assert (folder/u.path).is_file(), link
    bodies[key] = doc.split('<main>')[1].split('</main>')[0]

for image in previews:
    assert image.read_bytes()[16:24] == b'\x00\x00\x04\xb0\x00\x00\x02v'
objects = subprocess.check_output(['git','cat-file','--batch-check'],cwd=root,text=True,input='\n'.join(paths)+'\n')
assert 'missing' not in objects
for c in cases:
    doc = bodies[c['id']]
    vals = list(map(int,re.search('data-terms="([^"]+)"',doc)[1].split(',')))
    sums = list(map(float,re.search('data-sums="([^"]+)"',doc)[1].split(',')))
    assert vals == c['prefix'] and len(vals)==len(sums)
    for k, total in enumerate(sums):
        ref = fsum(v * exp(-pi*i) for i,v in enumerate(vals[:k+1]))
        assert isclose(ref, total, rel_tol=1e-13, abs_tol=2e-12), (c['id'],k,ref,total)
print(len(names),'guides, all canonical URLs, figures, local links, previews, feed and series prefixes passed')


def serve(route):
    u = urlsplit(route.request.url)
    assert u.netloc == 'test.invalid', u.netloc
    route.fulfill(path=docs/(u.path[1:] or 'index.html'))


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page()
    page.route('**/*',serve)
    errors = []
    page.on('pageerror',lambda err: errors.append(str(err)))
    page.goto(test+'explore/q175.html')
    for width in (390,1280):
        page.set_viewport_size(dict(width=width,height=850))
        page.goto(test+'explore/index.html')
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        page.goto(test+'explore/q388.html')
        assert page.locator('[data-panel]').count()==6
        for i in range(6):
            page.locator('[data-panel]').nth(i).click()
            assert (page.locator('.vpanel:visible rect[fill="#ffd3b3"]').count()==0)==(i==5)
        for number in (389,390):
            page.goto(test+f'explore/q{number}.html')
            checks = page.locator('[data-mx-box]').evaluate("""root=>{
              const rows=[], slider=root.querySelector('input');
              for (let t=1; t<=(slider?4:1); t++) {
                if (slider) {
                  slider.value=t;
                  slider.dispatchEvent(new Event('input',{bubbles:true}));
                }
                for (let s=0; s<16; s++) {
                  root.querySelectorAll('button').forEach((b,i)=>{
                    if ((b.getAttribute('aria-pressed')==='true')!==!!(s&(1<<i))) b.click();
                  });
                  const sums=Array.from(root.querySelectorAll('[data-mx-sum]'),x=>Number(x.textContent));
                  const choices=root.querySelector('[data-mx-out]').textContent;
                  rows.push([t,s,sums,Number(choices.split(' · ')[1].split(' ')[0]),
                             Number(root.querySelector('[data-mx-all]').textContent)]);
                }
              }
              return rows;
            }""")
            assert len(checks)==(16 if number==389 else 64)
            for t,s,sums,choices,total in checks:
                assert sums==[sum(x for j,x in enumerate(row) if s & (1<<j)) for row in
                              ((2,0,1,0),(0,1,1,1),(1,1,0,0))]
                assert choices==2**sum(v>=t for v in sums)-1
                assert total==(79,34,7,0)[t-1]
        page.goto(test+'explore/q391.html')
        parts = page.locator('[data-mx-parts]')
        assert parts.input_value()=='1,14'
        page.locator('[data-mx-next="1"]').click()
        assert parts.input_value()!='1,14'
        for k,expected in [(2,[8,4,1]),(1,[14,7,7])]:
            page.locator(f'[data-mx-mode="{k}"]').click()
            statuses=page.locator('[data-mx-part]').evaluate("""root=>{
              const s=root.querySelector('select');
              return Array.from(s.options, opt=>{
                s.value=opt.value;
                s.dispatchEvent(new Event('change',{bubbles:true}));
                return root.querySelector('[data-mx-status]').textContent;
              });
            }""")
            assert len(statuses)==15
            assert [sum(word in s for s in statuses) for word in ['Feasible','maximal','fewest']]==expected
        page.goto(test+'explore/q392.html')
        page.locator('[data-mx-jump="100"]').click()
        assert page.locator('[data-mx-time]').input_value()=='100'
        trace=page.locator('[data-mx-counter]').evaluate("""root=>{
          const s=root.querySelector('input');
          return Array.from({length:105},(_,k)=>{
            s.value=k;
            s.dispatchEvent(new Event('input',{bubbles:true}));
            return [root.querySelector('[data-mx-run]').textContent.split(' · ')[1],
              Array.from(root.querySelectorAll('[data-mx-side="1"][fill="#9be1c2"]'),x=>Number(x.dataset.mxDot))];
          });
        }""")
        table = dict(zip('R1234T',['0003336688A','12-3456789A','--045-6789A','--0--37-89A','--0--3-69-A','--0--1-3-68']))
        occupied = set(range(11))
        for k,(move,live) in enumerate(trace):
            if k:
                occupied={int(table[move][j],16) for j in occupied}
            assert sorted(occupied)==live and (len(live)==1)==(k==104)
        assert trace[100][1]==[0,5] and trace[103][1]==[0,1]
        page.goto(test+'explore/index.html')
        page.goto(test+'explore/q393.html')
        frames=page.locator('[data-triplet]').evaluate("""root=>{
          const out=[],slider=root.querySelector('input');
          for(let i=0;i<=8;i++){
            slider.value=i;
            slider.dispatchEvent(new Event('input',{bubbles:true}));
            out.push(Array.from(root.querySelectorAll('[data-triplet-code]'),el=>el.textContent).join(''));
          }
          return out;
        }""")
        assert frames[0]=='00011101' and frames[-1]=='11100001'
        for i,u in enumerate(frames):
            assert all(len({u[x],u[y],u[z]})>1 for x in range(3) for y in range(3,6) for z in (6,7))
            if i:
                assert sum(a!=b for a,b in zip(u,frames[i-1]))==1
        page.locator('[data-triplet-go="4"]').click()
        assert page.locator('[data-triplet-step]').input_value()=='4' and 'Both rows' in page.locator('[data-triplet-detail]').text_content()
        page.goto(test+'explore/q394.html')
        for i in range(1,7):
            page.locator(f'[data-hub-try="{i}"]').click()
            x=i-1+i%2
            assert page.locator('[data-hub-box][fill="#ffcf94"]').get_attribute('data-hub-box')==str(x-1)
            assert f'x{x} ' in page.locator('[data-hub-result]').text_content()
        page.goto(test+'explore/q395.html')
        vals=page.locator('[data-radii]').evaluate("""root=>{
          const out=[],slider=root.querySelector('input');
          for(let n=5;n<=30;n++){
            slider.value=n;
            slider.dispatchEvent(new Event('input',{bubbles:true}));
            const values=Array.from(root.querySelectorAll('[data-radius-value]'),v=>Math.round(Number(v.textContent)*10000));
            const leaves=Array.from(root.querySelectorAll('[data-radius-leaves]'),v=>Number(v.textContent));
            out.push([[n,...values],leaves,root.querySelector('[data-radius-result]').textContent]);
          }
          return out;
        }""")
        import json as hubjson
        from pathlib import Path as HubPath
        radii=hubjson.loads((HubPath(__file__).resolve().parents[1]/'problems/zagreb-hubs/radii.json').read_text())
        assert [v[0] for v in vals]==radii
        for (n,a,b),leaves,status in vals:
            assert sum(leaves[:2])+4==n==sum(leaves[2:])+5
            assert ('book wins' in status)==(a<b)==(n>=15)
        page.locator('[data-radius-go="14"]').click()
        assert 'clique wins' in page.locator('[data-radius-result]').text_content()
        page.goto(test+'explore/index.html')
        page.goto(test+'explore/q396.html')
        rings=page.locator('[data-cycle-rings]').evaluate("""root=>{
          const slider=root.querySelector('input');
          return [1,2,3,4,5,6,7].map(k=>{
            slider.value=k;
            slider.dispatchEvent(new Event('input',{bubbles:true}));
            return [root.querySelector('output strong').textContent,
              Array.from(root.querySelectorAll('[data-cycle-color][opacity="1"]'),el=>Number(el.dataset.cycleColor)),
              root.querySelector('output span').textContent];
          });
        }""")
        assert len({r[0] for r in rings})==7 and rings[0][0]=='A → B → C → D → A'
        for path,colors,detail in rings:
            assert len(colors)==len(set(colors))==4
            assert sorted(int(c) for c in detail if c.isdigit())==sorted(colors)
        page.locator('[data-cycle-go="0"]').click()
        assert page.locator('[data-cycle-color][opacity="1"]').count()==22
        page.goto(test+'explore/q397.html')
        for step in [10,0,9]:
            page.locator(f'[data-face-mode="{step}"]').click()
            assert page.locator('[data-face-node]+text').all_text_contents()==[('10' if step else '5')]*6
            assert page.locator('[data-face-spokes]').get_attribute('visibility')==('visible' if step else 'hidden')
            assert {0:'12 vertices',9:'0 of 3',10:'3 of 3'}[step] in page.locator('[data-face-ring] output').text_content()
        page.goto(test+'explore/q398.html')
        for stage in [1,2,0]:
            page.locator(f'[data-hall-stage="{stage}"]').click()
            marks=page.locator('[data-hall-mark]').all_text_contents()
            assert len(marks)==20 and marks[4::5]==['×']*4
            assert marks[12]==('·','●','C')[stage]
            if stage==2:
                assert marks[::6]==list('ABCD')
            else:
                assert marks.count('●')==8+stage
        page.goto(test+'explore/index.html')
        for number, expected in {
            399:['29','4','199','1,364','478','16,238'],
            400:['1 of 4','2 of 4','3 of 4','4 of 4'],
            401:['= 1','= 0','= 0'],
            402:['2 boundary','8 boundary','6 boundary','16 boundary'],
            403:['= -1','= 0','= 5','= 4','= 1'],
            404:['= 0','= 5','= 14','= 27','= 44'],
            405:['= -1','= 351','= 5,321','= 32,786','= 131,239']
        }.items():
            page.goto(test+f'explore/q{number}.html')
            assert page.locator('button[data-panel]').count()==len(expected)
            for i,hint in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and hint in panel.locator('output').text_content()
                if number==400:
                    cells=panel.locator('svg text').all_text_contents()[:6]
                    assert ''.join(cells)==('654321','564321','654312','564312')[i]
                if number==402:
                    assert panel.locator('circle[r="5"]').count()==(2,8,6,16)[i]
        page.goto(test+'explore/index.html')
        for number, expected in {
            406:['= 56','= 54','= 56','= 54'],
            407:['Three sums','One conflict','Four sums'],
            408:['29 + 28 = 57']*3,
            409:['2 weights','3 weights','3 weights'],
            410:['Six weights']*2
        }.items():
            page.goto(test+f'explore/q{number}.html')
            for i,word in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and word in panel.locator('output').text_content()
                labels=panel.locator('svg text').all_text_contents()
                if number==406:
                    numbers=[int(k) for k in labels if k.isdigit()]
                    assert numbers[0]==sum(numbers[1:])
                if number==407:
                    assert len(labels)==18 and len(set(labels))==(4 if i==2 else 3)
                    assert panel.locator('line[stroke="#bd2c11"]').count()==int(i==1)
                if number==410 and i==1:
                    assert labels==['6','16','22','25','6','7','8']
        page.goto(test+'explore/index.html')
        for number, expected in {
            411:['18 components win','19 components win','18 components win','19 components win'],
            412:['5 vertices','7 vertices','9 vertices'],
            413:['1, 2, 2, 3, 4','3, 1, 1, 1, 2','2, 1, 1, 1, 3'],
            414:['= 32','= 6','= 0','= 80'],
            415:['No matching cycle','Three matching cycles']
        }.items():
            page.goto(test+f'explore/q{number}.html')
            for i,word in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and word in panel.locator('output').text_content()
                labels=panel.locator('svg text').all_text_contents()
                if number in (412,413,414,415):
                    pts=panel.locator('circle').evaluate_all(
                        "(nodes)=>nodes.map(n=>['cx','cy','r'].map(k=>Number(n.getAttribute(k))))")
                    for j,(x,y,r) in enumerate(pts):
                        assert r<=x<=320-r
                        for a,b,c in pts[:j]:
                            assert (x-a)**2+(y-b)**2>(r+c+2)**2,(number,i,x,y,a,b)
                if number==411:
                    assert panel.locator('line').count()==17
                    assert ['-1.74','+10.19','-12.57','+4.31'][i] in panel.locator('output').text_content()
                if number==412:
                    assert panel.locator('circle').count()==5+2*i
                if number==413:
                    assert panel.locator('line').count()==[6,4,4][i]
                if number==414:
                    assert sum(int(v[2:]) for v in labels if v.startswith('+ '))==[32,6,0,80][i]
                if number==415:
                    assert labels.count('4')==3 and len(labels)==15
                    assert panel.locator('line[stroke="#1a7556"]').count()==6
        page.goto(test+'explore/index.html')
        for number, expected in {
            416:['Safe forever','Repeated cell','Unwanted contact'],
            417:['12 steps','24 steps','60 steps','144 steps'],
            418:['24 steps','624 steps'],
            419:['Still moving','Still moving','Head halted','Head halted'],
            420:['2 through 3','4 through 7','8 through 15','16 through 31']
        }.items():
            page.goto(test+f'explore/q{number}.html')
            for i,word in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and word in panel.locator('output').text_content()
                if number in (416,417,418):
                    pts=panel.locator('polyline').first.get_attribute('points').split()
                    if number==418:
                        assert len(set(pts))==len(pts)==[25,625][i]
                    if number==417:
                        assert len(pts)==[13,25,61,145][i]
                    if number==416:
                        rest=panel.locator('polyline').last.get_attribute('points').split()
                        visits=pts+rest[1:]
                        assert len(visits)==[11,6,8][i] and len(set(visits))==[11,5,8][i]
                elif number==419:
                    assert panel.locator('svg text').all_text_contents().count('H')==[0,0,1,3][i]
                else:
                    assert panel.locator('rect[stroke-width="3"]').count()==2**(i+1)
        page.goto(test+'explore/index.html')
        for number, expected in {
            421:['3 extra moves','0 extra moves','6 extra moves'],
            422:['20 and 31 moves','117 and 184 moves','936 and 1482 moves'],
            423:['orange edge','share a vertex','no common vertex'],
            424:['12% for','50% for','88% for'],
            425:['4 × 3 and 3 × 4','3 × 2 and 2 × 3','4 × 4.'],
            426:['Columns 1, 2.','Columns 2, 3.','Columns 2, 3, 4.'],
            427:['3 + 2 = 5','3 + 2 = 5','2 + 3 = 5'],
            428:['skips 1275','skips 718','skips 295'],
            429:['16.63% outside','0.48% outside','73.72% outside']
        }.items():
            page.goto(test+f'explore/q{number}.html')
            for i,word in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and word in panel.locator('output').text_content(), (number,i)
                if number==426:
                    marked=panel.locator('rect[stroke="#12624e"]').count()
                    assert marked==[4,4,3][i]
                if number==427:
                    assert panel.locator('svg text').all_text_contents().count('1')==5
        page.goto(test+'explore/index.html')
        for number, expected in {
            430:['60 pairs of shocks','51 pairs of shocks'],
            431:['Design A wins','Design A wins','Design A wins','Design B wins'],
            432:['14 links kept','16 links kept','4 links kept']
        }.items():
            page.goto(test+f'explore/q{number}.html')
            for i,word in enumerate(expected):
                page.locator(f'button[data-panel="{i}"]').click()
                panel=page.locator('.vpanel:visible')
                assert panel.count()==1 and word in panel.locator('output').text_content()
                if number==430:
                    assert panel.locator('circle').count()==6 and panel.locator('line').count()==10
                    assert sum(map(int,panel.locator('svg text').all_text_contents()[:6]))==20
                if number==431:
                    assert panel.locator('circle').count()==14 and panel.locator('line').count()==20
                if number==432:
                    assert panel.locator('circle').count()==[14,16,4][i]
        page.goto(test+'explore/index.html')
        for start in range(0,len(bodies),40):
            batch = list(bodies.items())[start:start+40]
            failures = page.evaluate("""items => {
              document.querySelector('main').innerHTML = items.map(
                ([key,doc])=>'<section data-key="'+key+'">'+doc+'</section>').join('');
              return [...document.querySelectorAll('section')].filter(
                el => el.scrollWidth > el.offsetWidth + 2).map(el=>el.dataset.key);
            }""",batch)
            assert not failures, (width,failures)
        page.goto(test)
        page.wait_for_selector('#picks a')
        assert page.locator('#picks a').count()==3
        page.fill('#search','Q175')
        assert not page.locator('#featured').is_visible()
        page.click('.entry')
        page.click('.viz button[data-color="2"]')
        assert '3 squares × 2 = 6' in page.inner_text('output')
        assert page.locator('.viz [aria-pressed=true]').count()==3
        page.goto(test+'cerita/desember.html')
        assert page.locator('section').count()==23
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        page.locator('[data-run]').fill('4')
        assert page.inner_text('#p1 output').endswith('orde 6')
        page.locator('[data-vertex="4"]').click()
        assert 'basis sah 5 dari 5' in page.inner_text('#p6 output')
        page.locator('[data-vertex="1"]').click()
        assert 'gagal' in page.inner_text('#p6 output')
        page.locator('[data-hub]').fill('19')
        assert '212 titik · selisih 19' in page.inner_text('#p17 output')
        for href in page.locator('a').evaluate_all('xs=>xs.map(x=>x.href)'):
            parsed = urlsplit(href)
            if parsed.netloc=='test.invalid':
                assert (docs/(parsed.path[1:] or 'index.html')).is_file()
                if parsed.fragment:
                    assert page.locator('#'+parsed.fragment).count() == 1
        for q, count, rects in ((339, 52, 8), (340, 42, 21)):
            page.goto(test+f'explore/q{q}.html')
            panel = page.locator('[data-layers]')
            raw = panel.get_attribute('data-layers').split(',')
            assert len(raw) == count
            if q == 339:
                cert = (root/'problems/box-52/layers.txt').read_text().strip().split('\n\n')
                assert raw == [s.replace('\n','') for s in cert]
            visited = panel.evaluate("""(root,n) => {
                const level=root.querySelector('[data-level]'), mark=root.querySelector('[data-mark]');
                const move=(el,x)=>{el.value=x;el.dispatchEvent(new Event('input',{bubbles:true}))};
                const output=[];
                for(let i=1; i<=+level.max; i++){
                  move(level,i);
                  const actual=Array.from(root.querySelectorAll('[data-cell] text'),x=>x.textContent).join('');
                  const picks=[];
                  for(let j=1; j<=n; j++){
                    move(mark,j);
                    const r=root.querySelector('[data-frame]');
                    const a=(r.y.baseVal.value-29)/40, b=a+(r.height.baseVal.value-35)/40;
                    const u=(r.x.baseVal.value-29)/40, v=u+(r.width.baseVal.value-35)/40;
                    picks.push([a,b,u,v]);
                  }
                  output.push([actual,picks]);
                }
                return output;
            }""",rects)
            seen = set()
            for layer, (array, picks) in zip(raw, visited, strict=True):
                assert array == layer
                for a, b, u, v in picks:
                    assert 0 <= a < b < len(layer)//7 and 0 <= u < v < 7
                    colors = {array[r*7+c] for r in (a,b) for c in (u,v)}
                    assert len(colors) == 1
                    seen.add((a,b,u,v,colors.pop()))
            assert len(seen) == count*rects
            panel.locator('[data-test-stack]').click()
            assert panel.locator('[data-result]').inner_text() == f'{len(seen)} distinct colored rectangles · 0 repeats'
        # Compare the diagrams to the source checkers on every setting.
        import runpy
        from itertools import combinations, product
        def parking(note):
            return runpy.run_path(str(root/'problems'/('parking-'+note)/'verify.py'))
        page.goto(test+'explore/q363.html')
        for n,(num,words) in enumerate(parking('minimum')['TABLE'][1:],1):
            page.locator('[data-parking="rare"]').fill(str(n))
            row = page.locator('[data-park-label]').all_text_contents()
            assert [int(x) for x in row if x] == [int(x,17) for x in words[0]]
            output = page.inner_text('.viz output')
            assert output.startswith(f'{num:,} list')
            assert all(' '.join(str(int(c,17)) for c in word) in output for word in words[1:])
        page.goto(test+'explore/q364.html')
        mk = parking('motzkin')
        for k in range(13):
            page.locator('[data-parking="run"]').fill(str(k))
            row = tuple(map(int,page.locator('[data-park-label]').all_text_contents()))
            assert row == mk['target'](12,k)
            assert page.inner_text('.viz output') == f"{mk['reverse'](12,row):,} preference lists"
        page.goto(test+'explore/q365.html')
        counts = page.evaluate("""() => {
          const change = (key,n) => {
            const el = document.querySelector('[data-parking="'+key+'"]');
            el.value = n;
            el.dispatchEvent(new Event('input',{bubbles:true}));
          };
          const rows = [];
          for(let n=2;n<=12;n++) {
            change('cars',n);
            for(let x=1;x<n;x++) for(let y=1;y<=x;y++) {
              change('first',x); change('second',y);
              rows.push([n,x,y,...[...document.querySelectorAll('[data-park-count]')].map(t=>t.textContent)]);
            }
          }
          return rows;
        }""")
        dist = parking('displacement')
        assert len(counts)==286
        for n,x,y,v,w in counts:
            S = tuple(range(1,n+1))
            M = sum(dist['mono_weight'](S,t,p) for t in combinations(S,2)
                    for p in dist['candidates'](S,t,(x,y),()))
            B = dist['pair_count'](n,n-x,n-y)
            assert (v,w) == (f'{M:,}',f'{B:,}')
        for num,m,n in [(366,4,4),(367,5,3)]:
            page.goto(test+f'explore/q{num}.html')
            prefs = list(product(range(1,m+1), repeat=n))
            samples = page.evaluate("""words => {
              const buttons = [...document.querySelectorAll('[data-request]')];
              return words.map(word=>{
                word.forEach((p,i)=>{
                  for(let t=0;t<5 && +buttons[i].querySelector('strong').textContent!==p;t++) buttons[i].click();
                });
                return [[...document.querySelectorAll('[data-park-car]')].map(el=>Number(el.textContent)||0),
                  document.querySelector('.viz output').textContent];
              });
            }""", prefs)
            assert len(samples) == m**n
            streets = []
            for word in prefs:
                a,b = [0]*m,[0]*m
                for i,p in enumerate(word,1):
                    j = p-1
                    a[j if not a[j] else a.index(0)] = i
                    if b[j]:
                        b[b.index(0)] = b[j]
                    b[j] = i
                streets.append((a,b))
            for word,(a,b),(row,msg) in zip(prefs,streets,samples):
                assert row == a+b
                if num == 366:
                    def moves(v):
                        return sorted(abs(v.index(i)+1-p) for i,p in enumerate(word,1))
                    assert msg.startswith('Same distances') == (moves(a) == moves(b))
                else:
                    M,B = (sum(t[j]==b for t in streets) for j in range(2))
                    assert msg.startswith(f'First gap at spot {b.index(0)+1}.')
                    assert msg.endswith(f'{M} list{"s" if M!=1 else ""} under M and {B} under B.')
        for number,n in [(382,13),(383,16),(384,25)]:
            page.goto(test+f'explore/q{number}.html')
            box = page.locator('[data-ds-size]')
            assert box.locator('[data-ds-id]').count()==n
            select = box.locator('select')
            old = select.input_value()
            box.locator('[data-ds-step="1"]').click()
            assert select.input_value()!=old
            box.locator('[data-ds-step="-1"]').click()
            assert select.input_value()==old
            if n==16:
                copies=box.locator('[data-ds-copies]')
                copies.fill('8')
                assert 'Need 112.' in box.locator('[data-ds-note]').text_content()
            rows = box.evaluate("""box => {
              const s = box.querySelector('select'), out = [];
              for (let i = 0; i<s.length; i++) {
                s.selectedIndex = i;
                s.dispatchEvent(new Event('change',{bubbles:true}));
                for (const b of box.querySelectorAll('[data-ds-color]:enabled')) {
                  b.click();
                  const green = Array.from(box.querySelectorAll('[fill="#b1e8d4"]'), v=>Number(v.dataset.dsId));
                  const tags = Array.from(box.querySelectorAll('[data-ds-tag]'), v=>v.textContent);
                  const legs = Array.from(box.querySelectorAll('[data-ds-leg]')).filter(p=>p.getAttribute('d')).length;
                  if (b.getAttribute('aria-pressed')!=='true') throw Error('selection');
                  out.push([...s.value.split(',').map(Number),Number(b.dataset.dsColor),green,tags,legs,
                            box.querySelector('[data-ds-note]').textContent]);
                }
              }
              return out;
            }""")
            def color(x,y):
                if x==y:
                    return -1
                if n==13:
                    return [None,0,1,1,2,0,2][min((x-y)%13,(y-x)%13)]
                if n==16:
                    return 0 if x^y in (1,2,4,8,15) else 1 if x^y in (3,5,7,10,11) else 2
                dx,dy = (x//5-y//5)%5,(x-y)%5
                return (next(t for t in range(5) if dx*t%5==dy) if dx else 5)//2
            assert len({tuple(row[:3]) for row in rows})==len(rows)==(48 if n==25 else n*(n-1))
            for a,b,k,green,tags,legs,note in rows:
                assert 0<=a<b<n and (a==0 or n!=25) and k!=color(a,b) and k in range(3)
                assert green and green==[i for i in range(n) if color(a,i)==color(b,i)==k]
                if n==25:
                    assert len(green)==2 and legs==0
                    assert tags==['A' if i==a else 'B' if i==b else 'AB' if i in green else
                                  'a' if color(a,i)==k else 'b' if color(b,i)==k else '' for i in range(n)]
                else:
                    assert legs==2*len(green)
                if n==16:
                    assert len(green)==2 and f'At most {111-int(0 in green)} leaves.' in note
        for number, panels in [(385,7),(386,5),(387,4)]:
            page.goto(test+f'explore/q{number}.html')
            buttons = page.locator('[data-panel]')
            assert buttons.count()==panels
            for j in range(panels):
                buttons.nth(j).click()
                assert page.locator('.vpanel:visible').count()==1
                panel = page.locator('.vpanel').nth(j)
                assert panel.is_visible()
                if number==385:
                    assert panel.locator('circle[fill="#9addc1"]').count()==4
                if number==386:
                    assert panel.locator('rect[fill="#ffc7a4"]').count()==(2 if j<4 else 0)
                if number==387:
                    zero = sorted({i%6 for i in range(0,72,[4,6,9,12][j])})
                    assert panel.locator('circle[fill="#d76b2f"]').count()==len(zero)
                    assert panel.locator('strong').text_content()==', '.join(map(str,zero))
        for number, order, n, m in [(379,5,6,7),(380,6,9,12),(381,7,23,32)]:
            page.goto(test+f'explore/q{number}.html')
            box = page.locator('[data-dm-box]')
            assert box.locator('circle').count()==n
            assert box.locator('line').count()==m
            choice = box.locator('[data-dm-select]')
            old = choice.input_value()
            box.locator('[data-dm-step="1"]').click()
            assert choice.input_value()!=old
            box.locator('[data-dm-step="-1"]').click()
            assert choice.input_value()==old
            box.locator('[data-dm-change="0"]').click()
            assert not box.locator('[data-dm-chord]').is_visible()
            assert len(box.locator('[data-dm-route]').text_content().split(' → '))==order-1
            # Exercise all choices. Reconstruct the graph from rendered
            # edges and verify the path and degree row independently.
            checked = box.evaluate("""box => {
              const s = box.querySelector('select'), names = box.dataset.labels.split(',');
              const edges = Array.from(box.querySelectorAll('line'), l => l.dataset.dmEdge.split(',').map(Number));
              const out = [];
              for (let i = 0; i<s.length; i++) {
                s.selectedIndex = i;
                s.dispatchEvent(new Event('change',{bubbles:true}));
                const extra = s.selectedOptions[0].dataset.added.split(',').map(Number);
                const route = box.querySelector('[data-dm-route]').textContent.split(' → ').map(x => names.indexOf(x));
                const degrees = box.querySelector('[data-dm-deg]').textContent.split(' ≤ ').map(Number);
                out.push([extra,route,degrees]);
              }
              return [edges,out];
            }""")
            edges = {tuple(sorted(pair)) for pair in checked[0]}
            assert len({tuple(row[0]) for row in checked[1]})==n*(n-1)//2-m
            for new, route, degrees in checked[1]:
                pair = tuple(new)
                assert 0 <= pair[0] < pair[1] < n and pair not in edges
                after = edges | {pair}
                assert len(route)==len(set(route))==order
                assert all(tuple(sorted(t)) in after for t in zip(route,route[1:]))
                assert [sum(i in t for t in after) for i in route]==degrees==sorted(degrees)
            assert box.locator('[data-dm-chord]').is_visible()
        page.goto(test+'explore/q376.html')
        for d in range(1,7):
            page.locator(f'[data-panel="{d-1}"]').click()
            panel = page.locator('.vpanel:visible')
            assert panel.locator('circle').count()==d+5
            assert panel.locator('line').count()==d+4
            assert (panel.locator('output').inner_text().startswith('Passes'))==(d==2)
        page.goto(test+'explore/q377.html')
        for k in range(64):
            mask = k^(k>>1)
            if k:
                page.locator(f'[data-cycle-vertex="{(mask^prev).bit_length()-1}"]').click()
            prev = mask
            scores = [1+((mask>>i)&1) for i in range(6)]
            m = sum(scores)
            assert page.locator('[data-cycle-score]').all_text_contents()==list(map(str,scores))
            assert page.locator('[data-cycle-total]').text_content()==str(m)
            assert page.inner_text('.viz output')==('2 classes' if m%3==0 else '1 class')+f' · {(m+1)//3} marked edges · chain degree {m-(m+1)//3}'
        page.goto(test+'explore/q378.html')
        for k in range(32):
            mask = k^(k>>1)
            if k:
                page.locator(f'[data-attach="{(mask^prev).bit_length()-1}"]').click()
            prev = mask
            roots = {ch for i,ch in enumerate('abcuv') if mask>>i&1}
            assert page.locator('[data-attached]:visible').count()==len(roots)
            assert (page.inner_text('.viz output').startswith('Passes'))==any(roots<=set(s) for s in ['av','bu','uv'])
        page.goto(test+'explore/q372.html')
        for n in range(2,7):
            page.locator(f'[data-panel="{n-2}"]').click()
            panel = page.locator('.vpanel:visible')
            assert panel.locator('circle').count()==n+2
            assert panel.locator('line').count()==2*n
            assert f'{n-1} independent cycle' in panel.inner_text()
        page.goto(test+'explore/q373.html')
        for i,(a,b) in enumerate([(2,'1/4'),('8/3','4/9'),(3,'19/32'),('16/5','88/125'),('18/5','489/500')]):
            page.locator(f'[data-panel="{i}"]').click()
            panel = page.locator('.vpanel:visible')
            assert panel.locator('output').inner_text()==f'x⁴ − {a}x² + {b}'
            dots = panel.locator('circle').evaluate_all("xs=>xs.map(e=>(+e.getAttribute('cx')-160)/68)")
            assert len(dots)==8
            for j,x in enumerate(dots):
                u,v = (Fraction(a),Fraction(b)) if j<4 else (4,Fraction(4,3))
                assert abs(x**4-u*x*x+v)<0.00003
        page.goto(test+'explore/q374.html')
        for row in product((-1,1),repeat=4):
            for i,s in enumerate(row):
                btn = page.locator(f'[data-sign-edge="{i}"]')
                sign = '−1' if s<0 else '+1'
                if btn.locator('strong').text_content()!=sign:
                    btn.click()
                assert page.locator(f'[data-weight="{i}"]').text_content()==sign
            assert page.inner_text('.viz output').endswith(f'= {(row[0]*row[2]+row[1]*row[3])**2} · Target 4/3')
        page.goto(test+'explore/q375.html')
        for i,(cards,value) in enumerate([('1 1 2 2 10/3 10/3','1'),('0 0 3 3 10/3 10/3','0'),
                                          ('4/3 2 2 3 3 10/3','4/3'),('3 3 3 3 3 3','34/15')]):
            page.locator(f'[data-panel="{i}"]').click()
            panel = page.locator('.vpanel:visible')
            assert sorted(panel.locator('[data-card-term]').all_text_contents())==sorted(cards.split())
            assert panel.locator('output').inner_text()==f'Minimum {cards.split()[0]} · Missing coefficient {value}'
        page.goto(test+'explore/q368.html')
        digits = page.locator('[data-ham-digit]')
        for word in product('012',repeat=3):
            path = ['000']
            for i,c in enumerate(word):
                if c!='0':
                    path.append(path[-1][:i]+c+path[-1][i+1:])
                btn = digits.nth(i)
                for _ in range((int(c)-int(btn.text_content()))%3):
                    btn.evaluate('e=>e.click()')
            d = len(path)-1
            assert page.inner_text('.viz output') == ' → '.join(path)+f' · {d} move'+('' if d==1 else 's')
            assert page.locator('[data-layer][fill="#fdc59a"]').get_attribute('data-layer') == str(d)
        even = runpy.run_path(str(root/'problems/hamming-even/verify.py'))
        page.goto(test+'explore/q369.html')
        for q in range(6,101,2):
            page.locator('[data-ham="bound"]').fill(str(q))
            a,b = page.locator('[data-ham-num]').all_text_contents()
            r = even['parameters'](q)[0]
            assert (a,b)==(f'{q*(q-2)//2:,}',str(q*r))
        page.goto(test+'explore/q370.html')
        for q in (12,10,8,6):
            page.locator('[data-ham="alphabet"]').fill(str(q))
            assert page.locator('[data-dimension]:visible').count()==4*q-1
            assert int(page.locator('[data-ham="length"]').input_value())<4*q
            for d in range(1,4*q):
                page.locator('[data-ham="length"]').fill(str(d))
                r,e = divmod(d,q)
                text = 'Impossible.' if e>1 else ('Attained by construction.'
                        if r==0 or r>=even['parameters'](q)[0] else 'Undecided here.')
                assert page.inner_text('.viz output') == f'd = {d} · Bound {2*d*(q-1)//q} · {text}'
                assert page.locator('[data-dimension] rect[stroke="#12364f"]').evaluate('e=>+e.parentNode.dataset.dimension')==d
        page.goto(test+'explore/q371.html')
        for i in range(25):
            page.locator('[data-rook]').nth(i).click()
            vals = list(map(int,page.locator('[data-rook]').all_text_contents()))
            assert vals==[(i//5!=j//5)+(i%5!=j%5) for j in range(25)]
            assert sum(vals)==40 and page.locator('[data-rook][aria-pressed="true"]').get_attribute('data-rook')==str(i)
            assert page.inner_text('.viz output').startswith(f'Row {i//5+1}, column {i%5+1} ·')
        page.goto(test+'explore/q361.html')
        for r in range(8,26):
            page.locator('[data-kneser-colors]').fill(str(r))
            total = 3**r+r*3**(r-1)
            v = [3**(r-1)+2*(r-1)*3**(r-2),r*3**(r-1)]
            assert page.locator('[data-freq-text]').all_text_contents() == [f'{x:,} of {total:,}' for x in v]
            assert all(abs(float(b.get_attribute('width')) - 300*x/total)<.001
                       for b,x in zip(page.locator('[data-freq-bar]').all(), v))
            assert f'a gap of {v[1]-v[0]:,}' in page.inner_text('.viz output')
        assert page.locator('[data-freq-text]').evaluate_all('labels=>labels.every(t=>t.getBBox().width<310)')
        page.goto(test+'explore/q362.html')
        for rule,pairs in [('Star',['du','eu','fu']),('Triangle',['de','df','ef'])]:
            page.click(f'[data-triple-rule="{rule}"]')
            values = [a+b for a in 'abc' for b in pairs]
            assert page.locator('[data-triple]').all_text_contents() == values
            for c in 'abcdefu':
                page.click(f'[data-letter="{c}"]')
                actual = page.locator('[data-missing]').evaluate_all('xs=>xs.map(x=>x.getAttribute("fill"))')
                assert actual == ['#bfe1d3' if c in t else '#ebeff2' for t in values]
                count = sum(c in t for t in values)
                assert page.inner_text('.viz output') == f'{count} of the 9 missing triples contain {c}.'
        page.goto(test+'explore/q356.html')
        for n in (3, 4, 5, 6, 7, 21, 25):
            page.locator('[data-sensor-scale="edge"]').fill(str(n))
            a = [int(2*i >= n) for i in range(n)]
            b = sum(i+j >= n for i in range(n) for j in range(i))
            v = 0 if n < 5 else (n-1)//2
            counts = [0, 1, sum(a)+v, b-v-1]
            assert list(map(int,page.locator('[data-reading]').all_text_contents())) == counts*2
            assert page.locator('[data-half]').all_text_contents() == [f'1 → {v}', f'0 → {v+2}']
            assert page.inner_text('.viz output') == f'n = {n} · {sum(a)+b} sensors · identical counts'
        for n, total in ((357, 21), (358, 11)):
            page.goto(test+f'explore/q{n}.html')
            cells = page.locator('button[data-sensor]')
            chosen = page.locator('button[data-sensor][aria-pressed=true]')
            assert cells.count() == total
            assert chosen.count() == (9 if n == 357 else 11)
            label = page.inner_text('.viz output')
            chosen.first.click()
            assert 'both report' in page.inner_text('.viz output')
            page.click('[data-preset="clear"]')
            assert f'1 of {total} distinct' in page.inner_text('.viz output')
            page.click('[data-preset="initial"]')
            assert label == page.inner_text('.viz output')
            if n == 358:
                edges = page.locator('[data-network]').get_attribute('data-network')
                seed = (root/'problems/all-landmarks/blocks.txt').read_text().splitlines()[0]
                assert [e.replace(' ', '') for e in edges.split(',')] == seed.split()[1:]
                # Visit each subset once in Gray-code order, changing one sensor at a time.
                successes = page.evaluate("""() => {
                    const btns = [...document.querySelectorAll('button[data-sensor]')];
                    const result = document.querySelector('.viz output'), good = [];
                    document.querySelector('button[data-preset="clear"]').click();
                    for (let j=0; j<2048; j++) {
                        if (j) btns[Math.log2(j & -j)].click();
                        if (result.textContent.includes('Every vertex')) good.push(j^(j>>1));
                    }
                    return good;
                }""")
                assert successes == [2047]
            assert page.evaluate('document.documentElement.scrollWidth') <= width
        page.goto(test+'explore/q359.html')
        for n in range(78,111):
            page.locator('[data-sensor-scale="chain"]').fill(str(n))
            blocks = list(map(int,page.locator('[data-block]:visible text').all_text_contents()))
            assert sum(blocks) == n and blocks[0] == 11 < blocks[-1] and set(blocks) <= {11,12,13}
            assert len(blocks) == (n-1)//11
            assert page.inner_text('.viz output').endswith('diameter '+str(len(blocks)+1))
        page.goto(test+'explore/q360.html')
        for edge in ('AB', 'BC', 'CD', 'AD', 'AC', 'BD'):
            page.click(f'[data-free="{edge}"]')
            selected = page.locator('button[data-free][aria-pressed=true]').count()
            assert page.inner_text('.viz output').startswith(f'{selected} edge')
            assert page.locator('[data-freeline]:not([opacity=".36"])').count() == selected
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        for q, count in ((344, 2), (345, 5), (349, 2), (350, 2)):
            page.goto(test+f'explore/q{q}.html')
            assert page.locator('.viz button[data-panel]').count() == count
            for i in range(count):
                page.click(f'.viz button[data-panel="{i}"]')
                assert page.locator('.viz .vpanel:visible').count() == 1
                assert page.locator('.viz .vpanel').nth(i).is_visible()
                assert page.evaluate('document.documentElement.scrollWidth') <= width
        for q, op in ((347, 'distance'), (348, 'ecc')):
            page.goto(test+f'explore/q{q}.html')
            for m in (1, 3, 8, 50):
                page.locator(f'[data-spectral="{op}"]').fill(str(m))
                label = page.inner_text('.viz output')
                assert f'{4*m+5} vertices' in label
                t = (float(label.split('−')[-1])-2)/(1 if q == 347 else 2)
                assert 0 < t < 1/(2*m+1)
                assert abs(t**3 - t**2 - (2*m+1)*t + 1) < 0.0006
                x = float(page.locator('[data-spectral-point]').get_attribute('cx'))
                assert abs(x-(300-280*t/0.35)) < 0.005
        page.goto(test+'explore/q352.html')
        page.locator('[data-spectral="edges"]').fill('40')
        assert '86 vertices · multiplicity 40 at −3' in page.inner_text('.viz output')
        page.goto(test+'explore/q353.html')
        for w, (q, dq) in enumerate(((1, 2), (3, 3), (4, 4), (5, 6), (7, 7), (8, 9)), 1):
            page.locator('[data-spectral="width"]').fill(str(w))
            assert page.inner_text('.viz output') == f'Width {w} · Q has {q} · DQ has {dq}'
        page.goto(test+'explore/q338.html')
        for percent in (50,70,80,95):
            page.locator('[data-discount]').fill(str(percent))
            a = 400/percent - 4
            expected = 2/(a**3+8*a**2+15*a+2)
            assert page.inner_text('.viz output').endswith(f'{expected:.5f}')
        page.goto(test+'explore/q343.html')
        for triples in (0,42,43,51):
            page.locator('[data-triples]').fill(str(triples))
            assert f'give {51+2*triples} marks' in page.inner_text('.viz output')
        page.goto(test+'explore/q325.html')
        for mask in range(16):
            for i in range(4):
                vertex = page.locator(f'[data-vertex="{i+1}"]')
                if (vertex.get_attribute('aria-pressed')=='true') != bool(mask & (1<<i)):
                    vertex.click()
            label = page.inner_text('.viz output')
            assert ('invalid' in label) == (mask.bit_count()>1), (mask,label)
            if mask.bit_count() <= 1:
                assert f'basis {mask.bit_length()+1} of 5' in label
        page.goto(test+'explore/q323.html')
        for n, order in enumerate([8,8,8,6,7,8,9,10,11,12],1):
            page.locator('[data-run]').fill(str(n))
            assert page.inner_text('.viz output').endswith('order '+str(order))
        for q, size in [(335, 17), (336, 11)]:
            page.goto(test+f'explore/q{q}.html')
            for n in range(1,31):
                page.locator('[data-hub]').fill(str(n))
                gap = Fraction(n,3) if q==335 else Fraction(n)
                assert f'{size*n+3} vertices · gap {gap}' in page.inner_text('.viz output')
                values = list(map(Fraction, page.locator('.vrow strong').all_inner_texts()))
                assert values == [1 + (3*n if q==335 else n) + gap, 1 + (3*n if q==335 else n)]
        page.goto(test+'explore/q81.html')
        assert 'Join z to b' in page.inner_text('.vpanel:visible output')
        page.click('button[data-panel="1"]')
        assert 'Remove any dashed edge' in page.inner_text('.vpanel:visible output')
        assert page.locator('.vpanel:visible circle').count()==8
        page.goto(test+'explore/q82.html')
        for option, repeats in [(0,6),(1,5),(0,6)]:
            page.click(f'button[data-panel="{option}"]')
            cells = page.locator('.vpanel:visible strong')
            visits = list(map(int,cells.all_inner_texts()))
            assert len(visits)==16 and sum(visits)==21 and visits.count(0)==repeats-5
            assert page.locator('.vpanel:visible strong.chosen').count()==3
            assert f'{repeats} repeats' in page.inner_text('.vpanel:visible output')
        page.goto(test+'explore/q178.html')
        page.click('[data-groups="4"]')
        assert '2 + 3 = 5' in page.inner_text('output')
        page.click('[data-groups="3"]')
        assert '1 + 2 = 3' in page.inner_text('output')
        page.goto(test+'explore/A389071.html')
        page.locator('input[type=range]').press('Home')
        assert 'k = 0 · b(k) = 1 · sum ≈ 1.000000000000' in page.inner_text('output')
        page.locator('input[type=range]').press('End')
        assert 'k = 19 ' in page.inner_text('output')
        print(width,'px, layouts, homepage picks, search, board, repairs, coverage, profile and slider passed')
    page.goto(test+'research.html#q175',timeout=120000)
    page.click('#q175 .vfold summary')
    page.click('#q175 .viz button[data-color="3"]')
    assert '3 squares × 3 = 9' in page.inner_text('#q175 .viz output')
    assert not errors,errors
    browser.close()
