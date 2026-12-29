"""Render link previews from the same diagrams shown on the website."""
from pathlib import Path
import json
from html import escape
import shutil
import sys
import runpy
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
docs = ROOT/'docs'
picks = json.loads((docs/'guide-map.js').read_text().split(' = ',1)[1].strip()[:-1])['daily']
boards = [dict(key='q'+str(q['number']), title=title, status='OEIS · Binary boards')
          for q, (title, _) in runpy.run_path(str(ROOT/'scripts/strip_guides.py'))['cards']]
style = """
*{box-sizing:border-box}
body{margin:0;background:#13243a;color:#faf9f6;padding:65px;display:grid;grid-template-columns:560px 1fr;gap:35px;align-items:center;height:630px;font:26px system-ui}
body:before{content:"";position:absolute;inset:0 0 0 550px;background-image:radial-gradient(#ffffff28 2px,transparent 2px);background-size:28px 28px;z-index:-1}
h1{font:normal 67px/1.02 Georgia,serif;letter-spacing:-2px;margin:36px 0}
b{display:flex;gap:16px;align-items:center;font-size:26px}
b svg{width:44px}
p{color:#ffad94;margin:0;font-weight:650}
body figure.viz{width:475px;margin:0;padding:29px;border:none;font-size:25px;border-radius:22px;box-shadow:0 12px 45px #0003}
body .viz .vlabel,body .viz figcaption,body .viz output,body .viz label,body .viz .vchoose{display:none}
body .viz .vboard{max-width:none;gap:9px}
body .viz .vboard>*{font-size:38px}
body .viz .vrow{padding:6px 0}
body .viz .vrow i{height:20px}
body .viz .vchips span{font-size:32px}
body .viz svg{margin:0 auto}
body .strip button[data-restore],body .strip details{display:none}
body .strip p{color:#13243a;font-size:20px;margin:0 0 16px}
body .stripboard button small{color:inherit}
body .stripboard button b{font-size:24px}
"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page(viewport={'width':1200,'height':630})
    queue = [dict(key='index',title='Proof Index',status='Questions, proofs & examples')]+picks
    if '--boards-only' in sys.argv:
        queue = []
    guides = runpy.run_path(str(ROOT/'scripts/proof_guides.py'))
    catalog = json.loads((docs/'questions.json').read_text())
    releases = {item['round'] for item in catalog['releases']}
    batch = [dict(key='q'+str(q['number']),title=guides['examples'][str(q['number'])][0],
                  status=q['status']+' · '+q['group'])
             for q in catalog['questions'] if q.get('round') in releases]
    if '--papers-only' in sys.argv:
        queue, boards = [], []
    elif '--boards-only' in sys.argv:
        batch = []
    seen = set()
    for row in batch+queue+boards:
        if '--missing-only' in sys.argv and (docs/'explore'/(row['key']+'.png')).is_file():
            continue
        if row['key'] in seen:
            continue
        seen.add(row['key'])
        key = row['key']
        target = 'q78' if key == 'index' else key
        doc = (docs/'explore'/(target+'.html')).read_text()
        figure = '<figure'+doc.split('<figure',1)[1].split('</figure>',1)[0]+'</figure>'
        name = 'Matthew Eucaristo' if key == 'index' else 'Proof Index'
        page.set_content(f"""<!doctype html><meta charset="utf-8"><style>{(ROOT/'scripts/guide.css').read_text()}{style}</style>
        <div><b>{(docs/'mark.svg').read_text()}{name}</b><h1>{escape(row['title'])}</h1>
        <p>{escape(row['status'])}</p></div>{figure}""")
        page.evaluate("""() => {
          const h = document.querySelector('h1');
          if(h.textContent === 'Proof Index') h.style.fontSize='110px';
          while(h.offsetHeight > 320) h.style.fontSize=parseFloat(getComputedStyle(h).fontSize)-1+'px';
          document.querySelectorAll('[data-color="1"]').forEach(x=>x.setAttribute('aria-pressed','true'));
        }""")
        assert page.evaluate('document.body.scrollHeight <= 630 && document.body.scrollWidth <= 1200'), key
        page.screenshot(path=docs/'explore'/(key+'.png'))
    browser.close()
