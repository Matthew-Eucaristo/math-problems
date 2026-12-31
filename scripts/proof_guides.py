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


def layer_chart(slug):
    """Read the published grids so the interactive examples share their certificates."""
    from itertools import combinations
    root = HERE.parent
    folder = (root/'problems' if (root/'problems').exists() else root)/slug
    if slug == 'box-52':
        layers = [b.splitlines() for b in (folder/'layers.txt').read_text().strip().split('\n\n')]
    else:
        layers = [[''.join(map(str, row)) for row in g]
                  for g in runpy.run_path(str(folder/'verify.py'))['layers']()]
    rows, cols = len(layers[0]), len(layers[0][0])
    masks = [''.join(layer) for layer in layers]
    marks = []
    for a, b in combinations(range(rows), 2):
        for i, j in combinations(range(cols), 2):
            if len({layers[0][v][u] for v in (a, b) for u in (i, j)}) == 1:
                marks.append((a,b,i,j))
    top, bottom, left, right = marks[0]
    cells = ''
    for i in range(rows):
        for j in range(cols):
            x, y = 30 + 40*j, 30 + i*40
            bit = int(layers[0][i][j])
            color = '#17614f' if bit else '#f9fffa'
            text = 'white' if bit else '#13243a'
            cells += (f'<g data-cell="{i*cols+j}"><rect x="{x}" y="{y}" width="33" height="33" '
                      f'rx="6" fill="{color}" stroke="#96b4aa"/><text x="{x+16.5}" y="{y+22}" '
                      f'style="fill:{text}">{bit}</text></g>')
    ticks = ''.join(f'<text x="{46+j*40}" y="19">{j}</text>' for j in range(cols))
    ticks += ''.join(f'<text x="15" y="{52+i*40}">{i}</text>' for i in range(rows))
    box = (f'<rect data-frame="" x="{29+40*left}" y="{29+40*top}" width="{35+40*(right-left)}" '
           f'height="{35+40*(bottom-top)}" fill="none" stroke="#e05b23" stroke-width="4" rx="7"/>')
    title = (f'Layer 1 of {len(layers)} · rectangle 1 of {len(marks)} · rows {top} and {bottom} '
             f'· columns {left} and {right} · color {layers[0][top][left]}')
    image = svg(title,ticks+cells+box,40+40*rows)
    return (f'<div data-layers="{",".join(masks)}" data-cols="{cols}">{image}'
            f'<label>Layer<input type="range" data-level max="{len(layers)}" min="1" value="1"></label>'
            f'<label>Rectangle<input type="range" data-mark max="{len(marks)}" min="1" value="1"></label>'
            f'<output aria-live="polite">{title}</output>'
            f'<div class="vchoose"><button type="button" data-test-stack>Check all {len(layers)} layers</button></div>'
            '<output data-result aria-live="polite"></output></div>')


def interval_chart():
    # In degree 4 and discount 4/5 the first forcing ranges are [2/57,1/13], [1/13,1/6].
    x = 24 + 272*6/13
    start = 24 + 272*12/57
    graphic = ('<text x="160" y="21">Degree 4 · two forcing ranges</text>'
               '<path d="M24 108H296" stroke="#859392" stroke-width="1.5"/>'
               f'<rect data-first x="{x}" y="40" width="{296-x}" height="19" rx="4" fill="#14694f"/>'
               f'<rect data-second x="{start}" y="78" width="{x-start}" height="19" rx="4" fill="#c94619"/>'
               f'<line data-join x1="{x}" y1="32" x2="{x}" y2="112" stroke="#102e32" stroke-dasharray="4 2" stroke-width="2"/>'
               '<text x="24" y="130">0</text><text data-end x="280" y="130">0.167</text>'
               '<text data-touch x="160" y="159">Shared endpoint · 0.07692</text>')
    return (svg('Two consecutive intervals meeting in degree four',graphic,170)
            + '<label>Discount<input type="range" data-discount min="50" max="95" value="80"></label>'
            + '<output>λ = 0.80 · the two ranges meet at 0.07692</output>')


def spectral_chart(key):
    def text(x, y, s, size=14, attr=''):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {attr}>{e(str(s))}</text>'

    def line(x1, y1, x2, y2, color='#71978d', weight=2, attr=''):
        return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" '
                f'stroke-width="{weight}" stroke-linecap="round" {attr}/>')

    def dot(x, y, r=6, color='#14694f', attr=''):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="white" stroke-width="1.5" {attr}/>'

    def box(x, y, w, h, fill):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}"/>'

    def tabs(panels):
        buttons = ''.join(f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{e(name)}</button>'
                          for i, (name, _) in enumerate(panels))
        return '<div class="vchoose">'+buttons+'</div>'+''.join(
            '<div class="vpanel"'+(' hidden' if i else '')+'>'+body+'</div>' for i, (_, body) in enumerate(panels))

    def network(points, edges, orange):
        return (''.join(line(*points[i], *points[j], weight=1.8) for i, j in edges) +
                ''.join(dot(x, y, 7, '#bc4519' if i in orange else '#14694f') for i, (x, y) in enumerate(points)))

    def slider(kind, label, low, high, start, result):
        return (f'<label>{e(label)}<input type="range" data-spectral="{kind}" min="{low}" max="{high}" '
                f'value="{start}"></label><output>{e(result)}</output>')

    if key == '344':
        panels = []
        for name, v in [('Vector A', [-1,-1,1,1,0,0,0,0]), ('Vector B', [2,2,-2,0,-1,1,-1,1])]:
            body = text(160, 16, 'Eight coordinates')
            for i, z in enumerate(v):
                x = 24+39*i
                body += box(x-17, 32, 34, 32, '#fbdcc5' if z < 0 else '#bfddd0' if z else '#fff')
                body += text(x, 53, z)+text(x, 144, 8*z)
                body += box(x-17, 123, 34, 31, 'none')
            body += line(28, 96, 94, 96)+line(226, 96, 292, 96)+text(160, 101, 'Multiply by DQ')
            body += text(160, 180, 'Each value is multiplied by 8')
            panels.append((name, svg('Before and after matrix multiplication. '+name, body, 192)))
        return tabs(panels)
    if key == '345':
        cases = []
        for used in ([], [0], [1], [2], [0, 2]):
            body = text(160, 20, 'Four blocks · three possible edges')
            for i in range(3):
                body += line(37+82*i, 72, 119+82*i, 72, '#bd471d' if i in used else '#bdd3ca',
                             7 if i in used else 2)
            for i in range(4):
                on = i in used or i-1 in used
                body += dot(37+82*i, 72, 12, '#bd471d' if on else '#12624c')+text(37+82*i, 107, i+1)
            factors = ['−e'+'₂₃₄'[i]+'²' for i in used]+['f'+'₁₂₃₄'[i] for i in range(4) if i not in used and i-1 not in used]
            body += text(160, 150, ' × '.join(factors), 17)
            cases.append(('No edge' if not used else ' + '.join(str(i+1)+'–'+str(i+2) for i in used),
                          svg('One path matching. Product '+' times '.join(factors), body, 170)))
        return tabs(cases)
    if key == '346':
        body = ''
        for j, (word, edges) in enumerate([('0001', [(0,3),(1,3),(2,3)]), ('0110', [(0,1),(1,2),(2,0)])]):
            x = 82+156*j
            pts = [(x,38), (x-49,113), (x+49,113), (x,84)]
            if j:
                pts[-1] = (x+51, 42)
            body += network(pts, edges, [3])+text(x, 151, word, 18)
        return svg('The two four-vertex prefixes. The last vertex is orange.', body, 165)
    if key in ('347','348'):
        dist = key == '347'
        a = 1 if dist else 2
        body = text(160, 16, 'One apex · opposite branches')
        for i, x in enumerate((74,246)):
            body += line(160, 39, x, 72)+box(x-54, 60, 108, 34, '#c7e5d7' if not i else '#ffddc8')
            body += text(x, 82, '+ branch' if not i else '− branch')
        m = 3
        lo, hi = 0, 1/(2*m+1)
        for _ in range(45):
            t = (lo+hi)/2
            if t**3-t*t-(2*m+1)*t+1 > 0:
                lo = t
            else:
                hi = t
        start = -2-a*t
        body += dot(160, 39, 9)+line(20, 138, 300, 138)+line(300, 130, 300, 146)
        body += dot(round(300-280*t/0.35, 3), 138, 8, '#bc4519', 'data-spectral-point=""')
        body += text(26, 168, '−2.35' if dist else '−2.7')+text(300, 168, '−2')
        return (svg('Opposite vectors on two branches. The eigenvalue approaches −2 from the left.', body, 178)
                +slider('distance' if dist else 'ecc', 'Disjoint edges per branch', 1, 50, m,
                        f'3 edges · 17 vertices · eigenvalue ≈ −{abs(start):.5f}'))
    if key == '349':
        panels = []
        for i in (0, 1):
            body = ''
            for j, x in enumerate((79,241)):
                body += line(x, 49, x, 114)+box(x-67, 17, 134, 39, '#c2e2d2' if j == i else '#fbdcc5')
                body += text(x, 42, '3 cliques of 4' if j == i else '2 copies of K₃,₃')
                body += box(x-67, 106, 134, 39, '#fff')+text(x, 130, 'Two isolates' if not j else 'One edge')
            body += text(160, 85, 'join')
            panels.append(('After' if i else 'Before', svg('Each vertical line adds every edge between the two groups.', body, 155)))
        return tabs(panels)
    if key == '350':
        panels = []
        for c, roots in [(6, ['No root mod 11', 'Not integral']), (12, ['−6, 3, 20', 'All integral'])]:
            body = text(160, 25, 'Sizes of the three retained blocks')
            for j, z in enumerate((7,5,c)):
                x = 62+98*j
                body += box(x-41, 43, 82, 47, '#c2e2d2' if j != 2 else '#ffddc8')+text(x, 74, z, 22)
            body += text(160, 125, roots[0], 18)+text(160, 151, roots[1])
            panels.append(('Published' if c == 6 else 'Corrected', svg('Cubic test for 7, 5, '+str(c)+'. '+roots[1], body, 165)))
        return tabs(panels)
    if key in ('351', '355'):
        left = [(52,44),(108,44),(80,88),(30,126),(64,148),(106,148),(136,117)]
        right = [(189,84),(291,84),(222,35),(257,35),(222,129),(257,129),(241,167)]
        pairs = [(i,j) for i in range(7) for j in range(i)]
        body = (text(80, 15, 'Threshold')+text(240, 15, 'Induced C₄*')
                +network(left, [(i,j) for i,j in pairs if j < 3 or (i,j) == (4,3)], [0,1,2])
                +network(right, [(i,j) for i,j in pairs if (j < 2 <= i or 2 <= j < i < 6)], [0,1,2,6])
                +text(160, 199, '* Orange at right is an induced cycle', 13))
        return svg('Two seven-vertex graphs with the same adjacency spectrum. The four orange vertices at right induce a cycle.', body, 212)
    if key == '352':
        body = text(160, 17, 'Start with three independent edges')
        for x in (62,160,258):
            body += line(x-22,48,x+22,48)+dot(x-22,48)+dot(x+22,48)
        body += box(16, 75, 288, 31, '#c2e2d2')+text(160, 96, 'Join a triangle to all six vertices')
        body += box(16, 115, 288, 31, '#fff')+text(160,136,'Add a single isolated vertex')
        body += box(16, 155, 288, 31, '#ffddc8')+text(160,176,'Join a final edge to everything')
        return (svg('Construction at width three. Each original edge contributes a free coordinate.', body, 195)
                +slider('edges','Change the starting edge count',1,40,3,'Width 3 · 12 vertices · multiplicity 3 at −3'))
    if key == '353':
        body = text(160, 18, 'Largest multiplicity at each width')
        for i, (q, dq) in enumerate(((1,2),(3,3),(4,4),(5,6),(7,7),(8,9),(10,10),(11,12))):
            x = 31+37*i
            body += box(x-12,154-10*q,11,10*q,'#12624c')+box(x+1,154-10*dq,11,10*dq,'#bd471d')
            body += text(x,174,i+1)
        body += dot(89,202,6)+text(111,207,'Q')+dot(190,202,6,'#bd471d')+text(218,207,'DQ')
        return (svg('Paired bars at widths one through eight. The orange bar is taller at one and at even widths from four.', body, 218)
                +slider('width','Compare at a chosen width',1,60,4,'Width 4 · Q has 5 · DQ has 6'))
    assert key == '354'
    body = text(160, 26, 'Only ±1 can occur in the shaded band')
    body += box(61,52,198,64,'#c2e2d2')+line(20,84,300,84)
    for x, label in [(61,'−√2'),(90,'−1'),(160,'0'),(230,'1'),(259,'√2')]:
        body += line(x,79,x,89)+text(x,142 if x in (61,259) else 111,label)
        if x in (90,230):
            body += dot(x,84,7,'#12624c')
        elif x != 160:
            body += line(x,53,x,115,'#b7461e',2,'stroke-dasharray="4 4"')
    return svg('Closed interval from minus root two through root two, except for minus one and one.', body, 155)


def sensor_chart(key):
    def text(x, y, label, size=14, attr=''):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {attr}>{e(str(label))}</text>'

    def line(a, b, attr=''):
        return (f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#658b80" '
                f'stroke-width="2" {attr}/>')

    def button(label, name, on):
        return (f'<button type="button" data-{name}="{label}" aria-pressed="{str(on).lower()}" '
                f'style="min-width:42px">{label}</button>')

    def slider(kind, label, low, high, start, output):
        return (f'<label>{e(label)}<input type="range" data-sensor-scale="{kind}" min="{low}" max="{high}" '
                f'value="{start}"></label><output>{e(output)}</output>')

    if key == '356':
        body = text(198, 20, 'Distance from the edge')
        for col in range(4):
            body += text(111+58*col, 44, col)
        for i, edge in enumerate(('1 → 2', '0 → 4')):
            y = 52+52*i
            body += text(37, y+27, edge, 16, f'data-half="{i}"')
            for j, value in enumerate((0,1,5,3)):
                x = 86+58*j
                color = '#bfe1d3' if i == 0 else '#ffdfc8'
                body += f'<rect x="{x}" y="{y}" width="50" height="42" rx="6" fill="{color}"/>'
                body += text(x+25, y+28, value, 17, f'data-reading="{i}-{j}"')
        return svg('Two edges in the normalized sensor pattern. Counts are listed by distance.', body, 158) + slider(
            'edge', 'Original vertices', 3, 25, 6, 'n = 6 · 9 sensors · identical counts')

    if key in ('357', '358'):
        if key == '357':
            labels = list('012345')+[f'{i}{j}' for j in range(1,6) for i in range(j)]
            chosen = '0 1 05 12 14 15 34 35 45'.split()
            edges = [f'{label} {end}' for label in labels[6:] for end in label]
            groups = (labels[:6], labels[6:])
            points = [(32+51*i, 26) for i in range(6)]
            points.extend((32+51*int(j), 65+32*int(i)) for i,j in labels[6:])
            body = (text(62, 139, 'Originals ↑') + text(62, 164, 'Pairs →')
                    +text(62, 190, 'Green = on', 13))
            title = 'Six originals followed by fifteen middle vertices. Select any sensor below.'
        else:
            labels = list('abcdefghijk')
            chosen = labels
            groups = [labels]
            # The same G2 relabelling used in all-landmarks/blocks.txt.
            edges = [' '.join(pair) for pair in
                     'ae ag ah ai aj bf bh bi bj bk ch cj ck dh di eg ei ej fh fj fk gh hi hj ij'.split()]
            points = [(209, 162), (25, 104), (159, 24), (59, 176), (276, 204), (105, 73),
                      (291, 134), (126, 134), (142, 205), (208, 92), (66, 18)]
            coords = dict(zip(labels, points))
            body = ''.join(line(coords[i], coords[j]) for i, j in (edge.split() for edge in edges))
            title = 'Allikvere’s eleven-vertex graph G₂. Use the letter buttons to select sensors.'
        for name, (x, y) in zip(labels, points):
            color = '#12624c' if name in chosen else '#fff'
            ink = 'white' if name in chosen else '#13243a'
            body += (f'<circle cx="{x}" cy="{y}" r="14" fill="{color}" stroke="#12624c" '
                     f'stroke-width="1.5" data-dot="{name}"/>')
            body += text(x, y+5, name, 14, f'data-ink="{name}"').replace('px"', f'px;fill:{ink}"')
        controls = ''.join('<div class="vchoose">'+''.join(
            button(name, 'sensor', name in chosen) for name in group)+'</div>' for group in groups)
        if key == '357':
            controls = controls.replace('</div><div', '</div><div style="margin-top:14px"')
        controls += ('<div class="vchoose" style="margin-top:14px"><button type="button" '
                     'data-preset="initial">Restore example</button><button type="button" '
                     'data-preset="clear">Clear</button></div>')
        return (f'<div data-network="{",".join(edges)}" data-start="{" ".join(chosen)}">'
                +svg(title, body, 217 if key == '357' else 224)+controls+
                f'<output>{len(chosen)} sensors · {len(labels)} of {len(labels)} distinct reports. Every vertex is identified.</output></div>')

    if key == '359':
        body = text(160, 18, 'Block sizes')
        for i in range(10):
            x = 25+67*(i if i < 5 else 9-i)
            y = 39 if i < 5 else 111
            start = (11,11,11,11,12,13,13)
            show = '' if i < len(start) else ' style="display:none"'
            word = start[i] if i < len(start) else ''
            content = line(prev, (x,y+19)) if i else ''
            content += (f'<rect x="{x-22}" y="{y}" width="44" height="38" rx="8" '
                        f'fill="{"#ffddc8" if word != 11 else "#bfe1d3"}"/>')
            body += f'<g data-block="{i}"{show}>{content}{text(x, y+25, word, 17)}</g>'
            prev = ((x-22 if i > 4 else x+22), y+19) if i != 4 else (x, y+38)
        return svg('Follow the path from the upper left, then back from right to left.', body, 167)+slider(
            'chain', 'Total vertices', 78, 110, 82, '82 vertices · 7 blocks · diameter 8')

    assert key == '360'
    points = dict(zip('ABCD', [(78,35),(242,35),(78,169),(242,169)]))
    edges = ('AB', 'AC', 'AD', 'BC', 'BD', 'CD')
    chosen = ('AB', 'BC', 'CD')
    body = ''
    for pair in edges:
        a, b = pair
        appearance = 'stroke-dasharray="4 5" opacity=".36"' if pair not in chosen else ''
        body += line(points[a], points[b], f'data-freeline="{pair}" {appearance}')
    for i, (key, (x, y)) in enumerate(points.items()):
        body += f'<circle cx="{x}" cy="{y}" r="18" fill="#bfe1d3"/>'
        body += text(x, y+5, key, 16) + text(x+(-47 if x < 160 else 47), y+5, ['1,2','1,3','2,3','1,2,3'][i], 13)
    return (svg('Four fixed marker tags. Solid lines are selected edges.', body, 205)
            +'<div class="vchoose">'+''.join(button(pair, 'free', pair in chosen) for pair in edges)+'</div>'
            +'<output>3 edges selected · 6 binary choices · 64 possible graphs</output>')


def kneser_chart(key):
    def text(x, y, label, size=14, attr=''):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {attr}>{e(str(label))}</text>'

    def button(kind,label,on):
        return (f'<button type="button" data-{kind}="{label}" aria-pressed="{str(on).lower()}" '
                f'style="min-width:26px">{label}</button>')

    if key == '361':
        # Every bar uses the shared total of omitted sets as its denominator.
        body = ''
        for i,(label,n) in enumerate([('Best block list · busiest point',12393),
                                      ('Spare point · its frequency',17496)]):
            y = 6+76*i
            color = '#bfe1d3' if not i else '#ffdbbb'
            body += text(160,y+15,label)
            body += f'<rect x="10" y="{y+24}" width="300" height="38" rx="7" fill="#ebeff2"/>'
            body += (f'<rect x="10" y="{y+24}" width="{300*n/24057:.3f}" height="38" rx="7" '
                     f'fill="{color}" data-freq-bar="{i}"/>')
            body += text(160,y+49,f'{n:,} of 24,057',16,f'data-freq-text="{i}"')
        return (svg('Number of omitted sets containing the indicated point. Both bars use the same scale.',body,154)
                +'<label>Number of colors<input type="range" data-kneser-colors min="8" max="25" value="8"></label>'
                +'<output>8 colors · 25 points · a gap of 5,103</output>')

    assert key == '362'
    body = ''
    for j, pair in enumerate(('de','df','ef')):
        body += text(86+90*j,21,pair,15,f'data-omitted-pair="{j}"')
    for i, letter in enumerate('abc'):
        y = 30+i*49
        body += text(18,y+27,letter,16)
        for j,pair in enumerate(('de','df','ef')):
            x = 45+j*90
            body += f'<rect x="{x}" y="{y}" width="82" height="42" rx="8" data-missing="{3*i+j}" fill="{"#bfe1d3" if j != 2 else "#ebeff2"}"/>'
            body += text(x+41,y+27,letter+pair,18,f'data-triple="{3*i+j}"')
    return ('<div class="vchoose" role="group" aria-label="Pattern">'
            +button('triple-rule','Triangle',True)+button('triple-rule','Star',False)+'</div>'
            +svg('Nine omissions. Each row chooses a point and each column a pair. Green triples contain the selected letter.',body,178)
            +'<div class="vchoose" role="group" aria-label="Point to highlight" style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px">'
            +''.join(button('letter',s,s=='d') for s in 'abcdefu')+'</div>'
            +'<output>6 of the 9 missing triples contain d.</output>')


def parking_chart(key):
    def label(x,y,text,attr='',size=15):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {attr}>{e(str(text))}</text>'

    def slider(attr,title,low,high,value):
        return (f'<label>{title} <span data-parking-value="{attr}">{value}</span>'
                f'<input type="range" data-parking="{attr}" min="{low}" max="{high}" value="{value}"></label>')

    if key in ('363','364'):
        rare = key == '363'
        cars = [11,10,9,8,13,12,7,6,5,15,14,2,16,4,3,1] if rare else [1,2,3]+list(range(12,3,-1))
        bars = ''
        for i,num in enumerate(cars):
            x = (i+0.5)*320/len(cars)
            y = 166-(9 if rare else 10)*num
            shade = '#ffdbbb' if not rare and i >= 3 else '#bfe1d3'
            bars += (f'<rect x="{x-9:.2f}" y="{y}" width="18" height="{166-y}" rx="3" '
                     f'fill="{shade}" data-park-bar="{i}"/>'+label(f'{x:.2f}',y-5,num,f'data-park-label="{i}"',14))
        chart = svg('Car labels in order of final parking spot. A higher bar is a later arrival.',bars)
        if rare:
            return (chart+slider('rare','Cars',1,16,16)
                    +'<output>73,305 lists · one minimizing order</output>')
        return (chart+slider('run','Initial length k =',0,12,3)
                +'<output>55,862 preference lists</output>')

    if key == '365':
        bars = ''
        for i,(caption,color,count) in enumerate([('M · newcomer moves','#bfe1d3',264),
                                                  ('B · occupant moves','#ffdbbb',240)]):
            y = 22+i*74
            bars += label(160,y,caption)
            bars += f'<rect x="10" y="{y+8}" width="300" height="36" rx="6" fill="#e3e9eb"/>'
            bars += (f'<rect x="10" y="{y+8}" width="{300*count/264:.3f}" height="36" rx="6" '
                     f'fill="{color}" data-compare-rule="{i}"/>'+label(160,y+32,count,f'data-park-count="{i}"',17))
        return (svg('Number of preference lists under each collision rule.',bars,150)
                +slider('cars','Cars',2,12,6)+slider('first','First distance',1,5,5)
                +slider('second','Second distance',1,5,4)
                +'<output>M leads by 24 lists.</output>')

    assert key in ('366','367')
    agree = key == '366'
    prefs = (1,1,2,4) if agree else (1,1,4)
    spots = 4 if agree else 5
    controls = ''.join(f'<button type="button" data-request="{i}">Car {i+1}<br><strong>{v}</strong></button>'
                       for i,v in enumerate(prefs))
    rows = [(1,2,3,4),(2,3,1,4)] if agree else [(1,2,0,3,0),(2,1,0,3,0)]
    cells = ''
    for i,row in enumerate(rows):
        y = 24+i*56
        cells += label(15,y+28,'MB'[i],size=18)
        for j,num in enumerate(row):
            x = 31+(j+0.5)*285/spots
            if i == 0:
                cells += label(x,16,f'Spot {j+1}',size=13)
            shade = '#e3e9eb' if not num else '#bfe1d3' if prefs[num-1]==j+1 else '#ffdbbb'
            cells += (f'<rect x="{x-26}" y="{y}" width="52" height="44" rx="7" fill="{shade}" '
                      f'data-park-slot="{i}-{j}"/>'+label(x,y+29,num or '–',f'data-park-car="{i}-{j}"',18))
    out = ('Distances differ. M gives 1, 1 and B gives 2. Spot 2 was full before car 3 made its first request there.'
           if agree else 'First gap at spot 3. The bottom row comes from 2 lists under M and 4 under B.')
    return (f'<div class="vchoose" role="group" aria-label="Preferred spots" data-street="{spots}" '
            f'style="display:grid;grid-template-columns:repeat({len(prefs)},1fr);margin-bottom:20px">{controls}</div>'
            +svg('Final car labels. M redirects the newcomer. B redirects the previous occupant.',cells,132)
            +f'<output>{out}</output>')


def hamming_chart(key):
    def label(x,y,text,attr='',size=15):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {attr}>{e(str(text))}</text>'

    def slider(name,title,lo,hi,v,step=1):
        return (f'<label>{title} <span data-ham-value="{name}">{v}</span>'
                f'<input type="range" data-ham="{name}" min="{lo}" max="{hi}" step="{step}" value="{v}"></label>')

    if key=='368':
        bars = ''
        for i,n in enumerate((1,6,12,8)):
            x = 40+80*i
            y = 116-8*n
            color = '#fdc59a' if i==2 else '#bfe1d3'
            bars += (f'<rect data-layer="{i}" x="{x-25}" y="{y}" width="50" height="{116-y}" rx="4" '
                     f'fill="{color}"/>'+label(x,y-5,n)+label(x,136,str(i)+' move'+('' if i==1 else 's')))
        buttons = ''.join(f'<button type="button" data-ham-digit="{i}" aria-label="Digit {i+1} is {v}">{v}</button>'
                          for i,v in enumerate((1,0,2)))
        return (svg('Word counts by number of moves. The highlighted bar includes the target word.',bars,147)
                +'<div class="vchoose" role="group" aria-label="Target word">'+buttons+'</div>'
                +'<output>000 → 100 → 102 · 2 moves</output>')

    if key=='369':
        bars = ''
        for i,(text,num,color) in enumerate([('Theorem 1.3',180,'#bfe1d3'),('Line construction',40,'#fdc59a')]):
            y = 18+i*73
            bars += (label(160,y,text)+f'<rect x="10" y="{y+9}" width="300" height="34" rx="6" fill="#dfe8eb"/>'
                     +f'<rect x="10" y="{y+9}" width="{300*num/180:.3f}" height="34" rx="6" '
                     f'fill="{color}" data-ham-bar="{i}"/>'+label(160,y+32,num,f'data-ham-num="{i}"',17))
        return (svg('Upper bounds for the first length admitting a graph that fails distance regularity.',bars,145)
                +slider('bound','Alphabet size q =',6,100,20,2)
                +'<output>140 fewer positions · 2 × 20 = 40</output>')

    if key=='370':
        board = ''
        for d in range(1,48):
            x,y = 4+52*(d%6),4+36*(d//6)
            color = '#b4dfc9' if d==1 or (d>=12 and d%6<=1) else '#ffd4b0' if d in (6,7) else '#dfe6e9'
            display = ' style="display:none"' if d>=24 else ''
            board += (f'<g data-dimension="{d}" transform="translate({x},{y})"{display}>'
                      f'<rect x="2" y="2" width="48" height="32" rx="5" stroke-width="2" '
                      f'stroke="{"#12364f" if d==19 else "none"}" fill="{color}"/>'+label(26,23,d,size=14)+'</g>')
        return (svg('Lengths by residue. The status and the bound for the selected tile appear below.',board,152)
                +slider('alphabet','Alphabet size q =',6,12,6,2)+slider('length','Word length d =',1,23,19)
                +'<output>d = 19 · Bound 31 · Attained by construction.</output>')

    assert key=='371'
    squares = ''
    for i in range(25):
        r,c = divmod(i,5)
        d = (r!=2)+(c!=2)
        style = ' style="background:#bfe1d3"' if d==1 else ''
        squares += (f'<button type="button" data-rook="{i}" aria-pressed="{str(not d).lower()}"{style} '
                    f'aria-label="Row {r+1}, column {c+1}, distance {d}">{d}</button>')
    return ('<div class="vboard" style="--cols:5" role="group" aria-label="Rook distances">'+squares+'</div>'
            +'<output>Row 3, column 3 · Distance sum 8 × 1 + 16 × 2 = 40</output>')


def deck_chart(key):
    from math import sqrt

    def source(slug):
        base = HERE.parent
        if (base/'problems').exists():
            base /= 'problems'
        return runpy.run_path(str(base/slug/'verify.py'))

    def text(x,y,s,size=15,extra=''):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {extra}>{e(str(s))}</text>'

    def drawing(pts,edges,marks):
        lines = ''.join(f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}" '
                        'stroke="#547574" stroke-width="2.5"/>' for i,j in edges)
        for i,(x,y) in enumerate(pts):
            color = '#fdc59a' if i<2 and key=='372' else '#b5ddcb'
            lines += (f'<circle cx="{x}" cy="{y}" r="13" fill="{color}" stroke="#345b5a"/>'
                      +text(x,y+5,marks[i],14))
        return lines

    def panels(items,chosen=0):
        buttons = ''.join(f'<button type="button" data-panel="{i}" aria-pressed="{str(i==chosen).lower()}">{title}</button>'
                          for i,(title,_,_) in enumerate(items))
        views = ''.join(f'<div class="vpanel"{"" if i==chosen else " hidden"}>{chart}<output>{e(note)}</output></div>'
                        for i,(_,chart,note) in enumerate(items))
        return f'<div class="vchoose">{buttons}</div><div aria-live="polite">{views}</div>'

    items = []
    if key=='372':
        for r in range(2,7):
            pts = [(30,95),(290,95)]+[(160,95+(2*j-r+1)*15) for j in range(r)]
            edges = [(i,j) for i in range(2) for j in range(2,2+r)]
            chart = svg(f'Two endpoints with {r} shared neighbors.',
                        drawing(pts,edges,'ABCDEFGH'),190)
            note = (f'{r+2} vertices · {2*r} edges · {r-1} independent '+('cycle' if r==2 else 'cycles')+
                    f'. Eigenvalues −2 and {r} ± √{r*r-2*r+4}.')
            items.append((str(r),chart,note))
        return panels(items,2)

    if key=='373':
        code = source('average-roots')
        def coeff(m):
            f = code['average'](4,[(0,1),(1,2),(2,3),(3,0)],m)
            return code['coefficients'](f,4)[1:]
        def roots(y,a,b,label,color):
            disc = sqrt(a*a-4*b)
            positions = [sign*sqrt((float(a)+side*disc)/2) for sign in (-1,1) for side in (1,-1)]
            chart = (text(160,y-26,label)+f'<line x1="16" y1="{y}" x2="304" y2="{y}" stroke="#789"/>')
            for x in range(-2,3):
                u = 160+68*x
                chart += (f'<path d="M{u} {y-4}v8" stroke="#789"/>'+text(u,y+20,x,12))
            for x in positions:
                chart += f'<circle cx="{160+68*x:.4f}" cy="{y}" r="6" fill="{color}"/>'
            return chart
        exact = roots(138,*coeff(None),'Distinct labels','#19674e')
        for m in (2,3,4,5,10):
            a,b = coeff(m)
            chart = roots(49,a,b,f'{m} possible labels','#b34b22')+exact
            items.append((str(m),svg('Four real roots in each row, for the square.',chart,166),f'x⁴ − {a}x² + {b}'))
        return panels(items)

    if key=='374':
        pts=[(90,25),(230,25),(230,155),(90,155)]
        edges=[(0,1),(1,2),(2,3),(0,3)]
        chart=drawing(pts,edges,'0123')
        buttons=''
        for j,(i,k) in enumerate(edges):
            x,y=[(160,25),(266,90),(160,155),(54,90)][j]
            chart+=(f'<rect x="{x-18}" y="{y-13}" width="36" height="26" rx="5" fill="#fde2c9"/>'
                    +text(x,y+6,'+1',16,f'data-weight="{j}"'))
            buttons+=(f'<button type="button" data-sign-edge="{j}" aria-label="Edge {i}{k} is positive">'
                      f'{i}{k}<br><strong>+1</strong></button>')
        return (svg('Square with four signed edge weights.',chart,180)
                +'<div class="vchoose" style="display:grid;grid-template-columns:repeat(4,1fr)">'+buttons+'</div>'
                +'<output>(1 + 1)² = 4 · Target 4/3</output>')

    assert key=='375'
    code = source('unicyclic-deck')
    square = [(95,33),(201,33),(201,131),(95,131)]
    for title,extra,ends in [('Adjacent',[(264,33),(264,131)],[(1,4),(2,5)]),
                             ('Opposite',[(32,33),(264,131)],[(0,4),(2,5)]),
                             ('Tail',[(255,131),(255,65)],[(2,4),(4,5)]),
                             ('Hexagon',[],[])]:
        g = 4 if extra else 6
        pts = square+extra if extra else [(92,23),(228,23),(267,82),(228,141),(92,141),(53,82)]
        edges = [(i,(i+1)%g) for i in range(g)]+ends
        poly,deck = code['polynomials'](6,edges,g)
        assert poly==code['reconstruct'](deck)
        chart = drawing(pts,edges,'ABCDEF')
        small = min(v[-1] for v in deck)
        for i,card in enumerate(deck):
            x = 30+52*i
            color = '#b5ddcb' if card[-1]==small else '#fff'
            chart += (f'<rect x="{x-23}" y="171" width="46" height="52" rx="5" fill="{color}" stroke="#9ab4af"/>'
                      +text(x,191,'ABCDEF'[i],13)+text(x,213,card[-1],14,'data-card-term=""'))
        items.append((title,svg(f'Six vertices and their six card coefficients. {title}.',chart,228),
                      f'Minimum {small} · Missing coefficient {poly[-1]}'))
    return panels(items)


def granular_chart(key):
    base = HERE.parent
    if (base/'problems').exists():
        base /= 'problems'
    source = runpy.run_path(str(base/'granular-graphs'/'verify.py'))
    classify = runpy.run_path(str(base/'granular-graphs'/'classify.py'))['criterion']

    def text(x, y, label, size=15, extra=''):
        return f'<text x="{x}" y="{y}" style="font-size:{size}px" {extra}>{e(str(label))}</text>'

    def line(p, q):
        return f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#436962" stroke-width="2.6"/>'

    def dot(point, label, color, r=13, attr=''):
        x, y = point
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#345b5a" {attr}/>'
                + text(x, y+5, label, 15))

    def controls(tag, letters):
        return ('<div class="vchoose">'+''.join(
                f'<button type="button" data-{tag}="{j}" aria-pressed="false" style="min-width:38px">{s}</button>'
                for j, s in enumerate(letters))+'</div>')

    if key=='376':
        buttons = ''
        views = ''
        for d in range(1, 7):
            pts = [(66+round(i*188/d), 80) for i in range(d+1)]+[(22,23),(22,137),(298,23),(298,137)]
            n = d+5
            edges = source['path'](d)+[(0,n-4),(0,n-3),(d,n-2),(d,n-1)]
            weights = [1]*n
            if d!=2:
                for i in range((1-d)%3):
                    weights[1+i] = 2
            [(mu, dims)] = source['fibers'](n,edges,target=weights)
            assert classify(n,edges)==(d==2)==(len(dims)<=1)
            art = ''.join(line(pts[i],pts[j]) for i,j in edges)
            for i,pt in enumerate(pts):
                art += dot(pt,mu[i],'#fcb78d' if mu[i]==2 else ('#addac1' if i in (0,d) else '#fff'))
            title = f'Distance {d} between the two green branch vertices. Scores '+', '.join(map(str,mu))
            out = ('Passes for every score vector.' if d==2 else
                   'Fails at these scores. The surviving edge counts are '+' and '.join(map(str,sorted(dims)))+'.')
            buttons += f'<button type="button" data-panel="{d-1}" aria-pressed="{str(d==2).lower()}">{d}</button>'
            views += f'<div class="vpanel"{"" if d==2 else " hidden"}>{svg(title,art,160)}<output>{out}</output></div>'
        return f'<div class="vchoose">{buttons}</div><div aria-live="polite">{views}</div>'

    if key=='377':
        pts = [(160,38),(222,74),(222,146),(160,182),(98,146),(98,74)]
        labels = [(160,14),(260,72),(260,154),(160,214),(60,154),(60,72)]
        art = ''.join(line(pts[i],pts[(i+1)%6]) for i in range(6))
        for i,pt in enumerate(pts):
            x,y = pt
            art += (f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="#345b5a" data-cycle-dot="{i}"/>'
                    + text(x,y+5,1,16,f'data-cycle-score="{i}"') + text(*labels[i],'ABCDEF'[i],13))
        art += (text(160,101,'Score sum',14)+text(160,133,6,25,'data-cycle-total=""'))
        return (svg('Six scores of one around a cycle.',art,222)
                +controls('cycle-vertex','ABCDEF')
                +'<output aria-live="polite">2 classes · 2 marked edges · chain degree 4</output>')

    assert key=='378'
    names = 'abcuv'
    pts = [(88,92),(232,92),(160,55),(98,161),(222,161)]
    ends = [(28,92),(292,92),(160,14),(46,201),(274,201)]
    n, edges = source['core']('T3')
    art = ''.join(line(pts[i],pts[j]) for i,j in edges)
    for i,pt in enumerate(pts):
        art += (f'<g data-attached="{i}" style="display:none">'+line(pt,ends[i])
                +dot(ends[i],'+','#ffc89f',11)+'</g>')
    for i,pt in enumerate(pts):
        art += dot(pt,names[i],'#b6dfcc',15)
    return (svg('Paths ab, acb and auvb, without leaves.',art,220)+controls('attach',names)
            +'<output aria-live="polite">Passes · no leaves attached</output>')


def monotone_chart(key):
    from itertools import combinations
    base = HERE.parent
    if (base/'problems').exists():
        base /= 'problems'
    k = int(key)-374
    slug = {5:'monotone-five', 6:'monotone-six', 7:'monotone-seven'}[k]
    code = runpy.run_path(str(base/slug/'verify.py'))
    if k == 5:
        n, edges = code['blocks']()['R']
        order = [0, 2, 3, 1, 5, 4]
        inner = []
    elif k == 6:
        n, edges = code['build'](9)
        order = [0, 1, 7, 8, 3, 2, 6, 5]
        inner = [(4, (160, 111))]
    else:
        n, edges = code['block']()
        order = list(range(20))
        inner = [(20, (226, 115)), (21, (108, 134)), (22, (122, 214))]
    label = [str(i) for i in range(n)]
    if k == 7:
        label[20:] = 'ABC'
    height = 320 if k == 7 else 222
    pos = dict(inner)
    for i, v in enumerate(order):
        theta = 2*pi*i/len(order)
        pos[v] = (round(160+136*sin(theta)), round(height/2-(140 if k==7 else 91)*cos(theta)))
    old = {tuple(sorted(edge)) for edge in edges}
    missing = [z for z in combinations(range(n),2) if z not in old]

    def find(added, length):
        g = [set() for _ in range(n)]
        for a, b in old | added:
            g[a].add(b)
            g[b].add(a)

        def extend(seq):
            if len(seq)==length:
                return seq
            i = seq[-1]
            for j in sorted(g[i]):
                if len(g[j])>=len(g[i]) and j not in seq:
                    result = extend(seq+[j])
                    if result:
                        return result
        for i in range(n):
            result = extend([i])
            if result:
                return result

    assert not find(set(), k)
    before = find(set(), k-1)
    paths = [find({z}, k) for z in missing]
    assert before and all(paths)
    degrees = [sum(i in z for z in old) for i in range(n)]
    def pack(seq):
        return ','.join(map(str, seq))

    # Curve the extra edge around vertex labels when a straight chord
    # would cross them. This has no effect on the path calculation.
    def chord(a, b):
        x, y = pos[a]
        u, v = pos[b]
        dist = ((x-u)**2+(y-v)**2)**.5
        best = -1
        for bend in (0, 32, -32, 58, -58, 92, -92, 130, -130):
            cx = round((x+u)/2+bend*(v-y)/dist)
            cy = round((y+v)/2+bend*(x-u)/dist)
            def point(t):
                return ((1-t)**2*x+2*t*(1-t)*cx+t*t*u,(1-t)**2*y+2*t*(1-t)*cy+t*t*v)
            pts = [point(i/32) for i in range(1,32)]
            if any(not (4<s<316 and 4<t<height-4) for s,t in pts):
                continue
            clear = min((s-X)**2+(t-Y)**2 for s,t in pts for i,(X,Y) in pos.items() if i not in (a,b))
            if clear > best:
                best, arc = clear, f'M{x} {y}Q{cx} {cy} {u} {v}'
            if best>20**2:
                break
        return arc

    arcs = [chord(*z) for z in missing]
    # Pick a witness that goes through the inserted edge to start with.
    def on_path(pair, seq):
        return any(tuple(sorted(p))==pair for p in zip(seq,seq[1:]))
    first = next(i for i,z in enumerate(missing) if on_path(z,paths[i]))
    chosen = missing[first]
    seq = paths[first]
    ds = [d+(i in chosen) for i,d in enumerate(degrees)]
    options = ''
    for i, (a,b) in enumerate(missing):
        options += (f'<option value="{i}" data-arc="{arcs[i]}" data-added="{a},{b}" data-route="{pack(paths[i])}"'
                    +(' selected' if i==first else '')+f'>{label[a]} – {label[b]}</option>')
    controls = (f'<div class="vchoose" style="align-items:center;margin-bottom:10px">'
                '<button type="button" data-dm-step="-1" aria-label="Previous missing edge">←</button>'
                f'<select aria-label="Choose one of {len(missing)} missing edges" data-dm-select '
                'style="font:inherit;padding:7px;color:#13243a;background:white;border-radius:6px;min-height:44px;border:1px solid #91aea5">'
                +options+'</select><button type="button" data-dm-step="1" aria-label="Next missing edge">→</button></div>'
                '<div class="vchoose" style="margin-bottom:10px"><button type="button" data-dm-change="0" aria-pressed="false">Before</button>'
                '<button type="button" data-dm-change="1" aria-pressed="true">After</button></div>')
    art = ''
    for a,b in sorted(old):
        x,y = pos[a]
        u,v = pos[b]
        active = on_path((a,b),seq)
        color,width = ('#0d6851',5) if active else ('#94aaa3',1.7)
        art += f'<line data-dm-edge="{a},{b}" x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}"/>'
    art += f'<path data-dm-chord="" d="{arcs[first]}" stroke="#b33c17" fill="none" stroke-width="5"/>'
    for i in range(n):
        x,y = pos[i]
        fill = '#ffc49f' if i in chosen else ('#9bd9bb' if i in seq else 'white')
        art += (f'<circle data-dm-node="{i}" cx="{x}" cy="{y}" r="{14 if k==7 else 16}" fill="{fill}" stroke="#285951" stroke-width="1.5"/>'
                f'<text x="{x}" y="{y+5}" style="font-size:15px;font-weight:650">{label[i]}</text>')
    route = ' → '.join(label[i] for i in seq)
    scores = ' ≤ '.join(str(ds[i]) for i in seq)
    description = f'Edge {label[chosen[0]]} to {label[chosen[1]]} added. Path {route}. Degrees {scores}.'
    info = (f'<output aria-live="polite"><strong data-dm-route="">{route}</strong><br>'
            f'<span data-dm-deg="">{scores}</span><br>'
            f'<span data-dm-note="">The path uses the new edge.</span></output>')
    return (f'<div data-dm-box="" data-degree="{pack(degrees)}" data-labels="{pack(label)}" data-before="{pack(before)}">'
            +controls+svg(description,art,height)+info+'</div>')


def doubles_chart(key):
    from itertools import combinations
    base = HERE.parent
    if (base/'problems').exists():
        base /= 'problems'
    n, slug = {'382':(13,'threshold'), '383':(16,'growth'), '384':(25,'extensions')}[key]
    code = runpy.run_path(str(base/('double-star-'+slug)/'verify.py'))
    if n == 13:
        color = code['color']
    elif n == 16:
        def color(i, j):
            return next(c for c, part in enumerate(code['CAPS']) if (i ^ j) in part)
    else:
        paint = code['coloring'](3, 5, 25)
        def color(i, j):
            return paint[i][j]
    names = ['red','blue','gold']
    strokes = ['#a93223','#1766a5','#996100']
    def label(i):
        return str(i) if n != 25 else f'({i//5},{i%5})'
    def name(v):
        return ' and '.join(map(label, v))
    mat = ''.join(str(color(i, j)) if i != j else '-' for i in range(n) for j in range(n))
    pairs = list(combinations(range(n),2)) if n != 25 else [(0,j) for j in range(1,25)]
    selected = {13:(0,3),16:(0,7),25:(0,13)}[n]
    a, b = selected
    choices = ''.join(f'<option value="{i},{j}"'+(' selected' if (i,j)==selected else '')
                      +f'>{label(i)} – {label(j)}</option>' for i,j in pairs)
    c = next(k for k in range(3) if k != color(a,b))
    controls = ('<div class="vchoose" style="margin-bottom:10px">'
                '<button data-ds-step="-1" type="button" aria-label="Previous centers">←</button>'
                '<select data-ds-select aria-label="Candidate centers" style="font:inherit;padding:6px;color:#13243a;'
                'background:white;border-radius:6px;min-height:44px;border:1px solid #91aea5">'
                +choices+'</select><button data-ds-step="1" type="button" aria-label="Next centers">→</button></div>'
                '<div class="vchoose" role="group" aria-label="Try to omit a color" style="margin-bottom:10px">')
    for k in range(3):
        state = ' disabled style="opacity:.65;text-decoration:line-through"' if k==color(a,b) else ''
        controls += (f'<button type="button" data-ds-color="{k}" aria-pressed="{str(k==c).lower()}"{state}>'
                     f'{names[k].title()}</button>')
    controls += '</div>'
    common = [v for v in range(n) if v not in selected and color(v,a)==color(v,b)==c]
    assert common and (n==13 or len(common)==2)
    art = ''
    def coord(i):
        t = 2*pi*i/n
        return round(160+139*sin(t)),round(160-139*cos(t))
    if n != 25:
        def arc(i,j):
            x,y = coord(i)
            u,v = coord(j)
            return f'M{x} {y}Q{(x+u)*.36+44.8:.2f} {(y+v)*.36+44.8:.2f} {u} {v}'
        art += (f'<path data-ds-link="" d="{arc(a,b)}" fill="none" stroke="#5f6c77" stroke-width="2" stroke-dasharray="5 4"/>')
        for i in range(4):
            j, side = divmod(i,2)
            d = arc(selected[side], common[j]) if j<len(common) else ''
            art += f'<path data-ds-leg="" d="{d}" stroke="{strokes[c]}" stroke-width="4" fill="none"/>'
    for i in range(n):
        active = i in selected
        hit = i in common
        x,y = coord(i) if n!=25 else (36+62*(i//5), 266-59*(i%5))
        fill = '#ffd5af' if active else '#b1e8d4' if hit else '#ffffff'
        border = '#9f410f' if active else '#12634c' if hit else '#92aaa1'
        width = 2.5 if active or hit else 1
        if n==25:
            art += (f'<rect data-ds-id="{i}" x="{x-28}" y="{y-26}" width="56" height="52" rx="9" '
                    f'fill="{fill}" stroke="{border}" stroke-width="{width}"/>')
            tag = 'A' if i==a else 'B' if i==b else 'AB' if hit else 'a' if color(a,i)==c else 'b' if color(b,i)==c else ''
            art += f'<text data-ds-tag="{i}" x="{x}" y="{y+17}" style="font-weight:bold;fill:#12634c">{tag}</text>'
        else:
            art += (f'<circle data-ds-id="{i}" cx="{x}" cy="{y}" r="15" fill="{fill}" '
                    f'stroke="{border}" stroke-width="{width}"/>')
        art += f'<text x="{x}" y="{y+5 if n!=25 else y-4}" style="font-weight:650">{label(i)}</text>'
    head = f'Centers {name(selected)}. Their edge is {names[color(a,b)]}.'
    msg = f'Blocked in {names[c]} by {name(common)}.'
    slider = ''
    note = ''
    if n==16:
        slider = '<label>Copies per point<input type="range" min="1" max="8" value="2" data-ds-copies></label>'
        note = f'2 copies each, plus one at 0. At most {27-int(0 in common)} leaves. Need 28.'
    if n==25:
        note = 'Add one more copy of A. At most 22 leaves. Need 23.'
    return (f'<div data-ds-size="{n}" data-ds-matrix="{mat}">'+controls
            +svg(head+' '+msg, art, 320 if n!=25 else 300)+slider
            +f'<output aria-live="polite"><span data-ds-head>{head}</span><br><strong data-ds-result>{msg}</strong>'
            +f'<span data-ds-note style="display:block">{note}</span></output></div>')


def bohr_chart(key):
    from math import gcd, lcm
    choices, panels = [], []

    def text(x, y, value, weight=500):
        return f'<text x="{x}" y="{y}" style="font-weight:{weight}">{value}</text>'

    def add(label, description, art, height, output):
        i = len(choices)
        choices.append(f'<button data-panel="{i}" type="button" aria-pressed="{str(i==0).lower()}">{label}</button>')
        panels.append('<div class="vpanel"'+(' hidden' if i else '')+'>'+svg(description,art,height)
                      +f'<output>{output}</output></div>')

    if key=='385':
        for m in (2, 0, 1, 3, 4, 5, 6):
            targets = [m, (m+3)%7]
            desc = f'From {m} visit {m} and {targets[1]}. From zero visit 0 and 3.'
            art = text(160,18,f'Start at {m} · target {m} or {targets[1]}',650)
            art += text(160,105,'Start at 0 · target 0 or 3',650)
            for i in range(7):
                x=31+43*i
                for y, origin in ((51,m),(138,0)):
                    hit = i in (0,3)
                    fill = '#9addc1' if hit else '#ffffff'
                    art += f'<circle cx="{x}" cy="{y}" r="17" fill="{fill}" stroke="#367b62"/>'
                    art += text(x,y+5,(i+origin)%7,650)
                if i in (0,3):
                    art += f'<path d="M{x} 69V79" stroke="#226b53" stroke-width="2"/>'
                    art += text(x,175,f'+{i}',700)
            add(f'+{m}',desc,art,188,desc+' Both calendars hit at times 0 and 3 modulo 7.')
    elif key=='386':
        root = HERE.parent
        if (root/'problems').exists():
            root /= 'problems'
        source = runpy.run_path(str(root/'bohr-coding'/'verify.py'))
        for r, shift in [(3,0),(5,0),(7,0),(7,4),(7,8)]:
            ex = source['example'](r+shift)
            top = ex['right'][2*shift:]
            bottom = ex['left'][2*shift:]
            assert len(top)==len(bottom)==2*r+1
            assert [i-r for i in range(2*r+1) if top[i]!=bottom[i]]==([-shift] if shift<=r else [])
            info = (f'Windows {top} and {bottom}. '+(f'Only position {-shift} differs.' if shift<=r
                                                       else 'The differing position is outside this window.'))
            step = min(40,304/(2*r+1))
            art = text(160,18,'Approach from above',650)+text(160,122,'Approach from below',650)
            for i, (a,b) in enumerate(zip(top,bottom)):
                x = 160+(i-r)*step
                for y, value in ((48,a),(153,b)):
                    fill = '#ffc7a4' if a!=b else ('#c6eadb' if value=='1' else 'white')
                    art += (f'<rect x="{x-step/2+1:.1f}" y="{y-18}" width="{step-2:.1f}" height="36" '
                            f'rx="4" stroke="#598374" fill="{fill}"/>')
                    art += text(round(x,1),y+5,value,650)
                if i in (0,r,2*r):
                    art += text(round(x,1),88,i-r)
            note = f'Only position {-shift} differs.' if shift<=r else 'The differing bit has moved left of the window.'
            add(f'r = {r}' if not shift else f'Shift {shift}', info, art,178,
                f'<strong>{note}</strong><br>Read the orbit at times {ex["plus"]+shift} and {ex["minus"]+shift}.')
    else:
        for m in (4,6,9,12):
            rel = {(i%m,i%6) for i in range(lcm(m,6))}
            zero = [str(i) for i in range(6) if (0,i) in rel]
            assert len(zero)==6//gcd(6,m)
            desc = f'Clock length {m}. At zero the positions are '+', '.join(zero)+'.'
            art = text(173,16,'Orbit position',650)
            for j in range(6):
                art += text(64+j*45,42,j)
            for i in range(m):
                y = 64+i*23
                art += text(22,y+5,i,650)
                for j in range(6):
                    fill = '#d76b2f' if (i,j) in rel and not i else '#11694f' if (i,j) in rel else '#fff'
                    art += f'<circle cx="{64+j*45}" cy="{y}" r="8" fill="{fill}" stroke="#628478"/>'
            add(f'{m} ticks',desc,art,82+23*(m-1),
                'Positions at clock zero<br><strong>'+', '.join(zero)+'</strong> · '
                +('single position' if len(zero)==1 else 'several positions'))
    return '<div class="vchoose">'+''.join(choices)+'</div><div aria-live="polite">'+''.join(panels)+'</div>'


def matrix_chart(key):
    base = HERE.parent
    if (base/'problems').exists():
        base /= 'problems'

    def text(x, y, t, bold=False, attrs=''):
        weight = 700 if bold else 500
        return f'<text x="{x}" y="{y}" style="font-weight:{weight}" {attrs}>{t}</text>'

    def cell(x, y, value, fill='white', attrs=''):
        return (f'<rect x="{x-19}" y="{y-17}" rx="6" width="38" height="34" '
                f'fill="{fill}" stroke="#719687" {attrs}/>'+text(x,y+5,value,True))

    def button(attr, name, active):
        return f'<button type="button" aria-pressed="{str(active).lower()}" {attr}>{name}</button>'

    if key=='388':
        opts = ('123','1|23','2|13','3|12','1|2|3','12|13|23')
        controls, panels = '', ''
        for j, opt in enumerate(opts):
            groups = opt.split('|')
            single = [v for v in groups if len(v)==1]
            fail = [i for i in '123' if all(i in v for v in groups)]
            controls += button(f'data-panel="{j}"','Overlap' if j==5 else opt.replace('|',' · '),j==1)
            art = text(79,18,'Row test',True)+text(241,18,'Column test',True)
            for k, v in enumerate(groups):
                x = 79 + (k-(len(groups)-1)/2)*46
                art += cell(x,53,v,'#ffd3b3' if len(v)==1 else '#aae5d0')
            for i in range(3):
                x = 195+46*i
                art += cell(x,53,i+1,'#ffd3b3' if str(i+1) in fail else '#aae5d0')
            art += text(79,99,'Blocks')+text(241,99,'Columns')
            art += text(160,139,'The same factor twice',True)
            for i in range(3):
                for k in range(3):
                    art += cell(114+46*i,170+40*k,'½' if i!=k else 0,'#e5f6f0' if i!=k else '#ffe2ce')
            result = ('Block '+single[0]+' misses row '+single[0]+'.' if single else 'Every block meets every row.')
            result += ' '+('Column '+fail[0]+' has no whole block.' if fail else 'Every column has a witness.')
            panels += ('<div class="vpanel"'+('' if j==1 else ' hidden')+'>'+svg(result,art,276)
                       +f'<output>{result}</output></div>')
        return '<div class="vchoose">'+controls+'</div><div aria-live="polite">'+panels+'</div>'

    if key in ('389','390'):
        matrix = runpy.run_path(str(base/'submatrix-counts'/'verify.py'))['EXAMPLE']
        a = 1 if key=='389' else 2
        active = (0,2)
        buttons = ''.join(button(f'data-mx-col="{i}"',f'C{i+1}',i in active) for i in range(4))
        art = text(272,25,'Sum',True)
        for j in range(4):
            art += text(52+49*j,25,'C'+str(j+1),True)
        for i, row in enumerate(matrix):
            y=57+43*i
            art += text(12,y+5,i+1)
            for j, v in enumerate(row):
                art += cell(52+49*j,y,v,'#cde6fc' if j in active else 'white',
                            f'data-mx-column="{j}" data-mx-entry="{v}"')
            s = sum(row[j] for j in active)
            art += (f'<rect x="247" y="{y-17}" width="50" height="34" rx="8" data-mx-cell '
                    f'fill="{"#a9e4ca" if s>=a else "#ffdcc3"}" stroke="#649481"/>')
            art += text(272,y+5,s,True,'data-mx-sum=""')
        info = '3 eligible rows · 7 choices.' if a==1 else '1 eligible row · 1 choice.'
        slider = ('' if a==1 else '<label>Minimum row sum <span data-mx-cut>2</span>'
                  '<input type="range" min="1" max="4" value="2" data-mx-min></label>')
        return ('<div data-mx-box><div class="vchoose">'+buttons+'</div>'+slider
                +svg('Columns 1 and 3. Sums 3, 1, 1. '+info,art,179)
                +'<output aria-live="polite"><strong data-mx-out>'+info+'</strong><br>'
                +f'All column sets · <span data-mx-all>{79 if a==1 else 34}</span> pairs</output></div>')

    if key=='391':
        source = runpy.run_path(str(base/'positive-partitions'/'verify.py'))
        rows = list(source['partitions'](15))
        rows.sort(key=lambda parts: (parts!=(1,14),len(parts),parts))
        options = ''
        for k, blocks in enumerate(rows):
            caption = ' · '.join(''.join(str(i+1) for i in range(4) if b & (1<<i)) for b in blocks)
            options += f'<option value="{",".join(map(str,blocks))}">{caption}</option>'
        buttons = button('data-mx-mode="2"','Separate',True)+button('data-mx-mode="1"','Together',False)
        controls = ('<div class="vchoose" style="margin:10px auto"><button type="button" data-mx-next="-1" '
                    'aria-label="Previous partition">←</button><select data-mx-parts aria-label="Row partition" '
                    'style="background:white;font:inherit;color:#13243a;padding:6px;min-height:44px;'
                    'border:1px solid #91aea5;border-radius:6px">'+options+'</select>'
                    '<button type="button" data-mx-next="1" aria-label="Next partition">→</button></div>')
        art = text(43,21,'Row',True)+text(113,21,'C1',True)+text(164,21,'C2',True)+text(252,21,'Block',True)
        for i in range(4):
            y = 51+i*42
            art += text(43,y+5,i+1)
            for j,col in enumerate((3,5)):
                hit = bool(col & (1 << i))
                art += cell(113+51*j,y,int(hit),'#d9eee5' if hit else 'white')
            art += f'<circle data-mx-group cx="252" cy="{y}" r="18" fill="{"#b4e7d0" if not i else "#ffddb5"}"/>'
            art += text(252,y+5,'B' if i else 'A',True,'data-mx-letter=""')
        out = 'C1 uses A. C2 uses A.'
        status = 'Feasible · maximal · fewest blocks'
        return ('<div data-mx-part><div class="vchoose">'+buttons+'</div>'+controls
                +svg(out+' '+status,art,205)+'<output aria-live="polite"><span data-mx-witness>'+out
                +'</span><br><strong data-mx-status>'+status+'</strong><br>No greatest partition.</output></div>')

    states, _, word, trace = runpy.run_path(str(base/'markov-counter'/'verify.py'))['matrix_run']()
    masks = ','.join(str(sum(1<<i for i in row)) for row in [range(len(states))]+trace)
    art = text(80,23,'Step 100',True)+text(240,23,'Step 104',True,'data-mx-step=""')
    for side, k in enumerate((100,104)):
        for i,(group,j) in enumerate(states):
            x, y = 33+side*160+47*j, 55+45*group
            active = i in trace[k-1]
            art += (f'<circle data-mx-dot="{i}" data-mx-side="{side}" cx="{x}" cy="{y}" r="19" '
                    f'fill="{"#9be1c2" if active else "white"}" stroke="#628577"/>')
            art += text(x,y+5,format(i,'X'),True)
    art += '<path d="M160 5V259" stroke="#9ab4ab" stroke-width="1"/>'
    buttons = ''.join(f'<button data-mx-jump="{k}" type="button">{k}</button>' for k in (0,1,37,100,103,104))
    info = 'Step 104 · R · 1 occupied position.'
    return (f'<div data-mx-counter data-mx-masks="{masks}" data-mx-word="{"".join(word)}">'
            +'<div class="vchoose">'+buttons+'</div>'+svg('At 100, positions 0 and 5. '+info,art,263)
            +'<label>Step in the shortest product<input type="range" min="0" max="104" value="104" data-mx-time></label>'
            +'<output aria-live="polite"><strong data-mx-run>'+info+'</strong><br>'
            +'<span data-mx-done>Every row reaches column 0.</span></output></div>')


def hub_chart(key):
    def text(x, y, t, bold=False, attrs=''):
        weight = 700 if bold else 500
        return f'<text x="{x}" y="{y}" style="font-weight:{weight}" {attrs}>{t}</text>'

    def button(key, j, label, active=False):
        return (f'<button type="button" data-{key}="{j}" '
                f'aria-pressed="{str(active).lower()}">{label}</button>')

    def line(x, y, xx, yy, color='#486476', extra=''):
        return (f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" '
                f'stroke="{color}" stroke-width="2" {extra}/>')

    def dot(x, y, radius, color, attrs=''):
        return (f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}" '
                f'stroke="#426777" stroke-width="1.5" {attrs}/>')

    if key == '393':
        colors = ('#bce1ff', '#ffd39e', '#a1e6c0')
        moves = ('00011101', '00011121', '00001121', '00000121', '00000021',
                 '10000021', '11000021', '11100021', '11100001')
        art = ''
        for label, row, left, start in [('A', 0, 0, 0), ('B', 1, 0, 3), ('Anchors', 2, 34, 6)]:
            y = 35+65*row
            art += text(46, y+5, label, True)
            for i in range(start, start+(2 if row == 2 else 3)):
                x = 120+left+(i-start)*73
                c = moves[0][i]
                art += dot(x, y, 23, colors[int(c)], 'data-triplet-dot=""')
                art += text(x, y+5, c, True, 'data-triplet-code=""')
        controls = ''.join(button('triplet-go', i, t, i == 0)
                           for i, t in [(0, 'Start'), (1, 'Borrow'), (4, 'Halfway'), (8, 'Goal')])
        return (f'<div data-triplet="{",".join(moves)}" data-triplet-colors="{",".join(colors)}">'
                +'<div class="vchoose">'+controls+'</div>'
                +svg('Rows 000 and 111 with anchors 0 and 1.', art, 200)
                +'<label>Move number<input type="range" min="0" max="8" value="0" data-triplet-step></label>'
                +'<output aria-live="polite"><strong data-triplet-state>Start · all 18 triples legal</strong><br>'
                +'<span data-triplet-detail>A direct switch in either row would match one anchor and the other row.</span>'
                +'</output></div>')

    if key == '394':
        controls = ''.join(button('hub-try', c, c, c == 3) for c in range(1, 7))
        art = line(32, 75, 288, 75)
        for j, x in enumerate((32, 160, 288)):
            art += line(160, 188, x, 75, '#6b9085', f'data-hub-edge="{j}"')
        for i in range(5):
            x = 32+i*64
            art += text(x, 29, f'x{i+1}', True)
            art += (f'<rect x="{x-28}" y="55" width="56" height="40" rx="8" '
                    f'fill="{"#ffcf94" if i==2 else "white"}" stroke="#527d79" data-hub-box="{i}"/>')
            art += text(x, 80, f'{i+1}→{i+2}', i%2 == 0)
        art += (f'<rect x="113" y="164" width="94" height="46" fill="#dbede3" '
                'stroke="#3f695d" rx="10"/>')
        art += text(160,192,'6 → 3 → 1',True,'data-hub-code=""')+text(160,235,'Hub',True)
        return ('<div data-hub-test><p style="text-align:center">Try an intermediate color</p>'
                +'<div class="vchoose">'+controls+'</div>'+svg('The hub sees pairs 12, 34 and 56.',art,245)
                +'<output aria-live="polite"><strong data-hub-result>3 is already on x3 before it moves.</strong><br>'
                +'The path must move from right to left.</output></div>')

    import json
    base = HERE.parent
    if (base/'problems').exists():
        base /= 'problems'
    rows = json.loads((base/'zagreb-hubs'/'radii.json').read_text())
    data = ','.join(str(v) for row in rows for v in row[1:])
    controls = ''.join(button('radius-go', i, str(i), i==15) for i in (5,14,15,30))
    art = line(160, 8, 160, 193, '#b4c7c1')
    for j, name in enumerate(('Clique', 'Book')):
        x = 80+j*160
        art += text(x,19,name,True)
        top = [(x-39,65),(x+39,65)]
        bottom = [(x-33,120),(x+33,120)] if not j else [(x-48,120),(x,120),(x+48,120)]
        art += line(*top[0],*top[1])
        for start in top:
            for end in bottom:
                art += line(*start,*end)
        if not j:
            art += line(*bottom[0],*bottom[1])
        for i,(cx,cy) in enumerate(top):
            art += dot(cx,cy,10,'#a1e6c0')
            art += text(cx,44,'+6' if not j and not i else '+5',True,'data-radius-leaves=""')
        for cx,cy in bottom:
            art += dot(cx,cy,8,'white')
        art += text(x,155,('103.4637','103.6605')[j],True,'data-radius-value=""')
    art += text(160,185,'+ extra leaves at each hub')
    art += text(160,217,'Book minus clique',True)
    diffs = [b-a for n,a,b in rows]
    for j,delta in enumerate(diffs):
        x = 22+11*j
        height = max(2,round(63*abs(delta)/max(map(abs,diffs))))
        y = 289-height if delta>0 else 289
        color = '#19755c' if delta>0 else '#ad512a'
        art += f'<rect x="{x-4}" y="{y}" width="8" height="{height}" rx="1" fill="{color}"/>'
    art += line(12,289,308,289)
    art += '<rect x="125" y="221" width="14" height="122" fill="none" data-radius-mark="" stroke="#13283c" stroke-width="2" rx="4"/>'
    for n in (5,10,15,20,25,30):
        art += text(22+11*(n-5),363,n)
    return (f'<div data-radii="{data}"><div class="vchoose">'+controls+'</div>'
            +svg('The book first beats the four-clique at 15 vertices. Both have additional leaves.',art,374)
            +'<label>Number of vertices<input type="range" min="5" max="30" value="15" data-radius-size></label>'
            +'<output aria-live="polite"><strong data-radius-result>15 vertices · the book wins.</strong><br>'
            +'Both radii are rounded to four decimals.</output></div>')


def rainbow_chart(key):
    def text(x,y,label,attrs=''):
        return f'<text x="{x}" y="{y}" style="font-weight:700" {attrs}>{label}</text>'

    def controls(mode,items,active=0):
        return '<div class="vchoose">'+''.join(
            f'<button type="button" data-{mode}="{i}" aria-pressed="{str(i==active).lower()}">{t}</button>'
            for i,t in items)+'</div>'

    def node(x,y,label,bg,attrs='',r=11):
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}" stroke="#285265" '
                f'stroke-width="1.5" {attrs}/>'+text(x,y+5,label))

    def edge(a,b,attrs='',c='#587487',sw=2):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{c}" stroke-width="{sw}" {attrs}/>')

    if key == '396':
        from itertools import combinations
        from json import dumps
        points = [(44,70),(93,30),(159,15),(224,30),(269,70),(295,119),(305,169),
                  (295,218),(269,269),(224,309),(159,323),(93,309),(44,269)]
        names = ['A','1','2','3','B','5','6','7','C','9','10','11','D']
        ends = [(i,i+1) for i in range(12)]+[(0,12),(0,2),(0,3),(0,4),(4,6),(6,8),
                                             (4,8),(8,12),(9,12),(10,12)]
        labels = [4,1,5,3,4,3,4,3,4,3,2,4,3,0,2,1,2,1,0,2,0,1]
        inks = ['#14714f','#2860ac','#9c4800','#933b81','#404445','#a02b27']
        rings = []
        for a,b,c,d in combinations(range(13),4):
            ids = [(a,b),(b,c),(c,d),(a,d)]
            if all(pair in ends for pair in ids):
                order = [ends.index(pair) for pair in ids]
                rings.append([' → '.join(names[i] for i in (a,b,c,d,a)),order])
        rings.sort(key=lambda rec:rec[0]!='A → B → C → D → A')
        assert len(rings)==7 and all(len({labels[j] for j in ids})==4 for _,ids in rings)
        art = ''.join(edge(points[u],points[v],f'data-cycle-color="{c}"',inks[c],4)
                      for (u,v),c in zip(ends,labels))
        for i,(x,y) in enumerate(points):
            art += node(x,y,names[i],'#c6e9d3' if i%4==0 else 'white')
        art += text(156,146,'22 edges','data-cycle-text=""')
        art += text(156,176,'6 colors','data-cycle-text=""')
        art += text(156,206,'7 four-cycles','data-cycle-text=""')
        return (f'<div data-cycle-rings="{e(dumps(rings,ensure_ascii=False))}">'
                +controls('cycle-go',[(0,'All'),(1,'Square'),(2,'First fan'),(7,'Last fan')])
                +svg('The 13 vertices in boundary order. The central square is ABCD.',art,340)
                +'<label>Trace one four-cycle<input type="range" min="0" max="7" value="0" '
                 'aria-valuetext="All edges" data-cycle-step></label>'
                +'<output aria-live="polite"><strong>All edges · six colors</strong><br>'
                 '<span>Choose a cycle to read its colors in order.</span></output></div>')

    if key == '397':
        center = (160,150)
        corners = [(160+round(136*sin(i*2*pi/5)),150-round(131*cos(i*2*pi/5))) for i in range(5)]
        art = ''
        inside = ''
        labels = ''
        for i,p in enumerate(corners):
            q = corners[(i+1)%5]
            art += edge(p,q)+edge(p,center)
            pos = tuple(round((x+y+z)/3) for x,y,z in zip(center,p,q))
            inside += ''.join(edge(pos,a,'','#a65528',2.5) for a in (p,q,center))
            labels += node(*pos,3,'#ffe1ac',r=13)
        art += '<g data-face-spokes>'+inside+labels+'</g>'
        for p in [center]+corners:
            art += node(*p,10,'#e9ebef','data-face-node=""',17)
        return ('<div data-face-ring>'+controls('face-mode',[(0,'Original'),(9,'Cutoff 9'),(10,'Cutoff 10')],9)
                +svg('Five centers of degree three, each surrounded by three vertices of degree ten.',art,285)
                +'<output aria-live="polite"><strong>0 of 3 neighbors qualify.</strong><br>'
                 '<span>All old vertices have degree ten. There are no vertices of degree four or five.</span>'
                 '</output></div>')

    assert key=='398'
    art = ''
    for j,name in enumerate('ABCDE'):
        art += text(91+49*j,23,name)
    for i,row in enumerate(('AB','AB','AB','CD')):
        y = 55+46*i
        art += text(33,y+5,'Edge '+str(i+1))
        for j,c in enumerate('ABCDE'):
            x = 91+49*j
            chosen = c in row
            fill = '#ffedce' if chosen and i<3 else 'white' if j<4 else '#e8ebed'
            art += (f'<rect x="{x-19}" y="{y-19}" width="38" height="38" rx="5" '
                    f'fill="{fill}" stroke="#8da0a8" data-hall-square="{i}{j}"/>')
            art += text(x,y+5,'●' if chosen else '×' if j==4 else '·',f'data-hall-mark="{i}{j}"')
    return ('<div data-hall-demo>'+controls('hall-stage',[(0,'Blocked'),(1,'Allow C'),(2,'Match')])
            +svg('The first three edges can only use A and B. Edge four can use C or D. E is taken.',art,219)
            +'<output aria-live="polite"><strong>3 edges, only 2 colors</strong><br>'
             '<span>Edges 1, 2 and 3 all need A or B. At least two would have to share.</span></output></div>')


def parity_chart(key):
    def text(x,y,label):
        return f'<text x="{x}" y="{y}" style="font-weight:700">{label}</text>'

    def rect(x,y,w,h,bg='#fff'):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" '
                f'fill="{bg}" stroke="#537a7c" stroke-width="1.3"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    def characters(u,v,extra):
        art = text(72,21,'Dimension')+text(246,21,'Trace')
        for x,value in [(72,u),(246,v)]:
            art += rect(x-64,31,128,40)+text(x,56,f'{value:,}')
            art += f'<path d="M{x} 71V90L160 113" fill="none" stroke="#537a7c" stroke-width="2"/>'
        a = (u-v)//2
        assert u-v==2*a
        art += rect(65,106,190,44,'#c3edd7' if a>=0 else '#ffcfb1')
        art += text(160,133,f'Sign copies  {a:,}')
        return (svg(f'Dimension {u}, trace {v}, sign multiplicity {a}.',art,155),
                f'<strong>({u:,} − {v:,}) / 2 = {a:,}</strong><br>'+extra)

    rows = []
    if key == '399':
        from math import isqrt
        for c,count in [(1,3),(1,2),(1,4),(1,5),(2,3),(2,4)]:
            m = 4*count-5
            P,L = [0,1],[2,c]
            for _ in range(m):
                for seq in [P,L]:
                    seq.append(c*seq[-1]+seq[-2])
            def entry(i,k):
                return (k*L[i]+isqrt((k*P[i])**2*(c*c+4)))//2
            N = L[m]
            hits = []
            for i in range(1,m+1):
                lo,hi = 0,N+1
                while hi-lo>1:
                    k = (lo+hi)//2
                    if entry(i,k)<=N:
                        lo = k
                    else:
                        hi = k
                if entry(i,lo)==N:
                    hits.append((i,lo))
            assert len(hits)==count and entry(m+1,1)>N
            art = text(47,18,'Row')+text(158,18,'Multiplier')+text(269,18,'Entry')
            for j,(i,k) in enumerate(hits):
                y = 30+j*39
                art += rect(9,y,76,33,'#d4eee1')+text(47,y+22,i)
                art += rect(96,y,124,33)+text(158,y+22,f'{k:,}')
                art += rect(231,y,76,33,'#ffdfbe')+text(269,y+22,f'{N:,}')
            label = ('Gold' if c==1 else 'Silver')+' · '+str(count)
            rows.append((label,svg(f'The {count} rows containing {N}',art,31+39*count),
                         f'<strong>First hit in {count} rows · {N:,}</strong><br>Lucas index {m} for c = {c}'))
    elif key == '400':
        for j,label in enumerate(['Start','Left','Right','Both']):
            top = ([5,6] if j%2 else [6,5])+[4,3]+([1,2] if j>1 else [2,1])
            grid = [top,[4,1,5,2,3],[2,4,3,1],[1,3,2],[3,2,1]]
            art = ''
            for r,row in enumerate(grid):
                assert sorted(row)==list(range(1,len(row)+1))
                for k,a in enumerate(row):
                    assert all(grid[h][k]!=a for h in range(r))
                    x,y = 14+49*k,5+43*r
                    bg = 'white' if r else ['#bfe4cd','#bfe4cd','#e4eaf0','#e4eaf0','#ffd9ba','#ffd9ba'][k]
                    art += rect(x,y,44,38,bg)+text(x+22,y+24,a)
            art += text(235,151,'144 × 4')+text(235,191,'576 fillings')
            rows.append((label,svg('Top row '+' '.join(map(str,top)),art,224),
                         f'<strong>Extension {j+1} of 4</strong><br>The two middle entries stay fixed.'))
    elif key == '401':
        for k,(a,b,words) in enumerate([(1,1,'The constant 1 stays fixed.'),
                                        (2,0,'A changes sign and C stays fixed.'),
                                        (1,1,'The square of A stays fixed.')]):
            rows.append((f'Degree {k}',*characters(a,b,words)))
        rows = [rows[1],rows[0],rows[2]]
    elif key == '402':
        for k in [1,2,3,4]:
            scale = 42
            x0,y0 = 33,194
            x1,x2 = x0+k*scale//2,x0+3*k*scale//2
            yt = y0-scale*k
            art = f'<rect x="{x1}" y="{yt}" width="{scale*k}" height="{scale*k}" fill="#def0e4"/>'
            for y in (yt,y0):
                art += f'<path d="M{x1} {y}H{x2}" stroke="#0e6a53" stroke-width="3"/>'
            ink = '#a64318' if k%2 else '#0e6a53'
            dash = '6 4' if k%2 else 'none'
            for x in (x1,x2):
                art += (f'<path d="M{x} {yt}V{y0}" stroke="{ink}" stroke-width="3" '
                        f'stroke-dasharray="{dash}"/>')
            count = 0
            for j in range(5):
                for i in range(7):
                    x,y = x0+i*scale,y0-j*scale
                    on = (x in (x1,x2) and yt<=y<=y0) or (y in (yt,y0) and x1<=x<=x2)
                    count += int(on)
                    ink = '#123c36' if on else '#98aaa9'
                    art += f'<circle cx="{x}" cy="{y}" r="{5 if on else 2.3}" fill="{ink}"/>'
            assert count==(2 if k%2 else 4)*k
            rows.append((f'×{k}',svg(f'{count} lattice points on the boundary',art,212),
                         f'<strong>{count} boundary points · {count//k} per unit of scale</strong><br>'
                         +('Both vertical lines miss the grid.' if k%2 else 'All four sides meet the grid.')))
    elif key == '403':
        h = [1,2,6,9,7,8,6,1]
        trace = [1,0,6,-1,9,0,4,1]
        for k in [4,2,3,5,6]:
            extra = 'One negative copy rules out effectiveness.' if k==4 else 'The sign test passes at this degree.'
            rows.append((f'Degree {k}',*characters(h[k],trace[k],extra)))
    elif key == '404':
        for k in [1,3,5,7,9]:
            a,b = k*k+2*k-2,k
            rows.append((f'×{k}',*characters(a,b,f'The diagonal has {k+1} fixed lattice points.')))
    else:
        assert key=='405'
        for k,u,v in [(1,0,2),(3,728,26),(5,10725,83),(7,65759,187),(9,262830,352)]:
            extra = 'Fails in degree two.' if k==1 else 'The other six degrees also pass.'
            rows.append((f'×{k}',*characters(u,v,extra)))
    return panels(rows)


def antimagic_chart(key):
    def text(x,y,label,size=15):
        return (f'<text x="{x}" y="{y}" style="font-size:{size}px;font-weight:700">'
                f'{e(str(label))}</text>')

    def node(pt,label,bg='white',r=16):
        x,y = pt
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}" stroke="#385566" stroke-width="1.4"/>'
                +text(x,y+5,label,14))

    def line(a,b,ink='#648090',sw=2):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="{sw}"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    rows = []
    green,peach,blue,yellow = '#bfe8cd','#ffd2aa','#c8dcfc','#fce887'
    if key == '406':
        cycle = [1,4,2,3]
        groups = [(6,12),(8,9),(7,10),(5,11)]
        for i in range(4):
            left = [25-x for x in groups[i-1]]
            right = list(groups[i])
            edges = [cycle[i-1],cycle[i]]+left+right
            center = (160,108)
            tips = [(87,24),(233,24),(26,86),(46,174),(294,86),(274,174)]
            art = ''.join(line(center,x) for x in tips)
            art += text(160,29,'Cycle',14)
            art += text(160,183,'Four spokes',14)
            art += node(center,sum(edges),green if i%2==0 else peach,25)
            for j,(pt,x) in enumerate(zip(tips,edges)):
                art += node(pt,x,blue if j<2 else 'white',18)
            eq = ' + '.join(map(str,edges))+' = '+str(sum(edges))
            rows.append(('Hub '+str(i+1),svg('Incident labels at hub '+str(i+1),art,202),
                         f'<strong>{eq}</strong><br>Every connector has weight 25.'))
    elif key == '407':
        def ring(r,offset):
            return [(160+round(r*sin((i+offset)*2*pi/9)),158-round(r*cos((i+offset)*2*pi/9))) for i in range(9)]
        hubs,tips = ring(99,0),ring(139,0.5)
        for j,label in enumerate(['Reordered','Base order','Repaired']):
            seq = list(range(9)) if j else [0,3,4,5,6,1,8,7,2]
            sums = [40,65,32,65,40,65,40,65,40] if j<2 else [51,46,47,46,47,46,47,46,47]
            outer = ([32,40,40]+[32]*6) if j<2 else [37]*9
            palette = dict(zip(sorted(set(sums+outer)),(green,blue,peach,yellow)))
            art = ''
            bad = 0
            for i,v in enumerate(seq):
                u = seq[i-1]
                same = sums[u]==sums[v]
                bad += same
                art += line(hubs[u],hubs[v],'#bd2c11' if same else '#15644c',6 if same else 2.8)
                art += line(hubs[i],tips[i])+line(tips[i],hubs[(i+1)%9])
                assert outer[i] not in (sums[i],sums[(i+1)%9])
            for p,value in zip(hubs+tips,sums+outer):
                art += node(p,value,palette[value],15)
            assert bad==int(j==1)
            note = ['Three sums · no conflict','One conflict · 40 meets 40','Four sums · no conflict'][j]
            sub = ['The inner cycle closes from hub 3 to hub 1.',
                   'These three colors fail in base order.',
                   'The upper-bound construction works here.'][j]
            rows.append((label,svg(note,art,312),f'<strong>{note}</strong><br>{sub}'))
    elif key == '408':
        for i,group in enumerate([(9,6,14),(11,16,2),(7,4,18)]):
            art = text(70,19,'Chosen')+text(246,19,'Paired')
            for j,x in enumerate(group):
                y = 53+51*j
                art += line((70,y),(246,y))
                art += node((70,y),x,green,20)+node((246,y),19-x,peach,20)
                art += node((158,y),19,'white',18)
            art += text(70,203,'Sum 29')+text(246,203,'Sum 28')
            rows.append((f'Group {i+1}',svg('Edges in group '+str(i+1),art,216),
                         '<strong>Each pair adds to 19</strong><br>At a hub, 29 + 28 = 57.'))
    elif key == '409':
        for d,f,n in [(3,2,3),(2,2,3),(2,2,4)]:
            T = 2*d*f*n+1
            period = 3 if n==3 else 2
            extras = [0]*n if d!=f else [d*(1-period) if i<(n//period) else d for i in range(n)]
            left = [d*T+x for x in extras]
            right = [f*T]*n
            art = text(62,19,'A side')+text(256,19,'B side')
            for i in range(n):
                y = 54+52*i
                art += text(158,y+5,f'Layer {i}',14)
                art += node((62,y),left[i],green if extras[i]>=0 else yellow,21)
                art += node((256,y),right[i],peach,21)
            label = f'K{f},{d} × C{n}'
            note = f'{len(set(left+right))} weights · pairs sum to {T}'
            sub = 'Different degrees separate the sides.' if d!=f else 'The A side uses two different sums.'
            rows.append((label,svg(note,art,35+52*n),f'<strong>{note}</strong><br>{sub}'))
    else:
        assert key=='410'
        pts = [(160,124),(160,62),(83,172),(237,172),(160,18),(38,221),(282,221)]
        edges = [(0,1,1),(0,2,2),(0,3,3),(1,4,6),(2,5,7),(3,6,8),(1,2,4),(1,3,5),(2,3,9)]
        sums = [sum(w for x,y,w in edges if i in (x,y)) for i in range(7)]
        for k,caption in enumerate(['Edge labels','Vertex sums']):
            art = ''.join(line(pts[u],pts[v]) for u,v,w in edges)
            if not k:
                for u,v,w in edges:
                    mid = tuple((x+y)//2 for x,y in zip(pts[u],pts[v]))
                    art += node(mid,w,blue,12)
            for i,pt in enumerate(pts):
                art += node(pt,sums[i] if k else '',green if i in (0,4) else 'white',16 if k else 7)
            rows.append((caption,svg('Middle graph of the three-leaf star. '+caption,art,243),
                         '<strong>Six weights on seven vertices</strong><br>The center and top leaf can share 6.'))
    return panels(rows)


def star_spectrum_chart(key):
    def text(x,y,label,size=15):
        return (f'<text x="{x}" y="{y}" style="font-size:{size}px;font-weight:700">'
                f'{e(str(label))}</text>')

    def node(pt,label,bg='white',r=16):
        x,y = pt
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}" stroke="#385566" stroke-width="1.4"/>'
                +text(x,y+5,label,14))

    def line(a,b,ink='#648090',sw=2):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="{sw}"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    rows = []
    green,peach,blue,yellow = '#bfe8cd','#ffd2aa','#c8dcfc','#fce887'
    if key == '411':
        from math import comb
        def count(n,m):
            a,h = divmod(n,m)
            x,y = comb(a-1,3),comb(a,3)
            return sum(comb(h,j)*comb(m-h,18-j)*x**(18-j)*y**j for j in range(19))
        deltas = []
        for n in range(4385,4401):
            a,b = count(n,18),count(n,19)
            deltas.append((b-a)*1000000/a)
        for n in (4387,4388,4390,4398):
            art = text(160,17,'Extra copies per million with 19',14)
            art += line((14,79),(306,79),'#768d95',1)
            for i,delta in enumerate(deltas):
                x = 25+18*i
                y = round(79-1.4*delta,1)
                color = '#19765c' if delta>0 else '#c86423'
                art += line((x,79),(x,y),color,11)
                if n==4385+i:
                    art += f'<circle cx="{x}" cy="{y}" r="5.2" fill="white" stroke="#182f47" stroke-width="3"/>'
                if i%5==0:
                    art += text(x,217,format(4385+i,','),12)
            delta = deltas[n-4385]
            win = 19 if delta>0 else 18
            rows.append((format(n,','),svg('Advantage of 19 components at '+str(n)+' vertices',art,230),
                         f'<strong>{win} components win</strong><br>Change from 18 to 19 at {n:,} vertices<br>{delta:+.2f} copies per million.'))
    elif key == '412':
        for k in (7,8,10):
            t = (k-2)//2
            heights = {2:[40,40],3:[68,24,68],4:[69,24,24,69]}[t]
            pts = [(20+round(140*i/t),heights[i//2] if i%2 else 150) for i in range(2*t+1)]
            art = ''
            for i,x in enumerate(pts):
                for j,y in enumerate(pts[:i]):
                    if i%2 or j%2:
                        art += line(x,y,'#bdcacf',1.4)
            for x,y in zip(pts,pts[1:]):
                art += line(x,y,'#186953',3.5)
            for i,x in enumerate(pts):
                art += node(x,i+1,blue if i%2 else peach,16)
            art += text(160,195,f'{t} hubs and {t+1} outside vertices',15)
            rows.append(('k = '+str(k),svg('A longest alternating path',art,210),
                         f'<strong>{2*t+1} vertices on the path</strong><br>Possible center pairs = {t*(t-1)//2}.'))
    elif key == '413':
        pts = [(160+round(105*sin(2*pi*i/5)),130-round(105*cos(2*pi*i/5))) for i in range(5)]
        edges = {(j,i) for i in range(5) for j in range(i) if i+j>=4}
        for step,label in enumerate(('Start','Step 1','Step 2')):
            deg = [sum(i in edge for edge in edges) for i in range(5)]
            marked = [deg.count(d)>1 for d in deg]
            art = ''.join(line(pts[i],pts[j],'#456478',2.5) for i,j in sorted(edges))
            for i,x in enumerate(pts):
                art += node(x,i+1,green if marked[i] else 'white',19)
            note = 'Next comes step 1 again.' if step==2 else 'Flip each green–white pair.'
            rows.append((label,svg('Switching five vertices at step '+str(step),art,245),
                         '<strong>Degrees '+', '.join(map(str,deg))+'</strong><br>'+note))
            edges ^= {(j,i) for i in range(5) for j in range(i) if marked[i]!=marked[j]}
    elif key == '414':
        for profile in ((2,2,3,5),(2,3,4,4),(4,4,4,4),(3,5,5,5)):
            code = sum(profile.count(j)*5**i for i,j in enumerate((2,3,5)))
            center = (160,44)
            tips = [(40+80*i,144) for i in range(4)]
            art = ''.join(line(center,pt) for pt in tips)+node(center,4,green,21)
            for pt,j in zip(tips,profile):
                art += node(pt,j,blue if j!=4 else 'white',18)
                art += text(pt[0],194,'+ '+str({2:1,3:5,4:0,5:25}[j]),14)
            note = 'Neighbors of degree four fill the unused places.'
            rows.append(('Code '+str(code),svg('Star with profile code '+str(code),art,210),
                         f'<strong>Sum of contributions = {code}</strong><br>{note}'))
    else:
        assert key == '415'
        hubs = [(160,35),(283,249),(37,249)]
        for back in (False,True):
            paths = []
            for i,(x,y) in enumerate(hubs):
                j = (i+1)%3
                u,v = hubs[j]
                for inner in (True,False):
                    z = 0.065 if inner else -0.11
                    dx,dy = (y-v)*z,(u-x)*z
                    a,b = (round((2*x+u)/3+dx),round((2*y+v)/3+dy)),(round((x+2*u)/3+dx),round((y+2*v)/3+dy))
                    if not inner and back:
                        paths.append((j,i,b,a,5,6))
                    else:
                        paths.append((i,j,a,b,2 if inner else 5,3 if inner else 6))
            art = ''
            for i,j,a,b,c,d in paths:
                on = (i,c) in ((0,2),(1,5))
                ink,sw = ('#1a7556',4.5) if on else ('#94a4af',1.8)
                art += line(hubs[i],a,ink,sw)+line(a,b,ink,sw)+line(b,hubs[j],ink,sw)
                art += node(a,c,green if on else 'white',13)+node(b,d,green if on else 'white',13)
            for x in hubs:
                art += node(x,4,blue,18)
            count = 'Three matching cycles' if back else 'No matching cycle'
            note = 'Back at the top hub.' if back else 'The walk ends at the left hub.'
            rows.append(('Return' if back else 'Continue',svg('Two paths with opposite or equal orientations',art,298),
                         f'<strong>{count}</strong><br>{note}'))
    return panels(rows)


def snake_grid_chart(key):
    teal,navy,orange = '#12624e','#2b5896','#bb471a'

    def text(x,y,label,size=15):
        return (f'<text x="{x}" y="{y}" style="font-size:{size}px;font-weight:700">'
                f'{e(str(label))}</text>')

    def line(a,b,ink,sw):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')

    def dot(pt,bg,r):
        return (f'<circle cx="{pt[0]}" cy="{pt[1]}" r="{r}" fill="{bg}" '
                'stroke="#19304a" stroke-width="1"/>')

    def rect(x,y,w,h,fill,stroke='#9fbdba',sw=1):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="{sw}"/>')

    def curve(pts,ink,sw):
        coords=' '.join(f'{round(x,2)},{round(y,2)}' for x,y in pts)
        return (f'<polyline points="{coords}" stroke="{ink}" stroke-width="{sw}" '
                'stroke-linejoin="round" fill="none" stroke-linecap="round"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    def positions(word):
        pts=[(0,0)]
        for c in word:
            x,y=pts[-1]
            dx,dy={'E':(1,0),'N':(0,1),'W':(-1,0),'S':(0,-1)}[c]
            pts.append((x+dx,y+dy))
        return pts

    rows=[]
    if key=='416':
        for word,steps,title,note in [
            ('EENNE',10,'Safe forever','After two copies no new test is needed.'),
            ('ENNW',5,'Repeated cell','Step 5 returns to the cell at step 3.'),
            ('ENEES',7,'Unwanted contact','Steps 4 and 7 land on neighboring cells.')]:
            pts=positions((word*2)[:steps])
            h,w=max(y for x,y in pts),max(x for x,y in pts)
            scale=min(54,264//w,152//h)
            def point(x,y):
                return 160+round((x-w/2)*scale),122-round((y-h/2)*scale)
            art=text(160,18,'First copy  ·  '+' '.join(word))
            for x in range(w+1):
                art+=line(point(x,0),point(x,h),'#c9d9d9',1)
            for y in range(h+1):
                art+=line(point(0,y),point(w,y),'#c9d9d9',1)
            p=[point(x,y) for x,y in pts]
            j=len(word)
            art+=curve(p[:j+1],navy,6)+curve(p[j:],teal,5)
            if steps==7:
                art+=line(p[4],p[7],orange,4)
            for i,pt in enumerate(p):
                mark=steps!=10 and (pt==p[-1] or (steps==7 and i==4))
                art+=dot(pt,'#ffca93' if mark else '#fff',12)
                art+=text(pt[0],pt[1]+5,i,14)
            rows.append((word,svg(title,art,228),f'<strong>{title}</strong><br>{note}'))
    elif key=='417':
        for k in (2,3,5,8):
            word=''.join(('E' if i%2 else 'W')*(2*i)+('N' if i%2 else 'S')*(2*i)
                         for i in range(1,k+1))
            pts=positions(word)
            lx,ly=min(x for x,y in pts),min(y for x,y in pts)
            step=104/k
            pts=[(round(56+(x-lx)*step,1),round(224-(y-ly)*step,1)) for x,y in pts]
            art=curve(pts,teal,4)+dot(pts[0],'#8ab6fc',8)+dot(pts[-1],'#ffcb91',8)
            for i in range(1,len(word)):
                if word[i-1]!=word[i]:
                    art+=dot(pts[i],'white',4)
            rows.append((f'{k} pairs',svg('Square spiral with '+str(k)+' pairs of runs',art,244),
                         f'<strong>{len(word)} steps · {2*k-1} left turns</strong><br>Last run length {2*k}.'))
    elif key=='418':
        directions='ENWS'
        word='EEESWWWSEEEENNNNWSWWWNEE'
        def route(entry,exit_):
            r=(directions.index(entry)-2)%4
            d=(directions.index(exit_)-r)%4
            raw=word if d else 'EENWWNEEEESWSSWWWSEEEENN'
            return ''.join(directions[((-1 if d==3 else 1)*directions.index(c)+r)%4] for c in raw)
        full=''
        for i in range(25):
            if i:
                full+=word[i-1]
            a=directions[(directions.index(('E'+word)[i])+2)%4]
            full+=route(a,(word+'N')[i])
        for w,n,title in ((word,5,'One square'),(full,25,'Expand all 25')):
            step=250//n
            pts=[(35+(x+0.5)*step,135-y*step) for x,y in positions(w)]
            assert len(set(pts))==n*n and all(35<x<285 and 10<y<260 for x,y in pts)
            art=''.join(rect(35+50*i,10+50*j,50,50,'#d8e8f7' if (i+j)%2 else '#ffffff')
                        for i in range(5) for j in range(5))
            art+=curve(pts,teal,5 if n==5 else 2.8)
            if n==5:
                art+=''.join(dot(pt,'white',5) for pt in pts)
            art+=dot(pts[0],'#87aff4',7)+dot(pts[-1],'#ffcd8a',7)
            rows.append((title,svg(f'A path visiting {n*n} cells',art,273),
                        f'<strong>{n} × {n} cells · {n*n-1} steps</strong><br>One visit per cell.'))
    elif key=='419':
        for height in (1,2,3,5):
            art=''
            for j in range(5):
                for i in range(5):
                    active=j<height and i==min(j,2)
                    fill=('#ffe09e' if j<2 else '#9adcae') if active else ('white' if j<height else '#e1eae7')
                    x,y=60+40*i,172-40*j
                    art+=rect(x,y,40,40,fill)
                    if active:
                        art+=text(x+20,y+26,'H' if j>=2 else '→',20)
                art+=text(33,198-40*j,'t'+str(j),13)
            art+=rect(60,212-height*40,200,height*40,'none',teal if height>=3 else orange,3)
            msg='Head halted' if height>=3 else 'Still moving'
            desc='A successful table.' if height>=3 else 'The top test fails.'
            rows.append((f't{height-1}',svg(msg+' after '+str(height-1)+' steps',art,226),
                         f'<strong>{msg}</strong><br>{desc}'))
    elif key=='420':
        for n in range(1,5):
            low=2**n
            art=text(160,19,'Possible print columns',15)
            for i in range(32):
                x,y=7+38*(i%8),37+38*(i//8)
                live=i>=2 and i&(i-1)==0
                chosen=low<=i<2*low
                color='#ace2bf' if i==low else '#fbe4bc' if live else '#fff'
                art+=rect(x,y,34,34,color,teal if chosen else '#b0c1c7',3 if chosen else 1)
                art+=text(x+17,y+22,i,14)
            rows.append((f'n = {n}',svg('Position '+str(low)+' isolated',art,196),
                         f'<strong>Columns {low} through {2*low-1}</strong><br>Only column {low} can carry a one.'))
    return panels(rows)


def yearend_chart(key):
    teal,navy,orange = '#12624e','#2b5896','#bb471a'

    def text(x,y,label,size=15):
        return (f'<text x="{x}" y="{y}" style="font-size:{size}px;font-weight:700">'
                f'{e(str(label))}</text>')

    def line(a,b,ink,sw):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')

    def dot(pt,bg,r):
        return (f'<circle cx="{pt[0]}" cy="{pt[1]}" r="{r}" fill="{bg}" '
                'stroke="#19304a" stroke-width="1"/>')

    def rect(x,y,w,h,fill,stroke='#9fbdba',sw=1):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="{sw}"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    from math import comb, exp, sqrt

    rows=[]
    def add(button,title,art,note):
        rows.append((button,svg(title,art),note))

    pale,sky,sand = '#b7ebd8','#dbeafa','#ffdfbb'
    if key=='421':
        for word in ('11011','10101','11111'):
            coins=(1,2,3,5,8)
            n=sum(v for bit,v in zip(word,coins) if bit=='1')
            blocks=[part+'0' for part in word.split('0')]
            earnings=[]
            started=False
            for block in blocks:
                k=len(block)
                earnings.append(k*k//4 if started else (k-1)**2//4)
                started |= k>2
            art=text(160,23,f'Starting value {n}')
            for j,(v,bit) in enumerate(zip(coins,word)):
                x=50+55*j
                art+=dot((x,59),pale if bit=='1' else '#f5f5f5',19)+text(x,65,v)
                if bit=='0':
                    art+=line((x-14,74),(x+14,44),orange,3)
            art+=text(160,106,'  |  '.join(blocks),18)+text(160,146,' + '.join(map(str,earnings))+' extra moves')
            add(f'n = {n}',f'Lazy word {word} with a final zero appended',art,
                f'<strong>{sum(earnings)} extra moves.</strong> Block sizes · '+', '.join(str(len(b)) for b in blocks)+'.')
    elif key=='422':
        for t,lo,hi in [(5,(13,20),(19,31)),(8,(55,117),(85,184)),(12,(377,936),(595,1482))]:
            art=text(160,20,f'Word length {t}')
            for j,(n,length) in enumerate((lo,hi)):
                gap=n*(3+sqrt(5))/2-length
                y=53+j*66
                art+=text(160,y,f'n = {n}      gap ≈ {gap:.2f}')
                art+=rect(18,y+10,284,20,'#f2f5f6')+rect(18,y+10,284*gap/76,20,[pale,sky][j],[teal,navy][j],2)
            add(f'{t} digits',f'Smallest and largest gaps for {t} digits',art,
                f'<strong>{lo[1]} and {hi[1]} moves.</strong> These are the longest games for the two displayed starts, in order.')
    elif key=='423':
        for label,left,right,note in [
            ('One edge',[(53,88),(160,26),(160,150)],[(267,88),(160,26),(160,150)],
             'Both triangles need the orange edge. For large random graphs the shared-edge term gives the leading variance.'),
            ('One vertex',[(46,35),(46,141),(160,88)],[(274,35),(274,141),(160,88)],
             'The triangles share a vertex. Their internal edges are independent, but a test against a third vertex can reuse an edge.'),
            ('Disjoint',[(30,140),(137,140),(83,37)],[(183,140),(290,140),(237,37)],
             'The triangles have no common vertex. A link between them still enters maximality tests in both directions.')]:
            art=''
            for pts,ink in [(left,navy),(right,teal)]:
                for i,pt in enumerate(pts):
                    art+=line(pt,pts[i-1],ink,5)
            if len(set(left)&set(right))==2:
                art+=line(left[1],left[2],orange,7)
            for pt in sorted(set(left+right)):
                art+=dot(pt,sand if pt in left and pt in right else 'white',8)
            add(label,'Two triangles. '+label,art,note)
    elif key=='424':
        for u in (-2,0,2):
            larger=round(100/(1+exp(-u)))
            width=2.8*(100-larger)
            art=text(160,29,f'Scaled shift u = {u}')
            art+=rect(20,55,width,50,sky,navy,2)+rect(20+width,55,280-width,50,pale,teal,2)
            art+=text(82,138,f'Smaller  {100-larger}%',14)+text(238,138,f'Larger  {larger}%',14)
            add(f'u = {u}',f'Larger size contributes about {larger} percent',art,
                f'<strong>{larger}% for the larger size.</strong> Its limiting share is 1 / (1 + exp(−u)).')
    elif key=='425':
        for n,start in [(16,3),(8,2),(24,4)]:
            def weight(x,y):
                return (comb(n,x)*comb(n,y)*(2**x-1)**(n-y)
                        *(2**y-1)**(n-x)*2**((n-x)*(n-y)))
            best=max(weight(x,y) for x in range(n+1) for y in range(n+1))
            art=text(160,20,'Expected count relative to best',14)
            winners=[]
            for i,y in enumerate((start,start+1)):
                art+=text(56,87+i*51,f'{y} rows',14)
                for j,x in enumerate((start,start+1)):
                    a,b=101+j*102,58+i*51
                    if not i:
                        art+=text(a+45,46,f'{x} cols',14)
                    score=weight(x,y)
                    win=score==best
                    if win:
                        winners.append(f'{x} × {y}')
                    art+=rect(a,b,90,45,pale if win else '#f2f5f6',teal if win else '#c4cbd1',3 if win else 1)
                    art+=text(a+45,b+29,f'{100*score/best:.1f}%')
            names=' and '.join(winners)
            add(f'{n} × {n}',f'Best sizes for side {n} are {names}',art,
                f'<strong>{names}.</strong> '+('Two shapes tie exactly.' if len(winners)==2 else 'A single shape wins.'))
    elif key=='426':
        grid=('1100','1110','0111')
        for rs,cs in [((0,1),(0,1)),((1,2),(1,2)),((2,),(1,2,3))]:
            art=''
            for i,row in enumerate(grid):
                for j,v in enumerate(row):
                    x,y=57+j*52,15+i*50
                    hit=i in rs and j in cs
                    art+=rect(x,y,48,46,pale if hit else '#f2f5f6',teal if hit else '#c4cbd1',2 if hit else 1)
                    art+=text(x+24,y+29,v,17)
            name=('Row ' if len(rs)==1 else 'Rows ')+', '.join(str(i+1) for i in rs)
            cols=', '.join(str(i+1) for i in cs)
            add(name,name+' and columns '+cols,art,
                f'<strong>Columns {cols}.</strong> The selected rectangle contains {len(rs)*len(cs)} of the eight ones. No new row or column fits.')
    elif key=='427':
        bits=(1,1,1,0,0,1,0,1)
        for axis,name in enumerate('XYZ'):
            art=text(160,22,f'Fix the {name} coordinate')
            totals=[]
            for side in (0,1):
                slab=[v for j,v in enumerate(bits) if (j>>(2-axis))&1==side]
                totals.append(sum(slab))
                for j,v in enumerate(slab):
                    x,y=36+side*156+47*(j%2),36+47*(j//2)
                    art+=rect(x,y,43,43,pale if v else '#f2f5f6')+text(x+21,y+27,v,17)
                art+=text(81+156*side,153,f'{name} = {side}')
            add(f'Along {name}',f'Slicing along {name} preserves the sum',art,
                f'<strong>{totals[0]} + {totals[1]} = 5.</strong> Every cell belongs to exactly one plane in this view.')
    elif key=='429':
        for density,h,loss,note in [
            (50,5,1663,'The quick bound is at most 17.54%.'),
            (10,2,48,'The quick bound is at most 0.49%.'),
            (90,16,7372,'Size 18 alone beats either selected size. The quick test fails.')]:
            width=280*(1-loss/10000)
            art=text(160,27,f'Keep sizes {h} and {h+1}')
            art+=rect(20,52,width,47,pale,teal,1)+rect(20+width,52,280-width,47,sand,orange,1)
            art+=text(160,133,f'Captured {(10000-loss)/100:.2f}%')
            add(f'p = {density/100:.1f}',f'At {density}% density the pair misses {loss/100:.2f} percent',
                art,f'<strong>{loss/100:.2f}% outside.</strong> '+note)
    elif key=='428':
        for minimum,total,kept,mode in [(2,1323,48,'2 × 3 × 2'),(3,744,26,'3 × 3 × 3'),(4,305,10,'4 × 4 × 4')]:
            art=text(160,24,'Candidate size triples')
            for i,(label,count) in enumerate([('All sizes',total),('Short list',kept)]):
                y=54+61*i
                art+=text(160,y,f'{label}    {count}')
                art+=rect(20,y+10,280,22,'#f2f5f6')+rect(20,y+10,280*count/total,22,[sky,pale][i],[navy,teal][i],2)
            add(f'Minimum {minimum}',f'Keep {kept} of {total} triples',art,
                f'<strong>{mode} wins.</strong> Both searches find this size. The shorter one skips {total-kept} triples.')
    else:
        raise ValueError(key)
    return panels(rows)


def network_design_chart(key):
    teal,navy,orange = '#12624e','#2b5896','#bb471a'

    def text(x,y,label,size=15):
        return (f'<text x="{x}" y="{y}" style="font-size:{size}px;font-weight:700">'
                f'{e(str(label))}</text>')

    def line(a,b,ink,sw):
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')

    def dot(pt,bg,r):
        return (f'<circle cx="{pt[0]}" cy="{pt[1]}" r="{r}" fill="{bg}" '
                'stroke="#19304a" stroke-width="1"/>')

    def rect(x,y,w,h,fill,stroke='#9fbdba',sw=1):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="{sw}"/>')

    def panels(rows):
        return ('<div class="vchoose">'+''.join(
            f'<button type="button" data-panel="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>'
            for i,(label,_,_) in enumerate(rows))+'</div><div aria-live="polite">'+''.join(
            f'<div class="vpanel"{" hidden" if i else ""}>{drawing}<output>{note}</output></div>'
            for i,(_,drawing,note) in enumerate(rows))+'</div>')

    rows=[]
    mint,peach,sky='#b7ebd8','#ffdfbb','#dbeafa'

    def ring(cx,cy,r,n,angle):
        return [(round(cx+r*cos(angle+j*2*pi/n),2), round(cy+r*sin(angle+j*2*pi/n),2))
                for j in range(n)]

    if key=='430':
        pts=[(144,91)]+ring(144,91,73,5,-pi/2)
        for label,new,bad in [('Wheel',(0,5),60),('Move one link',(2,5),51)]:
            edges=[(0,j) for j in range(1,5)]+[(j,j+1) for j in range(1,5)]+[(1,5),new]
            art=''.join(line(pts[a],pts[b],orange if (a,b)==new else navy,
                             5 if (a,b)==new else 2.5) for a,b in edges)
            for i,(x,y) in enumerate(pts):
                degree=sum(i in edge for edge in edges)
                art+=dot((x,y),peach if degree>4 else sky if degree==4 else mint,13)
                art+=text(x,y+5,degree)
            art+=text(274,78,bad,23)+text(274,100,'fatal pairs',12)
            output=(f'<strong>{bad} pairs of shocks</strong> break the network. '+
                    ('The hub has five links. Move the orange one to another node.' if bad==60 else
                     'Now every node has three or four links. Nine fewer pairs cause failure.'))
            rows.append((label,svg(f'{label}. Six vertices, ten links and {bad} fatal pairs',art,186),output))
    elif key=='431':
        from fractions import Fraction
        ring_a=ring(78,92,53,6,-2*pi/3)+[(78,32)]
        links_a=[(i,(i+1)%6) for i in range(1,6)]+[(0,3),(1,4),(2,5),(0,6),(6,1)]
        # Wheel rim 0, 1, 2, 3, 4, 5. Vertices 1 and 2 subdivide its top edge.
        ring_b=ring(242,92,53,6,-pi)+[(242,92)]
        links_b=[(i,(i+1)%6) for i in range(6)]+[(6,i) for i in (0,3,4,5)]
        for percent in [95,10,6,5]:
            p=Fraction(percent,100)
            y=(1-p)/p
            ra=p**19*sum(c*y**i for i,c in enumerate((1,18,86,56,5)))
            rb=p**20*sum(c*y**i for i,c in enumerate((1,18,102,119,44,6)))
            winner='A' if ra>rb else 'B'
            art=''
            for label,pts,edges,value,cx in [('A',ring_a,links_a,ra,78),('B',ring_b,links_b,rb,242)]:
                win=winner==label
                art+=rect(cx-74,3,148,180,'#effaf5' if win else '#f8fafb',teal if win else '#d1dadf',2 if win else 1)
                art+=text(cx,18,label+(' wins' if win else ''),13)
                art+=''.join(line(pts[i],pts[j],teal if win else navy,2.3) for i,j in edges)
                for i,pt in enumerate(pts):
                    art+=dot(pt,peach if sum(i in edge for edge in edges)==2 else 'white',6)
                art+=text(cx,169,format(float(value),'.5g'),14)
            note=f'<strong>Design {winner} wins.</strong> '
            note+=('The two probabilities are both below one in a trillion.' if percent<=10
                   else 'About 82.8% of A networks and 80.6% of B networks stay connected.')
            rows.append((f'{percent}%',svg(f'{percent}% chance of each shock staying silent. '+note.split('</strong> ')[1],art,188),note))
    elif key=='432':
        root=HERE.parent
        plan=runpy.run_path(str((root/'problems' if (root/'problems').is_dir() else root)/'missing-links/plan.py'))
        for r in (14,12,24):
            D=plan['assignment'](4,7,r)
            low,high=plan['enclosure'](4,7,r,D)
            art=text(160,19,'Second network',14)
            for j in range(7):
                art+=text(64+j*35,43,j,13)
            for i in range(4):
                art+=text(25,71+i*32,i,13)
                for j in range(7):
                    x,y=64+j*35,66+i*32
                    keep=(i,j) not in D
                    art+=rect(x-15,y-14,30,28,mint if keep else '#eff2f3',teal if keep else '#d4dddf')
                    if keep:
                        art+=dot((x,y),teal,4)
            from math import floor,ceil
            a,b=floor(100*low)/100,ceil(100*high)/100
            result=(f'The best possible value is between {a:g} and {b:g}.' if a!=b else
                    f'This reaches the optimum of {a:g}.')
            note=f'<strong>{28-r} links kept.</strong> '+result
            rows.append((f'Keep {28-r}',svg(f'Rows and columns joined by {28-r} links. '+result,art,184),note))
    else:
        raise ValueError(key)
    return panels(rows)


def chart(kind, data, key):
    if kind == 'wiring':
        return network_design_chart(key)
    if kind == 'yearend':
        return yearend_chart(key)
    if kind == 'snakegrid':
        return snake_grid_chart(key)
    if kind == 'graphcase':
        return star_spectrum_chart(key)
    if kind == 'antimagic':
        return antimagic_chart(key)
    if kind == 'dilation':
        return parity_chart(key)
    if kind == 'rainbow':
        return rainbow_chart(key)
    if kind == 'hubs':
        return hub_chart(key)
    if kind == 'paun':
        return matrix_chart(key)
    if kind == 'doubles':
        return doubles_chart(key)
    if kind == 'clockstory':
        return bohr_chart(key)
    if kind == 'monotone':
        return monotone_chart(key)
    if kind == 'granular':
        return granular_chart(key)
    if kind == 'graphdeck':
        return deck_chart(key)
    if kind == 'hamming':
        return hamming_chart(key)
    if kind == 'parking':
        return parking_chart(key)
    if kind == 'kneser':
        return kneser_chart(key)
    if kind == 'sensors':
        return sensor_chart(key)
    if kind == 'spectral':
        return spectral_chart(key)
    if kind == 'layers':
        return layer_chart(data)
    if kind == 'touch':
        return interval_chart()
    if kind == 'parity':
        return (chart('compare', 'Goal=136;Nearest below=135;Nearest above=137', key)
                + '<label>Layers with a triple<input type="range" min="0" max="51" data-triples value="42"></label>'
                + '<output>42 triples and 9 pairs give 135 marks · 1 short</output>')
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
        heading = {'wiring':data, 'yearend':data, 'snakegrid':data, 'graphcase':data, 'antimagic':data, 'dilation':data, 'rainbow':data, 'hubs':data, 'paun':data, 'doubles':data, 'clockstory':data, 'monotone':data, 'granular':data, 'graphdeck':data, 'hamming':data, 'parking':data, 'kneser':data, 'sensors':data, 'spectral':{'matrix':'Two ways to get the same eigenvalue', 'match':'Select a matching',
                    'word':'Two different starts', 'gap':'Approach the boundary', 'swap':'An exchange on 28 vertices',
                    'cubic':'Compare two triples','pair':'Two graphs on seven vertices', 'edges':'Build a graph from pairs',
                    'width':'Width and multiplicity', 'seidel':'The sharp interval'}.get(data),
                   'layers':'Move the sliders to inspect the stack',
                   'touch':'When the endpoints meet', 'parity':'Can 51 odd counts total 136?', 'strip':'Try the rule · flip a bit', 'repairs':'Two minimal repairs · eight vertices',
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
