"""Build a standalone edition of Q223–Q322 and Q433–Q482 with Pandoc and Python 3.10+."""
import csv
from html import escape
from io import StringIO
from pathlib import Path
import runpy
import subprocess
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

here = Path(__file__).resolve().parent
guides = runpy.run_path(str(here/'proof_guides.py'))
boards = guides['strips']
folder = boards['folder']
files = {f: (folder/f).read_bytes() for f in
         ('README.md', 'sources.txt', 'count.py', 'verify.py', 'reverse.mjs', 'results.json')}
proof = subprocess.run(
    ['pandoc', '-f', 'gfm+tex_math_dollars-raw_html', '-t', 'html5', '--mathml', '--wrap=none'],
    input=files['README.md'].decode().split('\n', 1)[1],
    text=True, check=True, capture_output=True)
assert not proof.stderr, proof.stderr
table = StringIO()
rows = csv.writer(table)
rows.writerow(['Question', 'OEIS', 'Order', 'First index', 'Hankel determinant mod 1000003',
               'Rule', 'Original source', 'Illustrated guide'])
cases = []
for q, (title, _) in boards['cards']:
    n, key = q['number'], q['id']
    cert = boards['results'][key]
    rows.writerow([f'Q{n}', key, cert['order'], cert['first'], cert['det'], q['question'],
                   q['url'], f'https://matthew-eucaristo.github.io/math-problems/explore/q{n}.html'])
    cases.append(f"""<details class="case" id="q{n}"{' open' if n == 263 else ''}>
<summary>Q{n} · {escape(title)}</summary>
<p>{escape(q['question'])}</p><p>{escape(q['test'])}</p>
{guides['visual'](str(n))}
<p>{escape(q['why'])}</p>
<a href="#proof">Read the proof</a> · <a href="{q['url']}">{key} on OEIS ↗</a>
</details>""")
files['index.csv'] = table.getvalue().encode()
style = """
body{color:#13243a;font:17px/1.55 system-ui;margin:2rem auto;max-width:48rem;padding:0 16px;overflow-wrap:anywhere}
h1,h2{line-height:1.15;font-family:Georgia,serif}
a,summary{color:#0a634b}summary,button{cursor:pointer}
summary{font-weight:650}.case{border-top:1px solid #ccdcd7;padding:1rem 0}
pre,math[display=block]{display:block;overflow:auto;max-width:100%}
"""
files['index.html'] = f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>150 binary board problems · Proof Index</title>
<style>{style}{(here/'guide.css').read_text()}</style>
<main id="start"><b>Proof Index · Matthew Eucaristo</b><h1>How much history does a binary board need?</h1>
<p>Start with <a href="#q263">Q263</a>. Flip a bit, then choose a length to count all legal boards.
Try <a href="#q272">Q272</a> to see why four rows can require 61 lags. In <a href="#q437">Q437</a>, jump to length one trillion with an 82-lag rule.</p>
<p><a href="#proof">Shared proof and checks</a> · <a href="index.csv">Results table</a> ·
<a href="sources.txt">150 OEIS records</a></p>
<p>Everything needed to read and check the results is included. External links require internet access.
AI-assisted research by Matthew Eucaristo. No claim of priority or peer review.</p>
{''.join(cases)}
<article id="proof"><h2>Proof and verification</h2>{proof.stdout}</article>
<a href="#start">Back to the start</a></main>
<script>{(here/'guide.js').read_text()}
function showCase() {{
    const item = document.getElementById(location.hash.slice(1));
    if (item && item.classList.contains('case')) {{
        item.open = true;
        item.scrollIntoView();
    }}
}}
window.addEventListener('hashchange', showCase);
showCase();
</script></html>""".encode()
dest = here.parent/'docs/binary-boards.zip'
with ZipFile(dest, 'w') as z:
    for name, contents in files.items():
        z.writestr(ZipInfo(name), contents, compress_type=ZIP_DEFLATED, compresslevel=9)
print(len(cases), 'interactive problems and proof,', dest.stat().st_size, 'bytes')
