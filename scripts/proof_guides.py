"""Shared, deterministic figures for the portable reader and individual guides."""
from decimal import Decimal, localcontext
from html import escape as e
from math import cos, sin, pi
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
strips = runpy.run_path(str(HERE / 'strip_guides.py'))
examples = {str(q['number']): example for q, example in strips['cards']}
for line in (HERE / 'guide_examples.txt').read_text().splitlines():
    if line and not line.startswith('#'):
        key, title, *spec = line.split('|')
        assert key not in examples and len(spec) in (0, 3), key
        examples[key] = title, spec


def svg(label, content, height=178):
    return (f'<svg role="img" aria-label="{e(label)}" viewBox="0 0 320 {height}">'
            f'<title>{e(label)}</title>{content}</svg>')


def graph(kind, data, sensors):
    sizes = list(map(int, data.split(',')))
    n = sizes[0]
    if kind == 'bipartite':
        assert sizes == [3, 3]
        points = [(x, y) for x in (69, 251) for y in (22, 89, 156)]
        edges = [(i, j) for i in range(3) for j in range(3, 6)]
    elif kind == 'star':
        points, edges = [(160, 89)], []
        for i, arm in enumerate(sizes):
            a = 2*pi*i/len(sizes) - pi/2
            last = 0
            for j in range(1, arm+1):
                r = 72*j/max(sizes)
                edges.append((last, len(points)))
                last = len(points)
                points.append((160+r*cos(a), 89+r*sin(a)))
    elif kind in ('path', 'fan'):
        points = [(28+264*i/(n-1), 146 if kind == 'fan' else 42) for i in range(n)]
        edges = [(j-1, j) for j in range(1, n)]
        if kind == 'fan':
            points.append((160, 27))
            edges += [(i, n) for i in range(n)]
    else:
        assert kind in ('clique', 'cycle')
        points = [(160+74*sin(2*pi*j/n), 89-74*cos(2*pi*j/n)) for j in range(n)]
        edges = ([(i, j) for i in range(n) for j in range(i)] if kind == 'clique'
                 else [(j, (j+1) % n) for j in range(n)])
    out = ''
    for i, j in edges:
        x, y = points[i]
        u, v = points[j]
        out += f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="#67808c" stroke-width="2.3"/>'
    for i, (x, y) in enumerate(points):
        c = '#12624c' if sensors and i in [0, 1, 3, 4] else '#ff8159'
        out += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="9" fill="{c}" stroke="#13243a" stroke-width="2"/>'
    return svg(f'{kind.capitalize()} with {len(points)} vertices and {len(edges)} edges',
               out, 84 if kind == 'path' else 178)


def chips(items):
    return '<div class="vchips">' + ''.join(f'<span>{e(str(x))}</span>' for x in items) + '</div>'


def roman_chart(kind):
    if kind == 'repairs':
        points = [(32,53),(32,165),(92,110),(165,110),(165,52),(236,110),(296,110),(90,183)]
        paths = ['M92 110L165 52',
                 'M32 53H165 M32 53Q190 -32 236 110 M32 165L165 110 '
                 'M32 165C42 245 282 230 296 110 M32 165L90 183']
        labels = ['One new edge', 'Five new edges']
        alt = ['New edge zb', 'New edges xb, xu, yc, yw and ya']
        notes = ['Join z to b. Now z and w cover all eight vertices.',
                 'Use x and y instead. Remove any dashed edge and the repair fails.']
        panels = []
        for k,path in enumerate(paths):
            content = ('<path d="M32 53L92 110L32 165 M90 183L92 110H296 M165 110V52" '
                       'stroke="#819399" stroke-width="2.5" fill="none"/>'
                       f'<path d="{path}" stroke="#ba3b14" stroke-width="3" stroke-dasharray="6 3" fill="none"/>')
            for i,(x,y) in enumerate(points):
                active = i in ((2,6) if k==0 else (0,1))
                color = '#135d48' if active else '#ffffff'
                ink = 'white' if active else '#13243a'
                content += (f'<circle cx="{x}" cy="{y}" r="15" fill="{color}" stroke="#135d48" stroke-width="1.6"/>'
                            f'<text x="{x}" y="{y+5}" style="fill:{ink}">{"xyzcbuwa"[i]}</text>')
            panels.append(svg(alt[k]+'. '+notes[k],content,230))
    else:
        labels = ['Rook graph','Shrikhande']
        panels,notes = [],[]
        for k,centers in enumerate([[(0,0),(1,1),(2,2)],[(0,0),(1,2),(2,1)]]):
            counts = []
            for i in range(4):
                for j in range(4):
                    steps = [((i-a)%4,(j-b)%4) for a,b in centers]
                    counts.append(sum((dx,dy) in {(0,0),(0,1),(0,3),(1,0),(3,0),(1,1),(3,3)}
                                      if k else dx*dy == 0 for dx,dy in steps))
            total = sum(counts)
            covered = sum(x>0 for x in counts)
            assert (total,covered)==(21,15+k)
            notes.append(f'{total} visits − {covered} covered squares = {total-covered} repeats.')
            cells = ''
            for i,x in enumerate(counts):
                color = 'chosen' if divmod(i,4) in centers else ('visited' if x else 'empty')
                note = 'center, ' if color=='chosen' else ''
                desc = f'Row {i//4+1}, column {i%4+1}, {note}visits {x}'
                cells += f'<strong role="img" aria-label="{desc}" class="{color}">{x}</strong>'
            panels.append(f'<div class="vboard vvisits" style="--cols:4">{cells}</div>')
    controls = ''.join(f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{name}</button>'
                       for i,name in enumerate(labels))
    views = ''.join(f'<div class="vpanel" {"" if i==0 else "hidden"}>{p}<output>{notes[i]}</output></div>'
                    for i,p in enumerate(panels))
    return f'<div class="vchoose">{controls}</div><div aria-live="polite">{views}</div>'


def chart(kind, data, key):
    if kind == 'bases':
        pts = [(160,25), (260,90), (160,155), (60,90)]
        lines = ''.join(f'<path d="M{x} {y}L{u} {v}" stroke="#67808c" stroke-width="2"/>'
                        for i,(x,y) in enumerate(pts) for u,v in pts[:i])
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="19" stroke="#124a38" fill="white"/>'
                       f'<text x="{x}" y="{y+5}">{i}</text>' for i,(x,y) in enumerate(pts,1))
        buttons = ''.join(f'<button type="button" data-vertex="{i}" aria-pressed="false">Vertex {i}</button>'
                          for i in range(1,5))
        return (svg('Every pair of the four vertices is joined',lines+dots,180)
                +f'<div class="vchoose">{buttons}</div><output>Empty set · valid basis 1 of 5</output>')
    if kind == 'runs':
        return (chart('bars', '3 up, 3 down, 3 up=8;3 up, 4 down, 3 up=6',key)
                + '<label>Length of the downward run<input type="range" data-run min="1" max="10" value="3"></label>'
                + '<output>+++ −−− +++ · order 8</output>')
    if kind == 'hub':
        first = data == 'D'
        labels = 'Z*;M' if first else 'Z = Z*;ft'
        high, low = (21,19) if first else (13,7)
        lines = ''.join(f'<path d="M160 64L{x} 125" stroke="#67808c" stroke-width="2"/>'
                        for x in range(35,286,50))
        copies = ''.join(f'<rect x="{x-19}" y="109" width="38" height="32" rx="6" fill="#c3e4d7"/>'
                         f'<text x="{x}" y="130">{data}</text>' for x in range(35,286,50))
        hub = ('<path d="M119 20L160 64L201 20" fill="none" stroke="#67808c" stroke-width="2"/>'
               '<circle cx="119" cy="20" r="10" fill="#df5a32"/><circle cx="201" cy="20" r="10" fill="#df5a32"/>'
               '<circle cx="160" cy="64" r="14" fill="#12624c"/>')
        picture = svg('Example with six blocks. Each line to a block joins the hub to every vertex in it.',
                      lines+hub+copies+'<text x="160" y="166">Example · 6 copies + hub + 2 leaves</text>')
        rows = chart('bars', ';'.join(f'{name}={value}' for name,value in zip(labels.split(';'),(high,low))),key)
        return (picture + rows + f'<label>Copies of {data}<input type="range" data-hub="{data}" min="1" max="30" value="6"></label>'
                + f'<output>6 copies · {105 if first else 69} vertices · gap {high-low}</output>')
    if kind == 'strip':
        return strips['render'](data)
    if kind in ('repairs','visits'):
        return roman_chart(kind)
    rows = data.split(';')
    if kind in ('bars', 'compare'):
        pairs = [r.rsplit('=', 1) for r in rows]
        out = ''
        for name, value in pairs:
            bar = ''
            if kind == 'bars':
                top = max(int(v) for _, v in pairs)
                bar = f'<i><u style="width:{100*int(value)/top:.3f}%"></u></i>'
            out += f'<div class="vrow"><span>{e(name)}</span>{bar}<strong>{e(value)}</strong></div>'
        return out
    if kind == 'flow':
        return '<ol class="vroute">' + ''.join(f'<li>{e(step)}</li>' for step in rows) + '</ol>'
    if kind in ('star', 'fan', 'path', 'cycle', 'clique', 'bipartite'):
        return graph(kind, data, key == '78')
    if kind == 'options':
        assert data == 'i,iii'
        return chips(['(i) possible', '(ii) ruled out', '(iii) possible'])
    if kind == 'word':
        return chips(data)
    if kind == 'tail':
        start, winner = data.split(',')
        return chips([str(int(start)+i)+' · '+winner for i in range(4)]+['…']) + (
            '<p>' + {'L':'Left', 'R':'Right'}[winner] + ' wins whoever moves first.</p>')
    if kind == 'arcs':
        out = '<path d="M25 136H295" stroke="#758a91" stroke-width="2"/>'
        for row in rows:
            i, j = map(int, row.split(','))
            r = (j-i)*41
            out += f'<path d="M{37+82*(i-1)} 136a{r} {r} 0 0 1 {2*r} 0" fill="none" stroke="#12624c" stroke-width="4"/>'
        for i in range(4):
            x = 37+82*i
            out += f'<circle cx="{x}" cy="136" r="8" fill="#ff704d"/><text x="{x}" y="165">{i+1}</text>'
        return svg('Nested pairs 1 to 4 and 2 to 3', out)
    a = list(map(int, data.split(',')))
    if kind == 'period':
        start, period = a
        return chips([start, f'+{period} →', start+period, f'+{period} →', start+2*period])
    if kind == 'spectrum':
        return chips([f'{i} ✓' if i in a else f'{i} ×' for i in range(min(a), max(a)+1)])
    if kind in ('board', 'rook'):
        lines = [a[1]]*a[0] if kind == 'rook' else a
        n = max(lines)
        cells = ''
        for i, size in enumerate(lines):
            for j in range(n):
                label = (i+j) % n + 1
                if j >= size:
                    cells += '<span></span>'
                elif kind == 'rook':
                    cells += f'<button type="button" data-color="{label}" aria-pressed="false" aria-label="Row {i+1}, column {j+1}, color {label}">{label}</button>'
                else:
                    cells += '<strong>●</strong>'
        hint = '<output>Choose a square to highlight its color.</output>' if kind == 'rook' else ''
        return f'<div class="vboard" style="--cols:{n}">{cells}</div>{hint}'
    assert kind in ('rank', 'root')
    n = len(a)
    assert sorted(a) == list(range(1, n+1))
    out = '<path d="M10 8V154H311" fill="none" stroke="#94a6a9"/>'
    for i, rank in enumerate(a):
        x, y = 22+i*276/(n-1), 144-128*(rank-1)/(n-1)
        c = '#12624c' if (rank > 7 if kind == 'root' else i < n//2) else '#b33c17'
        if kind == 'root' and rank == 12:
            c = '#13243a'
        out += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{c}"/><text x="{x:.2f}" y="173">{rank}</text>'
    result = svg('Values in order, height gives rank. '+data, out)
    if kind == 'root':
        result += ('<div class="vchoose"><button type="button" data-groups="3" aria-pressed="true">3 classes</button>'
                   '<button type="button" data-groups="4" aria-pressed="false">4 classes</button></div>'
                   '<output>Size 4 · Need 1 + 2 = 3 classes. The 12 completes the last class.</output>')
    return result


def series(case):
    vals = case['prefix']
    assert case['offset'] == 0
    with localcontext() as ctx:
        ctx.prec = 48
        q = Decimal('-3.1415926535897932384626433832795028841971693993751').exp()
        total = Decimal(0)
        sums = []
        for i, v in enumerate(vals):
            total += v*q**i
            sums.append(f'{total:.12f}')
    scale = max(abs(v) for v in vals[:10])
    plot = '<path d="M0 72H320" stroke="#67808c"/>'
    for i, v in enumerate(vals[:10]):
        h = 60*abs(v)/max(scale, 1)
        c = '#12624c' if v >= 0 else '#b43d18'
        y = 72-h if v >= 0 else 72
        plot += (f'<rect x="{32*i+6}" y="{y:.3f}" width="20" height="{h:.3f}" fill="{c}">'
                 f'<title>b({i}) = {v}</title></rect><text x="{32*i+16}" y="156">{i}</text>')
    graph_html = svg('First ten coefficients by index. '+', '.join(map(str, vals[:10])), plot, 164)
    return (graph_html + f'<label>Last included index k<input type="range" min="0" max="{len(vals)-1}" value="4" '
            f'data-sums="{",".join(sums)}" data-terms="{",".join(map(str, vals))}"></label>'
            f'<output>k = 4 · b(k) = {vals[4]} · sum ≈ {sums[4]}</output>')


def visual(key, case=None):
    if case:
        body = series(case)
        heading = 'First ten coefficients · zero at the line'
        tip = 'Move the slider to sum b(k) × exp(−πk) from index 0 through k. This is a rounded preview. The proof uses the exact product.'
    else:
        _, spec = examples[key]
        if not spec:
            return ''
        kind, data, tip = spec
        body = chart(kind, data, key)
        heading = {'strip':'Try the rule · flip a bit', 'repairs':'Two minimal repairs · eight vertices',
                   'visits':'Visits per square · three centers', 'flow':'How the argument works', 'compare':'Cases side by side',
                   'rank':'Read left to right · height gives rank', 'root':'Read left to right · height gives rank',
                   'tail':'Heap size and winner', 'period':'Heap sizes one period apart',
                   'spectrum':'Possible and impossible counts', 'word':'Last column in order'}.get(kind, 'Worked example')
    return (f'<figure class="viz"><div class="vlabel">{heading}</div>{body}'
            f'<figcaption>{e(tip)}</figcaption></figure>')


def fold(key, case=None):
    if not case and key not in examples:
        return ''
    contents = visual(key, case)
    if not contents:
        return ''
    title = 'Explore the partial sums' if case else examples[key][0]
    return f'<details class="vfold"><summary>{e(title)}</summary>{contents}</details>'
