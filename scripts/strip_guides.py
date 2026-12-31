"""Generate the board, formula and replay data from the same OEIS records."""
from html import escape
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'binary-neighbor-recurrences'
folder = (ROOT/'problems' if (ROOT/'problems').exists() else ROOT)/SLUG
lib = runpy.run_path(str(folder/'verify.py'))
results = json.loads((folder/'results.json').read_text())
sources = lib['records'](folder/'sources.txt')
assert len(sources) == 150 and set(sources) == set(results)
directions = {
    'HVDA': 'all eight king moves',
    'HVA': 'left, right, up, down, up-right and down-left',
    'HDA': 'left, right and all four diagonals',
    'HA': 'left, right, up-right and down-left',
    'HV': 'left, right, up and down',
}


def join(items):
    return ', '.join(map(str, items))


def polynomial(coeff, recurrent=False):
    terms = []
    for i, value in enumerate(coeff):
        if not value:
            continue
        sign = (' − ' if terms else '−') if value < 0 else (' + ' if terms else '')
        base = (f'a(n−{i})' if recurrent else
                '' if not i else 'x' if i == 1 else f'x<sup>{i}</sup>')
        scale = str(abs(value)) if abs(value) != 1 or not base else ''
        terms.append(sign+scale+base)
    return ''.join(terms) or '0'


def card(number, key):
    raw = sources[key]
    rule = lib['parse'](raw)
    item = results[key]
    allowed = join(rule['allowed'])
    w, r, s = rule['width'], item['order'], item['first']
    dims = f'n × {w}' if rule['rows'] else f'{w} × n'
    side = 'different' if rule['different'] else 'matching'
    colors = 'the opposite bit' if rule['different'] else 'the same bit'
    shape = directions[rule['moves']]
    relation = 'Each cell counts neighbors with '+colors+' in these directions — '+shape+'.'
    title = f'{key} · {dims} boards with {allowed} {side} neighbors'
    title = {263:'Why do two past counts suffice?', 272:'Why does a four-row board need 61 lags?',
             254:'Can a cell have at most one match?',
             433:'Can there be eight boards at length two and none at three?',
             437:'Why do five columns need 82 past counts?',
             445:'When does a three-term rule start working?'}.get(number, title)
    year = next(x[-4:] for x in raw.splitlines() if x.startswith('%A '))
    question = (f'On a binary board of size {dims}, fix the top left bit to 0. {relation} '
                f'Only counts in {{{allowed}}} are allowed, including at the boundary. '
                f'Does the proposed recurrence for {key} hold for all n ≥ {s}?')
    result = (f'Yes. The rule first holds permanently at n = {s}. '
              f'Its order {r} is minimal even if the start is delayed. '
              f'The first four board counts are {join(rule["prefix"][:4])}.')
    why = (f'Two consecutive slices give {4**w} states. The recurrence fails at n = {s-1} '
           f'and passes from {s} through {s-1+4**w}. Cayley–Hamilton then forces it forever. '
           f'The {r} × {r} Hankel determinant starting at n = {s-r} is {item["det"]} modulo 1,000,003. '
           'Its nonzero value rules out every smaller order.')
    if w == 5:
        gap = abs(item['numerator'][-1])
        why += (f' At length {s-1} the proposed rule misses by {gap}. '
                f'A linear model that starts at the first term needs {s-1} coordinates. '
                f'The {s-1} by {s-1} Hankel matrix starting at n = 1 has nonzero determinant.')
    q = dict(id=key, slug=SLUG, source=f'R. H. Hardin · OEIS · {year}',
             section='Empirical recurrence', question=question, why=why, test=result, status='Answer',
             url='https://oeis.org/'+key, group='Binary boards', round=33 if w == 5 else 5, number=number, recent=True)
    tip = ('Flip a bit. Each small number counts neighbors with '+colors+'. '
           'The × symbol marks a count outside the allowed set. The top left bit stays zero.')
    return q, (title, ('strip', key, tip))


cards = []
for start, wide in ((223, False), (433, True)):
    keys = sorted(k for k, src in sources.items() if (lib['parse'](src)['width'] == 5) == wide)
    assert len(keys) == (50 if wide else 100)
    cards.extend(card(i, key) for i, key in enumerate(keys, start))


def render(key):
    src = sources[key]
    rule = lib['parse'](src)
    cert = results[key]
    lag, num = rule['lag'], cert['numerator']
    _, size, boards = lib['examples'](src)
    b = boards[0]
    h, w = len(b), len(b[0])
    cells = []
    for i, row in enumerate(b):
        for j, bit in enumerate(row):
            count = sum((b[i+x][j+y] != bit) == rule['different']
                        for x, y in lib['moves'](rule) if 0 <= i+x < h and 0 <= j+y < w)
            assert count in rule['allowed']
            lock = '' if i or j else ' disabled'
            cells.append(f'<button type="button" data-bit="{bit}" aria-pressed="{str(bit=="1").lower()}"'
                         f' aria-label="Row {i+1}, column {j+1}, bit {bit}, count {count}"{lock}>'
                         f'<b>{bit}</b><small>{count}</small></button>')
    attrs = dict(rows=h, cols=w, moves=rule['moves'], allowed=join(rule['allowed']),
                 diff=int(rule['different']), initial=''.join(b), lag=join(lag), num=join(num))
    data = ' '.join(f'data-{k}="{escape(str(v))}"' for k,v in attrs.items())
    rel = 'Different' if rule['different'] else 'Matching'
    first = cert['first']
    return f"""<div class="strip" {data}>
<p>{rel} neighbors ∈ {{{join(rule['allowed'])}}}</p>
<div class="stripboard" style="--w:{w}" role="group" aria-label="Bit board with neighbor counts">{''.join(cells)}</div>
<output aria-live="polite">All {w*h} cells pass.</output>
<button type="button" data-restore>Reset board</button>
<label>Count all boards at length n
<input type="range" min="1" max="100" value="{size}" data-length></label>
<output class="stripvalue">a({size}) = {rule['prefix'][size-1]}</output>
<div class="vchoose"><button type="button" data-jump="1000">n = 1,000</button>
<button type="button" data-jump="1000000000000">n = 1 trillion</button></div>
<output data-residue aria-live="polite">Choose a large length to see the remainder after division by 1,000,000,007.</output>
<details><summary>Recurrence and generating function</summary>
<p>For n ≥ {first},</p><p>a(n) = {polynomial([0]+lag, True)}.</p>
<p>The count a(n) is the coefficient of x<sup>n</sup> in P(x) / Q(x).</p>
<p>P(x) = {polynomial(num)}</p><p>Q(x) = {polynomial([1]+[-v for v in lag])}</p>
<p>Source and example by R. H. Hardin, {key}. Adapted from OEIS © OEIS Foundation and contributors under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>
</details></div>"""
