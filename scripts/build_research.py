"""Rebuild the portable reader with Python 3.10+ and pandoc. No network calls."""
import json
import runpy
import base64
import subprocess
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
guides = runpy.run_path(str(ROOT/'scripts/proof_guides.py'))
fold = guides['fold']
DOCS = ROOT / 'docs'
rows = json.loads((DOCS / 'records.json').read_text())
items = json.loads((DOCS / 'questions.json').read_text())
notes = {r['slug']: r for r in rows if r.get('collection') in ('26dec2026', 'round2','round3','round4')}
notes.update({r['slug']:r for r in items['companion']})
identities = json.loads((ROOT/'problems'/'empirical-series'/'cases.json').read_text())
terms = {x['id']:x for x in items['papers']}
questions = items['questions']
counts = Counter(x['status'] for x in questions)
assert set(counts) <= {'Answer','Partial','Open'}
current = {x['slug'] for x in questions if x['slug']}
indexed = {s for s,n in notes.items() if n['collection'] in ('round2','round3','round4','external')}
assert current <= indexed
for old in indexed - current:
    targets = notes[old].get('followup', [])
    assert targets and set(targets) <= current, f'Missing current article for {old}'
assert len({(x['id'], x['section']) for x in questions}) == len(questions), 'Duplicate source question'
numbered = [(x['number'], x) for x in questions]
numbers = [i for i, _ in numbered] + [n for x in questions for n in x.get('aliases', [])]
assert len(numbers) == len(set(numbers)) and all(isinstance(i, int) and i > 0 for i in numbers)

def link(url,text):
    return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(text)} ↗</a>'

def card(i,x):
    status, slug = x['status'], x['slug']
    assert (status == 'Open') == (not slug)
    assert x['why'] and x['test'] and x['question']
    if 'url' in x:
        url=x['url']
        ref=x['id']
        src=e(x['source'])
    else:
        paper=terms[x['id']]
        assert paper['paperVersion'] == x['version'] and x['page'] > 0
        ref = f"{x['id']}v{x['version']}"
        url = f"https://arxiv.org/pdf/{ref}#page={x['page']}"
        ref += ' · p. ' + str(x['page'])
        authors = ', '.join(paper['authors'])
        src = f"{e(paper['title'])}<br>{e(authors)} · {paper['date']}"
    proof = ''
    if slug:
        assert x['id'] in notes[slug].get('sources',[notes[slug]['id']])
        proof = f'<a class="cta" href="#{slug}">Read argument and code →</a>'
    aliases = ''.join(f'<span id="q{n}" class="alias">also Q{n:03d}</span>' for n in x.get('aliases', []))
    return f"""<section class="card" id="q{i}" data-round="{x.get('round',2)}" data-recent="{int(bool(x.get('recent')))}" data-group="{e(x['group'])}" data-status="{status}">
<div class="label"><a href="#q{i}">Q{i:03d}</a>{aliases}<b class="{status}">{status}</b>{e(x['group'])}</div>
<h3>{e(x['question'])}</h3>
<p>{e(x['test'])}</p>
{fold(str(i))}
<details><summary>Approach and source</summary><p>{e(x['why'])}</p>
<p>{src}</p></details>
<footer>{proof}{link(url,ref)}<span>{e(x['section'])}</span></footer></section>"""

def identity(r):
    a,b = r['id'],r['source']
    def source(k):
        return link(f"https://github.com/oeis/oeisdata/blob/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/{k[:4]}/{k}.seq",k+' data')
    return f"""<section class="card" id="{a}" data-round="3" data-group="{e(r['group'])}" data-status="Identity">
<div class="label"><a href="#{a}">{a}</a><b class="Identity">Identity</b>{e(r['group'])}</div>
<h3>Sum of {b}(k) × e<sup>−πk</sup> for k ≥ 0</h3>
<p>{e(r['title'])}</p><div class="formula">{e(r['rhs'])}</div>
{fold(a,r)}
<details><summary>Follow the exact substitution</summary>
<p>Read q as e<sup>−π</sup>. Each Pd means the product of 1 − q<sup>dm</sup> over m ≥ 1.</p>
<ol><li>Generating function<div class="formula">{e(r['lhs'])}</div></li>
<li>Euler product<div class="formula">{e(r['product'])}</div></li>
<li>Both sides reduce to<div class="formula">{e(r['normal'])}</div></li></ol>
<p>G = Γ(3/4), U = 1 + √3, V = 1 + √2. Exponents follow ^ and multiplication uses *.</p>
<p>First {len(r['prefix'])} coefficients<br>{', '.join(map(str,r['prefix']))}</p>
<p>Formula by {e(r['attribution'])}. Sequence by {e(r['author'])}. Adapted from OEIS, CC BY-SA 4.0.</p>
<p>{source(a)} &nbsp; {source(b)}</p></details>
<footer><a class="cta" href="#empirical-series">Shared proof →</a>
<a href="#empirical-series-verify.py">Code</a>{link('https://oeis.org/'+a,a)}{link('https://oeis.org/'+b,b)}</footer></section>"""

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
    refs = ' '.join(f'<a href="#q{i}">Q{i:03d}</a>' for i,x in numbered if x['slug']==slug)
    label=r['id']+('v'+str(r['paperVersion']) if 'paperVersion' in r else '')
    lean=f"Lean {r['version']} and " if r.get('version') else ''
    update = ''
    if r.get('followup'):
        links = [f'<a href="#{slug_id}">{e(notes[slug_id]["name"])}</a>' for slug_id in r['followup']]
        update = '<aside>Follow-up · ' + ' · '.join(links) + '</aside>'
    if refs.count('</a>') > 10:
        refs = '<details><summary>All questions in this note</summary>'+refs+'</details>'
    return f"""<article id="{slug}" hidden>
<a class="back" href="#index">← Question index</a>
<div class="label">{e(label)} · {e(r['section'])} {refs}</div>
<h1>{e(r['name'])}</h1>
<aside><b>Verification scope</b><br>{e(r['check'])} <a href="#{slug}-files">Source files ↓</a></aside>
{update}{fold(slug)}{body}
<h2 id="{slug}-files">Proof and verification files</h2>
<p>Files embedded from revision <code>{r['revision']}</code>. Save them together. Use {lean}Python 3.10+{' and Node.js 18+' if 'reverse.mjs' in files else ''} as described above. Keep assertions enabled.</p>
{''.join(sources)}
<p><a href="#index">← Back to the index</a></p></article>"""

def earlier(r):
    return f'<a class="archive" href="#{r["slug"]}"><span>{r["id"]}</span>{e(r["name"])} →</a>'

def checks():
    for path in sorted((ROOT/'scripts/checks').glob('*.py')):
        yield f'<details class="file" id="test-{path.stem}"><summary>{path.name}</summary><button type="button" data-name="{path.name}">Save file ↓</button><pre><code>{e(path.read_text())}</code></pre></details>'

def parity_rows():
    # Use the same prefix witness as the Lean certificate. Only the bar lengths
    # are rounded for display. All endpoint labels come from exact arithmetic.
    src = (ROOT/'problems'/'parity-bounds'/'Cover.lean').read_text()
    witness = literal_eval('[' + src.split('def chain : List Row := [')[1].split(']')[0] + ']')

    def prefix(row):
        a, n, m = row
        b = a*n+1
        q = b*m+a
        return [a,n,m] if m else [a], Fraction(n*m+1,q), q, Fraction(b,q)

    result = []
    x = Fraction(2,3)
    for first, second, shift in witness:
        a, u, q, h = prefix(first)
        b, v, z, k = prefix(second)
        w = min(1/(q*q*(5+h)), max((6+h)/(z*z*(6+k)), Fraction(1,3*q*z)))
        high = u+v-shift
        low = high-w
        assert low <= x < high
        result.append([a, b, shift, str(low), str(high), str(x), str(x-low),
                       float(3*x-2), float(3*high-2), float((x-low)/w)])
        x = high
    assert len(result) == 32 and x == 1
    return json.dumps(result)

parts = {
    'PARITYROWS':parity_rows(),
    'STEINER':base64.b64encode((ROOT/'certificates/Steiner-2047-factors.bin').read_bytes()).decode('ascii'),
    'CHECKS':'\n'.join(checks()),
    'CARDS':'\n'.join([card(i,x) for i,x in sorted(numbered,key=lambda pair:(not pair[1].get('recent',False),-pair[1].get('round',2)))]+[identity(r) for r in identities]),
    'ARTICLES':'\n'.join(render(s,r) for s,r in notes.items()),
    'EARLIER':'\n'.join(earlier(r) for r in notes.values() if r['collection']=='26dec2026'),
    'ROUNDS':''.join(f'<option value="{r["round"]}">{e(r["name"])} · {e(r["range"].replace("-", "–"))}</option>'
                     for r in items['releases']),
    'GROUPS':''.join(f'<option>{e(name)}</option>' for name in sorted({x['group'] for x in questions+identities})),
    'N':len(questions)+len(identities),'P':len(terms),'M':len(notes),
    'Q':sum('url' not in q for q in questions),'I':len(identities),
    'EXT':sum('url' in q for q in questions),
    'RECENT':sum(bool(q.get('recent')) for q in questions),
    'LATEST':sum(q.get('round')==3 for q in questions)+len(identities),
    'PREV':sum(r['collection']=='26dec2026' for r in notes.values()),**counts
}
page=Path(__file__).with_name('reader.html').read_text()
for key,val in parts.items():
    page=page.replace('@@'+key+'@@',str(val))
page = page.replace('</style>', (ROOT/'scripts/guide.css').read_text() + '</style>', 1)
page = page.replace('</html>', '<script>' + (ROOT/'scripts/guide.js').read_text() + '</script></html>')
assert '@@' not in page
(DOCS/'research.html').write_text(page)
if (DOCS/'index.js').exists():
    # The standalone mirror only needs the reader. Keep the homepage data small.
    series = [{k:r[k] for k in ('id','source','group','author')} for r in identities]
    (DOCS/'series-index.json').write_text(json.dumps(series,ensure_ascii=False,indent=2)+'\n')
print(counts, len(notes), 'embedded notes')
