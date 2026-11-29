#!/usr/bin/env python3
"""Grounding quotes for the script-made Quality Signals rows (JP, 2026-11-28): every scripted row points at the text that supports it.
Two kinds of quote, kept in one stored item ('script-quotes'):
  paper   a sentence copied from the PDF, with the PDF page (the sentence that holds the link, the statistic or the flagged text)
  source  text read from the place that was checked (API field value, README line, file name, DOI string), with its address
Every paper quote is looked up again in the PDF text of its page and marked verified yes or no; source quotes are marked 'source' (the stored response hash in the provenance item backs them).
A row with no positive finding (no licence, no release) gets a 'nothing found' entry that names where the script looked, not a quote.
  python3 quotes.py CITEKEY PDF [--write]"""
import json, re, sys
from pathlib import Path
import store

ROWS = {'code-quality-fair': 'Code Quality', 'data-quality-fair': 'Data Quality', 'live-code': 'Code link live', 'live-data': 'Data link live', 'live-registration': 'Registration link live',
        'statistic-accuracy': 'Statistical Accuracy', 'ai-writing-check': 'AI Writing Check'}


def flat(s): return re.sub(r'\s+', ' ', (s or '').replace('­', '').replace('-\n', '')).strip()


def pages(pdf):
    import fitz
    with fitz.open(pdf) as d: return [flat(p.get_text()) for p in d]


def sentence_with(text, needle, width=420):
    """The sentence (or a window of at most `width` characters) of `text` that contains `needle`, or None."""
    low = text.lower(); i = low.find(needle.lower())
    if i < 0: return None
    k = text.rfind('. ', 0, i); a = max(k + 2 if k >= 0 else 0, i - width // 2); a = max(a, 0)
    m = re.search(r'(?<=[A-Za-z0-9\)\]/])\. (?=[A-Z0-9])', text[i + len(needle):])
    b = i + len(needle) + (m.start() + 1 if m else 160); b = min(b, a + width + len(needle))
    return text[a:b].strip()


def needles(url):
    u = re.sub(r'^https?://(www\.)?', '', url).rstrip('/'); return [u, u.split('/', 1)[-1] if '/' in u else u]


def verify(q, pgs):
    if q['type'] != 'paper': return 'source'
    p = q.get('page'); body = pgs[p - 1] if p and 0 < p <= len(pgs) else ' '.join(pgs)
    return 'yes' if flat(q['text']).lower() in body.lower() else 'no'


def annotation_quote(pdf, url, page):
    """Fallback for a link that exists only as a clickable annotation (the printed text says 'GitHub', not the address): the sentence around the clickable words."""
    import fitz
    nds = [n.lower() for n in needles(url)]
    with fitz.open(pdf) as d:
        for n in ([page] if page else []) + [k for k in range(1, len(d) + 1) if k != page]:
            pg = d[n - 1]
            for lk in pg.get_links():
                if not any(nd in (lk.get('uri') or '').lower() for nd in nds): continue
                r = lk['from']; anchor = flat(pg.get_textbox(r))
                for b in pg.get_text('blocks'):
                    if fitz.Rect(b[:4]).intersects(r):
                        body = flat(b[4]); s = sentence_with(body, anchor) if anchor else None
                        return {'type': 'paper', 'text': (s or body)[:420], 'page': n, 'anchor': anchor}
    return None


def paper_quote_for(url, page, pgs, pdf=None):
    cand = [page] if page and 0 < page <= len(pgs) else []
    cand += [n for n in range(1, len(pgs) + 1) if n not in cand]
    for n in cand:
        for nd in needles(url):
            s = sentence_with(pgs[n - 1], nd)
            if s: return {'type': 'paper', 'text': s, 'page': n}
    return annotation_quote(pdf, url, page) if pdf else None


def build(pdf, items):
    """List of quote dicts: row, type, text, page, supports, address."""
    pgs = pages(pdf); by = {i['id']: i for i in items}; out = []
    def add(row, type_, text, supports, page=None, address=''):
        if text: out.append({'row': row, 'type': type_, 'text': text, 'page': page, 'supports': supports, 'address': address})
    # links in the paper body (not the reference list): the sentence around each code, data and registration link
    for i in items:
        d = i.get('data') or {}
        if not i['id'].startswith('link-') or d.get('in_references'): continue
        row = {'code repository': 'live-code', 'data repository': 'live-data', 'registry': 'live-registration'}.get(d.get('class'))
        if not row: continue
        q = paper_quote_for(d.get('url', ''), d.get('page'), pgs, pdf)
        if q: add(row, 'paper', q['text'], f"link found in the paper: {d['url']}", q['page'])
        add(row, 'source', f"HTTP {d.get('http_status', '')} {d.get('label', '')}; final address {d.get('final_url') or d.get('url')}".replace('HTTP  ', 'Result: '), f"link check result for {d['url']}", None, d.get('final_url') or d.get('url'))
    for k in ('code', 'data'):   # links the repository checks found that have no link item (for example a ResearchBox box)
        pass
    # code quality: sentence that names the repository, then the facts read from the repository
    for r in (by.get('code-repo', {}).get('data') or {}).get('repositories', []):
        q = paper_quote_for(r.get('repo_url', ''), None, pgs, pdf)
        if q: add('code-quality-fair', 'paper', q['text'], f"the paper names the repository {r['repo_url']}", q['page'])
        api = r.get('api_url') or r.get('repo_url')
        if r.get('license'): add('code-quality-fair', 'source', f"license: {r['license']}" + (f" ({r['license_name']})" if r.get('license_name') else ''), 'licence (howfairis criterion 2)', None, api)
        else: out.append({'row': 'code-quality-fair', 'type': 'nothing found', 'text': 'No licence is reported by the repository API.', 'page': None, 'supports': 'licence (howfairis criterion 2)', 'address': api})
        for h in (r.get('readme') or {}).get('matching_headings', [])[:2]: add('code-quality-fair', 'source', f"README heading: {h}", 'README instructions', None, r.get('repo_url'))
        for f in (r.get('dependency_files') or [])[:2]: add('code-quality-fair', 'source', f"dependency file: {f['file']} ({f.get('state')})", 'dependency file', None, r.get('repo_url'))
        if r.get('releases') or r.get('tags'): add('code-quality-fair', 'source', 'release or tag: ' + ', '.join([x.get('tag') for x in r.get('releases') or [] if x.get('tag')] + list(r.get('tags') or []))[:200], 'release or tag', None, r.get('repo_url'))
        else: out.append({'row': 'code-quality-fair', 'type': 'nothing found', 'text': 'No release or tag in the repository.', 'page': None, 'supports': 'release or tag', 'address': r.get('repo_url')})
        sh = r.get('software_heritage') or {}
        if sh.get('archived'): add('code-quality-fair', 'source', f"Software Heritage has the repository (last visit {sh.get('last_visit')})", 'archived in Software Heritage', None, sh.get('url'))
    # data quality (repository data check): the evidence the criteria stand on
    gd = (by.get('fair-data-github') or {}).get('data') or {}
    for c in gd.get('checks', []):
        if not c.get('assessed'): continue
        q = paper_quote_for(c['url'], None, pgs, pdf)
        if q: add('data-quality-fair', 'paper', q['text'], f"the paper names the data repository {c['url']}", q['page'])
        n = {'c1': 'criterion 1 data files in open formats', 'c2': 'criterion 2 data description', 'c3': 'criterion 3 licence', 'c4': 'criterion 4 release or tag', 'c5': 'criterion 5 archived with a DOI'}
        for k, lab in n.items():
            ev = (c.get(k) or {}).get('evidence') or []
            for e in ev[:2]: add('data-quality-fair', 'source', e['text'], lab, None, e.get('address') or c['url'])
            if not (c.get(k) or {}).get('met'): out.append({'row': 'data-quality-fair', 'type': 'nothing found', 'text': f"Not met: {lab}.", 'page': None, 'supports': lab, 'address': c['url']})
    # statistics: the sentence with each flagged statistic
    for f in ((by.get('stat-checks') or {}).get('data') or {}).get('findings', []):
        add('statistic-accuracy', 'paper', flat(f.get('text')), f"{f.get('check')}: {f.get('finding')}", None if not str(f.get('page', '')).isdigit() else int(f['page']), '')
    # AI writing: the segments Pangram flagged
    aw = ((by.get('ai-writing') or {}).get('data') or {})
    for w in aw.get('flagged_windows', []): add('ai-writing-check', 'paper', flat(w['text'])[:400], f"Pangram label {w.get('label')}, score {w.get('ai_assistance_score')}", None, 'Pangram pangram-4')
    if (by.get('ai-writing') or {}) and not aw.get('flagged_windows') and 'flagged_windows' in aw: out.append({'row': 'ai-writing-check', 'type': 'nothing found', 'text': 'Pangram flagged no AI or AI-assisted segment.', 'page': None, 'supports': 'AI writing', 'address': 'Pangram pangram-4'})
    for q in out: q['verified'] = verify(q, pgs)
    return out


def item(pdf, items):
    qs = build(pdf, items); n = sum(1 for q in qs if q['type'] in ('paper', 'source')); bad = sum(1 for q in qs if q['verified'] == 'no')
    return store.make_item('script-quotes', 'Grounding quotes for scripted rows', 'quotes.py', 'ok' if not bad else 'flag', f"{n} supporting quotes for {len({q['row'] for q in qs})} scripted rows; {bad} paper quotes could not be found again in the PDF.", '', '', None, None, {'quotes': qs})


if __name__ == '__main__':
    ck, pdf = sys.argv[1], sys.argv[2]; st = store.load(); items = st['papers'][ck]['provenance']; it = item(pdf, items); print(it['result'])
    for q in it['data']['quotes']: print(f"[{q['row']}] {q['type']} p.{q['page']} {q['verified']}: {q['text'][:150]}")
    if '--write' in sys.argv:
        st['papers'][ck]['provenance'] = [i for i in items if i['id'] != 'script-quotes'] + [it]; store.STORE.write_text(json.dumps(st, indent=1, ensure_ascii=False)); print('written')
