"""Audit a static Proof Index, its references and its downloadable text files."""
import argparse
import base64
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.files = {}
        self.cards = {}
        self.aliases = {}
        self.card_links = {}
        self.card = None
        self.file = None
        self.reading = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, f"Duplicate id {a['id']}"
            self.ids.add(a['id'])
        if tag == 'section' and a.get('class') == 'card':
            self.card = a['id']
            self.cards[self.card] = a['data-status']
            self.card_links[self.card] = set()
        if tag == 'span' and a.get('class') == 'alias':
            self.aliases[a['id']] = self.card
        if tag == 'a':
            url = a['href']
            self.links.add(url)
            if self.card:
                self.card_links[self.card].add(url)
        if tag == 'details' and a.get('class') == 'file':
            self.file = a['id']
            self.files[self.file] = ''
        if tag == 'code' and self.file:
            self.reading = True

    def handle_data(self, data):
        if self.reading:
            self.files[self.file] += data

    def handle_endtag(self, tag):
        if tag == 'code':
            self.reading = False
        if tag == 'details':
            self.file = None
        if tag == 'section':
            self.card = None


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('page', type=Path, nargs='?', default=ROOT/'docs/research.html')
    page = parser.parse_args().page
    reader = Index()
    html = page.read_text(encoding='utf-8')
    reader.feed(html)
    reader.close()
    encoded = html.split('id="steinerTable">', 1)[1].split('</script>', 1)[0]
    witness = base64.b64decode(encoded, validate=True)
    assert witness == (ROOT/'certificates/Steiner-2047-factors.bin').read_bytes()
    assert hashlib.sha256(witness).hexdigest() == '5feddced6270398b9b8d0a39e63f99e917c0a7968ed51cc1be22fb138bd81387'
    print('Embedded Steiner certificate matches the independent checker input.')
    fragments = {s[1:] for s in reader.links if s.startswith('#')}
    assert fragments <= reader.ids, fragments - reader.ids
    for link in reader.links:
        if not link.startswith('#'):
            url = urlsplit(link)
            assert url.scheme == 'https' and url.hostname, link

    items = read(ROOT/'docs/questions.json')
    notes = [r for r in read(ROOT/'docs/records.json')
             if r.get('collection') in ('26dec2026', 'round2', 'round3', 'round4')]
    notes.extend(items['companion'])
    base = ROOT/'problems' if (ROOT/'problems').is_dir() else ROOT
    sources = {r['slug']+'-'+f: base/r['slug']/f for r in notes for f in r['files']}
    sources.update({'test-'+p.stem: p for p in (ROOT/'scripts/checks').glob('*.py')})
    assert sources.keys() == reader.files.keys(), sources.keys() ^ reader.files.keys()
    for key, path in sources.items():
        assert path.read_text(encoding='utf-8') == reader.files[key], path

    cards = {}
    aliases = {}
    for q in items['questions']:
        key = f"q{q['number']}"
        aliases.update({f'q{i}': key for i in q.get('aliases', [])})
        cards[key] = q['status']
        url = q.get('url') or f"https://arxiv.org/pdf/{q['id']}v{q['version']}#page={q['page']}"
        assert url in reader.card_links[key], key
        if q['slug']:
            assert '#'+q['slug'] in reader.card_links[key], key
    for r in read(base/'empirical-series/cases.json'):
        key = r['id']
        cards[key] = 'Identity'
        assert {'https://oeis.org/'+key, '#empirical-series'} <= reader.card_links[key], key
    assert aliases == reader.aliases, 'An old question link has changed destination'
    assert cards == reader.cards, 'Question, status or identity mismatch'
    print(f'{len(cards)} cards, {len(fragments)} internal targets, '
          f'{len(sources)} embedded files verified against local sources.')


if __name__ == '__main__':
    main()
