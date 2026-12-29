"""Turn the Indonesian December thread into a self-contained reading page."""
from html import escape
from pathlib import Path
import re
import runpy
from urllib.parse import urlencode

root = Path(__file__).resolve().parents[1]
docs = root/'docs'
site = 'https://matthew-eucaristo.github.io/math-problems/'
url = site+'cerita/desember.html'
title = 'Jalurnya tambah panjang, kok tempatnya malah lebih kecil?'
description = 'Dari empat wadah koin ke 15 pertanyaan di lima makalah dan 100 teka-teki papan biner. Coba contohnya, lalu periksa bukti dan kodenya.'
posts = re.split(r'\n\n(?=\d+/23\n)',(docs/'cerita/desember.txt').read_text().strip())
assert len(posts) == 23
chapters = {1:'Empat wadah koin', 6:'Ada berapa pilihan?', 13:'Dari kubus ke kipas',
            16:'Satu pusat, dua daun', 18:'Selisih empat papan', 22:'Apa yang sudah diperiksa?'}
guides = runpy.run_path(str(root/'scripts/proof_guides.py'))
widgets = {1:('323','Geser panjang bagian turun dari 3 ke 4.'),
           6:('325','Pilih satu titik, lalu coba tambahkan titik kedua.'),
           17:('336','Geser jumlah salinan. Gambar memperlihatkan contoh dengan enam salinan.')}
translations = {'Length of the downward run':'Panjang bagian turun','3 up, 3 down, 3 up':'3 naik, 3 turun, 3 naik',
                '3 up, 4 down, 3 up':'3 naik, 4 turun, 3 naik','Vertex ':'Titik ',
                'Every pair of the four vertices is joined':'Keempat titik saling terhubung',
                'Copies of E':'Jumlah salinan graf E', 'Example · 6 copies + hub + 2 leaves':'6 salinan + pusat + 2 daun',
                'Example with six blocks. Each line to a block joins the hub to every vertex in it.':
                'Contoh enam salinan. Garis ke satu salinan mewakili sambungan ke semua titiknya.',
                'Empty set':'Pilihan kosong','valid basis':'basis sah',' of 5':' dari 5',
                'invalid, two selected vertices share an edge':'gagal, dua titik pilihanmu terhubung',
                ' · order ':' · orde ', ' vertices · gap ':' titik · selisih ', ' copies':' salinan', ' copy':' salinan'}
def local(text):
    for source,target in translations.items():
        text = text.replace(source,target)
    return text

def article_post(i,post):
    number,body = post.split('\n',1)
    assert number == f'{i}/23'
    # All non-URL characters here are single code points. Count even combining
    # sequences conservatively and use the t.co transformed length for URLs.
    weighted = re.sub(r'https://\S+', 'x'*23,post)
    length = sum(1 if ord(c)<=4351 or 8192<=ord(c)<=8205 or 8208<=ord(c)<=8223
                 or 8242<=ord(c)<=8247 else 2 for c in weighted)
    assert length <= 280, (i,length)
    parts = []
    if i in chapters:
        parts.append(f'<h2 id="bagian-{i}">{chapters[i]}</h2>')
    parts.append(f'<section id="p{i}"><a class="counter" href="#p{i}" aria-label="Bagian {i}">{i:02}</a><div>')
    for text in body.split('\n\n'):
        if text.startswith('https://'):
            assert text.startswith(site)
            path = text[len(site):]
            key = re.fullmatch(r'explore/q(\d+)\.html',path)
            if key:
                assert (docs/path).is_file()
                label = 'Coba Q'+key[1]+' dan baca buktinya'
            elif path.startswith('?'):
                label = 'Lihat semua 15 pertanyaan'
            else:
                assert not path
                label = 'Buka Math Problems'
            parts.append(f'<a class="action" href="../{escape(path)}">{label} →</a>')
        else:
            assert 'https://' not in text
            parts.append('<p>'+escape(text).replace('\n','<br>')+'</p>')
    if i in widgets:
        key,tip = widgets[i]
        kind,data,_ = guides['examples'][key][1]
        plot = local(guides['chart'](kind,data,key))
        parts.append(f'<figure class="viz">{plot}<figcaption>{tip}</figcaption></figure>')
    return ''.join(parts)+'</div></section>'

if __name__ == '__main__':
    body = '\n'.join(article_post(i,post) for i,post in enumerate(posts,1))
    toc = ' '.join(f'<a href="#bagian-{i}">{chapter}</a>' for i,chapter in chapters.items())
    share = 'https://twitter.com/intent/tweet?'+urlencode(dict(text=title,url=url))
    script = (root/'scripts/guide.js').read_text()
    # Only the event handlers for the three mathematical examples are needed.
    script = local(script[script.index('(() => {',script.index('// December paper examples')):])
    css = (root/'scripts/guide.css').read_text()
    output = f"""<!doctype html>
<html lang="id"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Math Problems</title>
<link rel="canonical" href="{url}"><link rel="icon" href="../mark.svg">
<meta name="description" content="{description}">
<meta property="og:type" content="article"><meta property="og:title" content="{title}">
<meta property="og:description" content="{description}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{site}explore/q323.png"><meta name="twitter:card" content="summary_large_image">
<style>{css}
*{{box-sizing:border-box}}body{{margin:0;background:#fbfaf6;color:#13243a;font:18px/1.68 system-ui,sans-serif}}
main,header,footer{{max-width:760px;margin:auto;padding:0 clamp(16px,4vw,32px)}}
header{{padding-block:24px 16px}}header div,nav,footer{{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center}}
header div{{justify-content:space-between;font-size:15px}}header div a{{display:flex;align-items:center;gap:10px}}
h1,h2{{font:normal clamp(39px,7vw,68px)/1.07 Georgia,serif;letter-spacing:-.035em}}
h1{{margin:46px 0 20px}}h2{{font-size:clamp(28px,5vw,39px);margin:40px 0 15px}}
a{{color:#125f4e;text-underline-offset:4px;font-weight:630}}nav,footer,.action{{font-size:.9rem}}
nav{{margin-top:26px}}section{{display:grid;grid-template-columns:2ch minmax(0,1fr);gap:clamp(12px,4vw,32px);padding:23px 0;border-top:1px solid #d2dcd7}}
section:target{{border-top-color:#bf4423}}.counter{{color:#aa3b17;font:600 15px/2 monospace;text-decoration:none}}
section p{{margin:0 0 1em}}section p:last-child,figure.viz{{margin-bottom:0}}.viz{{max-width:510px}}
footer{{border-top:2px solid #13243a;padding-block:24px 60px}}footer p{{margin:0}}
</style></head>
<body><header><div><a href="../"><img width="30" height="30" src="../mark.svg" alt="">Math Problems</a>
<span>Matthew Eucaristo · 29 Desember 2026</span></div><h1>{title}</h1>
<p>{description}</p><nav aria-label="Daftar isi">{toc}</nav></header>
<main>{body}</main>
<footer><p>Catatan riset berbantuan AI. Untuk tiap pertanyaan, lihat sumber asli dan batas pemeriksaan pada halaman buktinya.</p>
<a href="../research-audit.md">Catatan verifikasi</a><a href="desember.txt" download>Unduh teks utas</a>
<a href="{escape(share)}" rel="noopener noreferrer">Bagikan artikel di X ↗</a></footer>
<script>{script}</script></body></html>
"""
    (docs/'cerita/desember.html').write_text(output)
    print(len(posts),'posts within 280 weighted characters,',len(widgets),'interactive examples')
