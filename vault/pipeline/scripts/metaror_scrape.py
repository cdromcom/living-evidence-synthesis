#!/usr/bin/env python3
"""MetaROR evaluated works (JP, 2026-12-03): lists the 'article' posts through the site's public WordPress interface (robots.txt allows all agents), reads each article page (1 second apart) and keeps title, authors, MetaROR DOI, preprint DOI, dates, abstract, editors and the number of reviews.
  python3 metaror_scrape.py     writes ~/.cache/lives-bench/screening/metaror/records.json"""
import html, json, re, time, urllib.request
from pathlib import Path
OUT = Path.home() / '.cache/lives-bench/screening/metaror'
H = {'User-Agent': 'lives-screening/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read().decode('utf-8', 'replace')
def list_articles():
    """All 'article' posts (id, title, link, slug, modified) from the public WordPress interface."""
    arts = []; p = 1
    while True:
        r = urllib.request.urlopen(urllib.request.Request(f'https://metaror.org/wp-json/wp/v2/article?per_page=100&page={p}', headers=H), timeout=60); arts += json.load(r)
        if p >= int(r.headers.get('X-WP-TotalPages') or 1): break
        p += 1
    return arts


def read_articles(arts):
    """Reads the page of each article (1 second apart) and returns the records."""
    recs = []
    for a in arts:
        h = get(a['link']); t = re.sub(r'<(script|style|svg)[^>]*>.*?</\1>', '', h, flags=re.S); t = re.sub(r'<br\s*/?>|</p>|</h\d>|</div>|</li>', '\n', t); t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' '); t = re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*\n+', '\n', t))
        title = html.unescape(a['title']['rendered']); i = t.find('Cite this work as:'); cite = t[i + 18:i + 700].split('\n')[1] if i >= 0 else ''
        m = re.search(r'doi\.org/(10\.70744/\S+)', cite); mdoi = m.group(1).rstrip('.') if m else ''
        e = t.find('\n', t.find('\n', i) + 1); j = t.find(title, e); blk = t[j + len(title):] if j >= 0 else ''; k = blk.find('Originally published'); head = blk[:k] if k >= 0 else blk[:600]
        lines = [x.strip() for x in head.split('\n') if x.strip()]; authors = lines[0] if lines else ''
        po = re.search(r'Originally published on ([A-Z][a-z]+ \d+, \d{4})\s*at:?\s*\n?\s*(\S+)', blk); pd, pu = (po.group(1), po.group(2)) if po else ('', '')
        pdoi = re.sub(r'^https?://(dx\.)?doi\.org/', '', pu).lower() if 'doi.org' in pu else ''
        ai = [m.end() for m in re.finditer(r'\nAbstract\n', t)]; ai = [x for x in ai if not t[x:x + 9].startswith('Full text')]; abstract = ''
        if ai:
            x = ai[-1]; y = t.find('\nFull text\n', x); abstract = ' '.join(t[x:y if y > 0 else x + 3000].split())
        ed = re.search(r'\nEditors?\n(.*?)\n(?:Editorial assessment|Peer review)', t[t.find('Full text', i) if i >= 0 else 0:], re.S)
        dm = re.search(r'Published at MetaROR\n([A-Z][a-z]+ \d+, \d{4})', t)
        recs.append({'wp_id': a['id'], 'title': title, 'url': a['link'], 'slug': a['slug'], 'authors': authors, 'metaror_doi': mdoi, 'preprint_url': pu, 'preprint_doi': pdoi, 'preprint_date': pd, 'metaror_date': dm.group(1) if dm else '', 'abstract': abstract, 'peer_reviews': len(set(re.findall(r'\nPeer review (\d+)\n', t))), 'has_author_response': 'Author response' in t, 'wp_modified': a['modified']})
        time.sleep(1)
    return recs


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True); arts = list_articles(); print(len(arts), 'articles', flush=True); recs = read_articles(arts)
    json.dump(recs, open(OUT / 'records.json', 'w'), ensure_ascii=False, indent=1)
    print('records', len(recs), 'with abstract', sum(1 for r in recs if r['abstract']), 'with metaror doi', sum(1 for r in recs if r['metaror_doi']), 'with preprint doi', sum(1 for r in recs if r['preprint_doi']), 'without authors', sum(1 for r in recs if not r['authors']))
