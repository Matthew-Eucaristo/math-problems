"""Build the static reading list. Pass --pdf-dir to check the pinned downloads."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
AREAS = {
    'A': 'Algebra', 'C': 'Counting', 'D': 'Geometry', 'G': 'Graphs',
    'H': 'Hypergraphs & sets', 'N': 'Number theory', 'O': 'Orders & structures',
    'P': 'Probability', 'R': 'Games', 'X': 'Extremal problems'
}
METHODS = {'B': 'Construct', 'C': 'Compute', 'F': 'Test small cases', 'P': 'Prove'}


def render(item, ref, questions):
    key = item['id']
    s = item['paper'] + 'v' + str(ref['version'])
    page = item['page']
    section = 'Discussion'
    if item['section'] != 'discussion':
        section = escape(item['section'])
    area, method = item['area'], item['method']
    authors = escape(', '.join(ref['authors']))
    progress = ''
    if 'progress' in item:
        number = item['progress']
        q = questions[number]
        assert q['id'] == item['paper'] and q['version'] == ref['version']
        label = {'Partial': 'Partial result', 'Answer': 'Answer'}[q['status']]
        href = f'https://matthew-eucaristo.github.io/math-problems/explore/q{number}.html'
        progress = f'\n<p><a href="{href}">{label} · Q{number}</a> &nbsp;{escape(q["test"])}</p>'
    return f"""<article id="{key}" data-area="{area}" data-method="{method}">
<div class="tags"><a href="#{key}" aria-label="Link to {key}">{key}</a> · {escape(AREAS[area])} · {METHODS[method]}</div>
<h2>{escape(item['question'])}</h2>
<p><b>First step</b> &nbsp;{escape(item['start'])}</p>{progress}
<div class="source"><a href="https://arxiv.org/pdf/{s}#page={page}">{section} · PDF p. {page}</a> &nbsp; arXiv {s} · {escape(ref['date'])}
<div>{escape(ref['title'])}</div>{authors}</div>
</article>"""


def choices(labels, counts):
    return ''.join(f'<option value="{k}">{escape(v)} ({counts[k]})</option>'
                   for k, v in labels.items())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--pdf-dir', type=Path)
    parser.add_argument('--check', action='store_true', help='Fail if the HTML is stale')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Keep assertions enabled.')
    data = json.loads((DOCS/'leads.json').read_text())
    items, refs = data['leads'], data['papers']
    questions = {q['number']:q for q in json.loads((DOCS/'questions.json').read_text())['questions']}
    assert len(items) == len({x['id'] for x in items}) == len({x['question'] for x in items})
    assert set(refs) == {x['paper'] for x in items}
    for sid, ref in refs.items():
        assert re.fullmatch(r'[0-9]{4}\.[0-9]{5}', sid)
        assert isinstance(ref['version'], int) and ref['version'] >= 1
        assert ref['title'] and ref['authors'] and re.fullmatch('[0-9a-f]{64}', ref['sha256'])
        if args.pdf_dir:
            path = args.pdf_dir / f"{sid}v{ref['version']}.pdf"
            assert sha256(path.read_bytes()).hexdigest() == ref['sha256'], path
    for item in items:
        assert re.fullmatch('[ML][0-9]+', item['id'])
        assert item['id'].startswith('L') == (item['section'] == 'discussion')
        assert 1 <= item['page'] <= refs[item['paper']]['pages']
        assert item['question'].strip() and item['start'].strip()
    named = sum(x['id'].startswith('M') for x in items)
    output = Path(__file__).with_name('leads.html').read_text()
    parts = dict(TOTAL=len(items), PAPERS=len(refs), NAMED=named, DISCUSSION=len(items)-named,
                 AREAS=choices(AREAS, Counter(x['area'] for x in items)),
                 METHODS=choices(METHODS, Counter(x['method'] for x in items)),
                 LIST='\n'.join(render(x, refs[x['paper']], questions) for x in items))
    for key, value in parts.items():
        output = output.replace('@@'+key+'@@', str(value))
    assert '@@' not in output
    target = DOCS/'leads.html'
    if args.check:
        assert target.read_text() == output, 'Rebuild with python3 -IB scripts/build_leads.py'
    else:
        target.write_text(output)
    print(f"{len(items)} prompts across {len(refs)} papers. {named} labeled items, {len(items)-named} discussion prompts.")


if __name__ == '__main__':
    main()
