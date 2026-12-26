"""Rebuild the portable reader with Python 3.10+ and pandoc. No network calls."""
import json
import subprocess
from collections import Counter
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
rows = json.loads((DOCS / 'records.json').read_text())
items = json.loads((DOCS / 'questions.json').read_text())
notes = {r['slug']: r for r in rows if r.get('collection') in ('26dec2026', 'round2')}
terms = {x['id']:x for x in items['papers']}
questions = items['questions']
counts = Counter(x['status'] for x in questions)
assert set(counts) <= {'Answer','Partial','Open'}
assert {x['slug'] for x in questions if x['slug']} == {
    s for s,n in notes.items() if n['collection']=='round2'}
assert len({(x['id'], x['section'], x['question']) for x in questions}) == len(questions)

def link(url,text):
    return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(text)} ↗</a>'

def card(i,x):
    paper = terms[x['id']]
    status, slug = x['status'], x['slug']
    assert (status == 'Open') == (not slug)
    assert paper['paperVersion'] == x['version'] and x['page'] > 0
    assert x['why'] and x['test'] and x['question']
    ref = f"{x['id']}v{x['version']}"
    url = f"https://arxiv.org/pdf/{ref}#page={x['page']}"
    authors = ', '.join(paper['authors'])
    proof = ''
    if slug:
        assert x['id']==notes[slug]['id']
        proof = f'<a class="cta" href="#{slug}">Read argument and code →</a>'
    return f"""<section class="card" id="q{i}" data-group="{e(x['group'])}" data-status="{status}">
<div class="label"><a href="#q{i}">Q{i:03d}</a><b class="{status}">{status}</b>{e(x['group'])}</div>
<h3>{e(x['question'])}</h3>
<p>{e(x['test'])}</p>
<details><summary>Approach and source</summary><p>{e(x['why'])}</p>
<p>{e(paper['title'])}<br>{e(authors)} · {paper['date']}</p></details>
<footer>{proof}{link(url,ref + ' · p. ' + str(x['page']))}<span>{e(x['section'])}</span></footer></section>"""

def render(slug,r):
    folder = ROOT/'problems'/slug
    files = {f:(folder/f).read_text() for f in r['files']}
    md = files['README.md'].split('\n',1)[1]
    p = subprocess.run(['pandoc','-f','gfm+tex_math_dollars-raw_html','-t','html5','--mathml',
                        '--wrap=none','--id-prefix='+slug+'-'],input=md,text=True,capture_output=True,check=True)
    if p.stderr: raise ValueError((slug,p.stderr))
    body = p.stdout.replace('href="http','rel="noopener noreferrer" target="_blank" href="http')
    for other in notes:
        body = body.replace(f'href="../{other}/README.md"',f'href="#{other}"')
    sources = []
    for f,src in files.items():
        ref = slug + '-' + f
        body = body.replace(f'href="{f}"',f'href="#{ref}"')
        sources.append(f'<details class="file" id="{ref}"><summary>{e(f)}</summary><button type="button" data-name="{e(f)}">Save file ↓</button><pre><code>{e(src)}</code></pre></details>')
    refs = ' '.join(f'<a href="#q{i}">Q{i:03d}</a>' for i,x in enumerate(questions,1) if x['slug']==slug)
    return f"""<article id="{slug}" hidden>
<a class="back" href="#index">← Question index</a>
<div class="label">{r['id']}v{r['paperVersion']} · {e(r['section'])} {refs}</div>
<h1>{e(r['name'])}</h1>
<aside><b>Verification scope</b><br>{e(r['check'])} <a href="#{slug}-files">Source files ↓</a></aside>
{body}
<h2 id="{slug}-files">Proof and verification files</h2>
<p>Files embedded from revision <code>{r['revision']}</code>. Save them together. Use Lean {r['version']} and Python 3.10+ as described above. Keep assertions enabled.</p>
{''.join(sources)}
<p><a href="#index">← Back to the index</a></p></article>"""

def earlier(r):
    return f'<a class="archive" href="#{r["slug"]}"><span>{r["id"]}</span>{e(r["name"])} →</a>'

def checks():
    for path in sorted((ROOT/'scripts/checks').glob('*.py')):
        yield f'<details class="file" id="test-{path.stem}"><summary>{path.name}</summary><button type="button" data-name="{path.name}">Save file ↓</button><pre><code>{e(path.read_text())}</code></pre></details>'

parts = {
    'CHECKS':'\n'.join(checks()),
    'CARDS':'\n'.join(card(i,x) for i,x in enumerate(questions,1)),
    'ARTICLES':'\n'.join(render(s,r) for s,r in notes.items()),
    'EARLIER':'\n'.join(earlier(r) for r in notes.values() if r['collection']=='26dec2026'),
    'GROUPS':''.join(f'<option>{e(name)}</option>' for name in sorted({x['group'] for x in questions})),
    'N':len(questions),'P':len(terms),'M':sum(r['collection']=='round2' for r in notes.values()),
    'PREV':sum(r['collection']=='26dec2026' for r in notes.values()),**counts
}
page=Path(__file__).with_name('reader.html').read_text()
for key,val in parts.items():
    page=page.replace('@@'+key+'@@',str(val))
assert '@@' not in page
(DOCS/'research.html').write_text(page)
print(counts, len(notes), 'embedded notes')
