"""Generate crawlable pages, a sitemap, Atom feed and homepage picks from the index."""
from collections import defaultdict
from html import escape as e
import json
from pathlib import Path
import runpy
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent/'docs'
OUT = DOCS/'explore'
BASE = 'https://matthew-eucaristo.github.io/math-problems/'
REPO = 'https://github.com/Matthew-Eucaristo/math-problems'
LICENSE = 'https://creativecommons.org/licenses/by-sa/4.0/'
GUIDES = runpy.run_path(str(HERE/'proof_guides.py'))
examples, visual = GUIDES['examples'], GUIDES['visual']
catalog = json.loads((DOCS/'questions.json').read_text())
papers = {p['id']: p for p in catalog['papers']}
records = json.loads((DOCS/'records.json').read_text())
record_slugs = {r['slug'] for r in records}
notes = {r['slug']: r for r in records + catalog['companion']}
series = json.loads((HERE.parent/'problems/empirical-series/cases.json').read_text())
questions = catalog['questions']
boards = {'q'+str(q['number']) for q, _ in GUIDES['strips']['cards']}
assert [q for q in questions if q['slug']==GUIDES['strips']['SLUG']] == [
    q for q, _ in GUIDES['strips']['cards']]
lookup = defaultdict(list)
for q in questions:
    if q['slug']:
        lookup[q['slug']].append('q'+str(q['number']))
    assert bool(examples[str(q['number'])][1]) == (q['status'] != 'Open')
older = [r for r in records if not lookup[r['slug']]]
assert set(examples) == {str(q['number']) for q in questions} | {r['slug'] for r in older}
for r in older:
    lookup[r['slug']].append('n-'+r['slug'])
OUT.mkdir(exist_ok=True)
pages = {}
paper_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 13}
new_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 14}
spectral_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 15}
sensor_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 16}
kneser_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 17}
parking_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 18}
hamming_batch = {'q'+str(q['number']) for q in questions if q.get('round') == 19}
picks = ['q371', 'q369', 'q368', 'q366', 'q364', 'q363', 'q361', 'q362', 'q360', 'q358', 'q356', 'q359', 'q350', 'q347', 'q355', 'q339', 'q338', 'q343', 'q325', 'q323', 'q336', 'q263', 'q272', 'q254', 'q82', 'q81', 'q83', 'q175', 'q178', 'q205', 'q78', 'q179', 'A389071', 'q108', 'q27', 'q173',
         'q177', 'q25', 'q182', 'q110', 'q54', 'q80']
release = '2026-12-29T15:11:00Z'


def a(url, text):
    return f'<a href="{e(url)}">{e(text)}</a>'


def head(key, title, description):
    url = BASE+'explore/'+key+'.html'
    desc = ' '.join(description.split())
    if len(desc) > 195:
        desc = desc[:192].rsplit(' ', 1)[0]+'…'
    image = BASE+'explore/'+(key if key in picks or key in boards or key in paper_batch or key in new_batch or key in spectral_batch or key in sensor_batch or key in kneser_batch or key in parking_batch or key in hamming_batch else 'index')+'.png'
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Proof Index</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Proof Index">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="{e(title) if key in picks or key in boards or key in paper_batch or key in new_batch or key in spectral_batch or key in sensor_batch or key in kneser_batch or key in parking_batch or key in hamming_batch else 'Proof Index by Matthew Eucaristo'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" href="../feed.xml" type="application/atom+xml" title="Proof Index">
<link rel="icon" href="../mark.svg">
<link rel="stylesheet" href="explore.css"><script src="explore.js" defer></script>
</head><body><header><nav><a href="../"><img alt="" src="../mark.svg" width="30" height="30"><strong>Proof Index</strong></a>
<a href="index.html">All guides →</a></nav></header><main>"""


def end():
    return f"""</main><footer>Matthew Eucaristo · {a('../','Search the archive')} · {a('../feed.xml','Atom feed')} · {a(REPO,'GitHub')}
<br>AI-assisted research notes. Check the scope of each argument and its sources. Publication here does not imply peer review or acceptance by another project.</footer></body></html>"""


def share(key, title, status):
    intent = 'https://twitter.com/intent/tweet?'+urlencode({
        'text': title+' · '+status+' | Proof Index', 'url':BASE+'explore/'+key+'.html'})
    return f"""<div class="actions"><button hidden id="copy-url" type="button" aria-live="polite">Copy link</button>
<input id="address" aria-label="Page URL" readonly hidden>
<button hidden id="share" type="button">Share</button>{a(intent,'Share on X →')} {a('index.html','Browse more guides →')}</div>"""


def publish(key, title, label, status, question, left, right, summary):
    assert key not in pages
    pages[key] = dict(title=title, label=label, status=status, summary=summary)
    # Use a logical reading order on narrow screens. Keep the figure near the result.
    lead, divider, rest = left.partition('<div class="refs">')
    if divider:
        layout = (f'<div class="spread split"><div class="outcome">{lead}</div>'
                  f'<div class="illustration">{right}</div><div class="support">{divider}{rest}</div></div>')
    else:
        layout = f'<div class="spread"><div>{left}</div><div>{right}</div></div>'
    doc = head(key, title+' · '+label, status+' · '+summary)
    doc += f"""<div class="label">{e(label)} <span>{e(status)}</span></div>
<h1>{e(title)}</h1><p class="lead">{e(question)}</p>
{layout}
{share(key,title,status)}{end()}"""
    (OUT/(key+'.html')).write_text(doc+'\n')


def references(r):
    slug = r['slug']
    embedded = bool(r.get('collection'))
    note = '../research.html#'+slug
    folder = REPO+'/tree/'+(r.get('revision') or 'main')+'/problems/'+slug
    proof = note if embedded else folder+'/README.md'
    if not embedded:
        proof = proof.replace('/tree/', '/blob/')
    links = [a(proof, 'Read the argument →'), a(note+'-files' if embedded else folder, 'Code & files')]
    if slug in record_slugs:
        links.append(a('../index.html#'+slug, 'Paper note'))
    return '<div class="refs">'+' '.join(links)+'</div><h2>What was checked</h2><p>'+e(r.get('check') or 'See the written argument and supporting files for assumptions and checks. No Lean verification is listed for this note.')+'</p>'


def source(text, url, label):
    return f'<h2>Original source</h2><p class="source">{e(text)}<br>{a(url,label+" →")}</p>'


for q in questions:
    key = str(q['number'])
    title = examples[key][0]
    label = 'Q'+key.zfill(3)+' · '+q['group']
    if 'url' in q:
        src = source(q['source']+' · '+q['section'], q['url'], q['id'])
    else:
        p = papers[q['id']]
        ref = q['id']+'v'+str(q['version'])
        src = source(p['title']+' · '+', '.join(p['authors'])+' · '+q['section'],
                     f"https://arxiv.org/pdf/{ref}#page={q['page']}", 'arXiv '+ref+' · p. '+str(q['page']))
    if 'q'+key in hamming_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q368-Q371','Explore all four Hamming graph notes')+'</p>'
    if 'q'+key in parking_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q363-Q367','Explore all five parking questions')+'</p>'
    if 'q'+key in kneser_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q361-Q362','Compare both Kneser questions')+'</p>'
    if 'q'+key in sensor_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q356-Q360','All five questions on anonymous sensors')+'</p>'
    if 'q'+key in spectral_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q344-Q355','All 12 questions on graph spectra')+'</p>'
    if 'q'+key in new_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q338-Q343','All six results from these two papers')+'</p>'
    if 'q'+key in paper_batch:
        src += '<p class="source">'+a('../?view=entries&q=Q323-Q337','All 15 questions from these five papers')+'</p>'
    if 'q'+key in boards:
        revision = '60567c3605c2f31af858d85360bd6401a7f0112d'
        record = f"https://raw.githubusercontent.com/oeis/oeisdata/{revision}/seq/{q['id'][:4]}/{q['id']}.seq"
        src += '<p class="source">'+a(record, 'Original definition, examples and formula (text)')+'</p>'
        src += '<p class="source">'+a('../?view=entries&q=binary+boards','All 100 board problems')+'</p>'
    if q['slug']:
        left = ('<h2>'+('Partial result' if q['status']=='Partial' else 'Answer')+'</h2><p>'+
                e(q['test'])+'</p>'+references(notes[q['slug']]))
        right = visual(key)+'<h2>Key idea</h2><p>'+e(q['why'])+'</p>'
    else:
        left = '<h2>A starting point</h2><p>'+e(q['why'])+'</p>'
        right = ('<h2>What to test</h2><p>'+e(q['test'])+'</p>'
                 '<p class="source">No complete answer is recorded here. Check the latest literature before starting.</p>'+
                 a('../research.html#q'+key, 'Open the research card →'))
    publish('q'+key, title, label, 'Open here' if not q['slug'] else q['status'],
            q['question'], left+src, right, q['test'] if q['slug'] else q['question'])

for r in older:
    slug = r['slug']
    ref = r['id']+('v'+str(r['paperVersion']) if r.get('paperVersion') else '')
    src = source(r['title']+' · '+', '.join(r['authors'])+' · '+r['section'],
                 'https://arxiv.org/abs/'+ref, 'arXiv '+ref)
    updates = [a(lookup[x][0]+'.html', notes[x]['name']) for x in r.get('followup', [])]
    latest = '<h2>Later work</h2><p>'+' · '.join(updates)+'</p>' if updates else ''
    publish('n-'+slug, examples[slug][0], 'Paper note · '+r['id'], r['kind'], r['question'],
            latest+'<h2>Result</h2><p>'+e(r['answer'])+'</p>'+references(r)+src, visual(slug), r['answer'])

for c in series:
    key, seq = c['id'], c['source']
    title = 'Summing '+seq+' with exponential weights'
    label = key+' · '+c['group']
    question = 'What is the sum of b(k) × exp(−πk) for k ≥ 0, when b(k) is the term at index k of '+seq+'?'
    left = f"""<h2>Exact value</h2><p class="formula">{e(c['rhs'])}</p>
<div class="refs">{a('../research.html#'+key,'Exact substitution →')} {a('../research.html#empirical-series','Shared proof')} {a('../research.html#empirical-series-verify.py','Code')}</div>
<h2>Why this works</h2><p>Put q = exp(−π). Write P<sub>d</sub> for the infinite product of 1 − q<sup>dm</sup> over m ≥ 1. The generating function becomes</p>
<p class="formula">{e(c['product'])}</p>
<p>The shared evaluation theorem reduces the product and the proposed value to the same expression.</p>
<p class="formula">{e(c['normal'])}</p><p class="source">G = Γ(3/4), U = 1 + √3, V = 1 + √2. The symbols * and ^ indicate multiplication and powers.</p>"""
    right = visual(key,c)+f"""<h2>Sequence and formula</h2><p>{e(c['title'])}</p>
<p class="source">{a('https://oeis.org/'+seq,seq)} by {e(c['author'])}. Formula for {a('https://oeis.org/'+key,key)} by {e(c['attribution'])}. Adapted from OEIS © OEIS Foundation under {a(LICENSE,'CC BY-SA 4.0')}.</p>"""
    publish(key, title, label, 'Series evaluation', question, left, right, question)

intro = 'Browse research questions, paper notes and exact series evaluations. Each series uses the same evaluation theorem.'
index = head('index', 'All guides', intro)+'<h1>All guides</h1><p class="lead">'+intro+'</p>'
groups = [('questions','Research questions','q'),('notes','Additional paper notes','n-'),('series','Series evaluations','A')]
index += '<div class="refs">'+' '.join(a('#'+i,title) for i,title,_ in groups)+'</div>'
for anchor, name, prefix in groups:
    items = [f"""<li><small>{e(r['label'])} · {e(r['status'])}</small>{a(k+'.html',r['title'])}</li>"""
             for k,r in pages.items() if k.startswith(prefix)]
    index += f'<h2 id="{anchor}">{name} · {len(items)}</h2><ul class="directory">'+'\n'.join(items)+'</ul>'
(OUT/'index.html').write_text(index+end()+'\n')
for ext in ('css','js'):
    (OUT/('explore.'+ext)).write_text('\n'.join((HERE/(file+'.'+ext)).read_text() for file in ['explore','guide']))
data = dict(titles={k:v['title'] for k,v in pages.items() if k.startswith('q')},
            notes=lookup, daily=[dict(key=k, **pages[k]) for k in picks])
(DOCS/'guide-map.js').write_text('window.proofGuides = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n')
urls = [BASE, BASE+'cerita/desember.html', BASE+'research.html', BASE+'explore/index.html']+[BASE+'explore/'+k+'.html' for k in pages]
(DOCS/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join('<url><loc>'+url+'</loc></url>\n' for url in urls)+'</urlset>\n')
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<title>Proof Index · Selected guides</title><id>{BASE}feed.xml</id>
<link rel="self" href="{BASE}feed.xml"/><link href="{BASE}"/>
<author><name>Matthew Eucaristo</name></author><updated>{release}</updated>
"""
for k in picks:
    item = pages[k]
    url = BASE+'explore/'+k+'.html'
    stamp = release if k in hamming_batch else ('2026-12-29T14:28:00Z' if k in parking_batch else '2026-12-29T13:54:00Z' if k in kneser_batch else '2026-12-29T13:30:00Z' if k in sensor_batch else '2026-12-29T12:49:00Z' if k in spectral_batch else '2026-12-29T12:07:00Z' if k in new_batch else '2026-12-29T09:00:00Z' if k in paper_batch else '2026-12-28T23:20:00Z' if k in boards else
        '2026-12-27T09:30:00Z' if k in ('q82','q81','q83') else '2026-12-27T08:00:00Z')
    feed += f"""<entry><id>{url}</id><link href="{url}"/><updated>{stamp}</updated>
<title>{e(item['title'])}</title><summary>{e(item['status']+' · '+item['summary'])}</summary></entry>
"""
(DOCS/'feed.xml').write_text(feed+'</feed>\n')
print(len(pages), 'pages,', len(urls), 'sitemap URLs,',len(picks),'selected guides')
