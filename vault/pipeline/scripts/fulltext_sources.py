#!/usr/bin/env python3
"""Which papers have structured full text (JATS XML or HTML) besides the PDF: plan step A1, report mode only (JP, 2026-12-11).

  python3 fulltext_sources.py report [--seeds] [--force]   look up every paper, write provenance/fulltext-sources.json, print the share per source and 3 examples each
  python3 fulltext_sources.py show                         print the stored table again (no network)

Papers: the 41 distinct papers in runs/2026-*/*/picost.json (latest run per paper); with --seeds also the 121 seed papers of config/seed_corpus_2026-12-08.json
(DOIs from provenance/seed-paper-licenses.json). Duplicates are merged by DOI or title.
Sources checked, all free and public, with metadata calls or HEAD requests only (no full text is downloaded):
  arxiv_html     arXiv id from the DOI (10.48550/arxiv.X), the seed record's URL or an arXiv location in OpenAlex; HEAD https://arxiv.org/html/<id> answers 200 (falls back to ar5iv.labs.arxiv.org)
  pmc_jats       Europe PMC search by DOI: the record is in Europe PMC with full text (inEPMC = Y) and is open access or has a PMCID; then HEAD on the fullTextXML endpoint must answer 200
  rxiv_jats      bioRxiv or medRxiv details API (api.biorxiv.org) lists a jatsxml URL for the DOI
  crossref_link  Crossref work record lists a full-text link with an XML or HTML content type. This says the publisher offers it, not that it is open: many of these links need a subscription
                 or a text-mining token, so the share is reported with and without this source.
Rate: at least 1 second between calls to the same host. Keys: only OPENALEX_API_KEY, loaded by call_logger.load_env from ~/.config/lives-ai-raters/.env and never printed.
No e-mail address is sent; the User-Agent is a generic client name."""
import glob, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

PIPE = Path(__file__).resolve().parents[1]
OUT = PIPE / 'provenance' / 'fulltext-sources.json'
SEED_LIC = PIPE / 'provenance' / 'seed-paper-licenses.json'
SEED = PIPE / 'config' / 'seed_corpus_2026-12-08.json'
UA = {'User-Agent': 'lives-pipeline/1.0 (full-text coverage check; public metadata only)'}
_last = {}


def _wait(url, gap=1.0):
    h = urllib.parse.urlparse(url).netloc; d = time.time() - _last.get(h, 0)
    if d < gap: time.sleep(gap - d)
    _last[h] = time.time()


def get_json(url):
    if 'api.openalex.org' in url:
        cl.load_env(); k = os.environ.get('OPENALEX_API_KEY')
        if k: url += ('&' if '?' in url else '?') + 'api_key=' + k
    for i in range(3):
        _wait(url)
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 * (i + 1))
        except Exception: time.sleep(2 * (i + 1))
    return None


def head(url):
    """(status, final URL) of a HEAD request; status 0 when the host did not answer."""
    for i in range(2):
        _wait(url)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA, method='HEAD'), timeout=30); return r.status, r.geturl()
        except urllib.error.HTTPError as e: return e.code, url
        except Exception: time.sleep(2)
    return 0, url


def norm_title(s): return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def norm_doi(d):
    d = (d or '').strip().lower(); d = re.sub(r'^https?://(dx\.)?doi\.org/', '', d)
    return d if d.startswith('10.') else ''


def run_papers():
    """The 41 distinct papers of runs/2026-*/ (latest run per paper): title, DOI (picost, else the seed record matched by source PDF name or title)."""
    seeds = json.loads(SEED_LIC.read_text(encoding='utf-8')) if SEED_LIC.exists() else {}
    by_title = {norm_title(v.get('title') or k)[:40]: k for k, v in seeds.items()}
    latest = {}
    for f in sorted(glob.glob(str(PIPE / 'runs' / '2026-*' / '*' / 'picost.json'))): latest[Path(f).parent.name] = Path(f).parent
    out = []
    for ck, d in sorted(latest.items()):
        paper = json.loads((d / 'picost.json').read_text(encoding='utf-8')).get('paper', {})
        p = (json.loads((d.parent / 'manifest.json').read_text(encoding='utf-8')).get('papers') or {}).get(ck, {})
        src = p.get('source_pdf') or p.get('pdf') or ''; key = Path(src).stem
        if key not in seeds: key = by_title.get(norm_title(paper.get('title'))[:40], key)
        s = seeds.get(key, {}); arx = re.search(r'arXiv:(\d{4}\.\d{4,5})', str(paper.get('venue', '')))
        doi = norm_doi(paper.get('doi')) or norm_doi(s.get('doi')) or ('10.48550/arxiv.' + arx.group(1) if arx else '')
        out.append({'key': ck, 'title': paper.get('title', ''), 'doi': doi, 'seed_url': s.get('url', ''), 'in_runs': True})
    return out


def seed_papers():
    seeds = json.loads(SEED_LIC.read_text(encoding='utf-8')) if SEED_LIC.exists() else {}
    return [{'key': k, 'title': v.get('title') or k, 'doi': norm_doi(v.get('doi')), 'seed_url': v.get('url', ''), 'in_runs': False} for k, v in seeds.items()]


def arxiv_id(doi, url, oa):
    m = re.match(r'10\.48550/arxiv\.(.+)$', doi or '')
    if m: return m.group(1)
    for u in [url] + [(l or {}).get('landing_page_url') or '' for l in (oa or {}).get('locations', [])]:
        m = re.search(r'arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})', u or '')
        if m: return m.group(1)
    return ''


def look_up(p):
    doi = p['doi']; r = {'arxiv_id': '', 'arxiv_html': '', 'pmc_jats': '', 'rxiv_jats': '', 'crossref_link': '', 'notes': []}
    oa = get_json('https://api.openalex.org/works/doi:' + urllib.parse.quote(doi) + '?select=ids,locations,doi,title') if doi and not doi.startswith('10.48550') else None
    if not doi:
        res = get_json('https://api.openalex.org/works?per-page=3&select=ids,locations,doi,title&search=' + urllib.parse.quote(p['title'])) or {}
        for w in res.get('results', []):
            if norm_title(w.get('title'))[:40] == norm_title(p['title'])[:40]: oa = w; doi = norm_doi(w.get('doi')); p['doi'] = doi; r['notes'].append('DOI from OpenAlex title search'); break
    aid = arxiv_id(doi, p.get('seed_url', ''), oa); r['arxiv_id'] = aid
    if aid:
        st, fin = head(f'https://arxiv.org/html/{aid}')
        if st == 200: r['arxiv_html'] = f'https://arxiv.org/html/{aid}'
        else:
            st2, fin2 = head(f'https://ar5iv.labs.arxiv.org/html/{aid}')
            if st2 == 200 and '/html/' in fin2: r['arxiv_html'] = fin2
            else: r['notes'].append(f'arXiv HTML: HEAD {st}, ar5iv {st2}')
    if doi and not doi.startswith('10.48550'):
        e = get_json('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query=' + urllib.parse.quote(f'DOI:"{doi}"')) or {}
        hits = (e.get('resultList') or {}).get('result', [])
        if hits:
            h = hits[0]; pmcid = h.get('pmcid', '')
            if h.get('inEPMC') == 'Y' and (h.get('isOpenAccess') == 'Y' or pmcid):
                fid = pmcid or h.get('id', ''); url = f'https://www.ebi.ac.uk/europepmc/webservices/rest/{fid}/fullTextXML'
                st, _ = head(url)
                if st == 200: r['pmc_jats'] = url
                else: r['notes'].append(f'Europe PMC lists full text but fullTextXML HEAD answered {st}')
            else: r['notes'].append(f"Europe PMC record {h.get('source')} {h.get('id')} without open full text (inEPMC {h.get('inEPMC')}, OA {h.get('isOpenAccess')})")
        if doi.startswith('10.1101/') or doi.startswith('10.64898/'):
            for server in ('medrxiv', 'biorxiv'):
                b = get_json(f'https://api.biorxiv.org/details/{server}/{doi}/na/json') or {}
                coll = b.get('collection') or []
                if coll:
                    j = coll[-1].get('jatsxml', '')
                    if j: r['rxiv_jats'] = j
                    else: r['notes'].append(f'{server} record without jatsxml')
                    break
        c = get_json('https://api.crossref.org/works/' + urllib.parse.quote(doi)) or {}
        links = (c.get('message') or {}).get('link') or []
        x = [l for l in links if re.search(r'xml|html', l.get('content-type', ''))]
        if x: r['crossref_link'] = x[0]['URL']; r['crossref_type'] = x[0].get('content-type')
        elif c: r['notes'].append('Crossref link types: ' + (', '.join(sorted({l.get('content-type', '') for l in links})) or 'none'))
        else: r['notes'].append('no Crossref record')
    return r


SOURCES = ['arxiv_html', 'pmc_jats', 'rxiv_jats', 'crossref_link']


def report(rows):
    for label, sel in (('41 run papers', [x for x in rows if x['in_runs']]), ('121 seed papers', [x for x in rows if x.get('in_seeds')]), ('all distinct papers', rows)):
        if not sel: continue
        n = len(sel); open_ = sum(any(x[s] for s in SOURCES[:3]) for x in sel); anyx = sum(any(x[s] for s in SOURCES) for x in sel)
        print(f'\n== {label}: {n} papers; open structured text (arXiv HTML, PMC JATS, bioRxiv/medRxiv JATS) {open_} ({open_ / n:.0%}); including Crossref publisher links {anyx} ({anyx / n:.0%})')
        for s in SOURCES:
            hit = [x for x in sel if x[s]]
            print(f'  {s}: {len(hit)} ({len(hit) / n:.0%})')
            for x in hit[:3]: print(f"     {x['key'][:60]} | {x['doi'] or '-'} | {x[s]}")
        none = [x for x in sel if not any(x[s] for s in SOURCES)]
        print(f'  none: {len(none)}'); [print(f"     {x['key'][:60]} | {x['doi'] or 'no DOI'} | {'; '.join(x['notes'])[:140]}") for x in none[:5]]


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('report', 'show'): print(__doc__); sys.exit(1)
    store = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {}
    if sys.argv[1] == 'show': report(list(store.values())); return
    papers = run_papers() + (seed_papers() if '--seeds' in sys.argv else [])
    merged = {}
    for p in papers:
        k = p['doi'] or norm_title(p['title'])[:40]
        if k in merged:
            merged[k]['in_runs'] |= p['in_runs']; merged[k]['in_seeds'] = merged[k].get('in_seeds') or not p['in_runs']; continue
        merged[k] = {**p, 'in_seeds': not p['in_runs']}
    t0 = time.time()
    for i, (k, p) in enumerate(merged.items()):
        if k in store and '--force' not in sys.argv: store[k].update(in_runs=p['in_runs'], in_seeds=p['in_seeds']); continue
        store[k] = {**p, **look_up(p), 'checked': time.strftime('%Y-%m-%d')}
        OUT.write_text(json.dumps(store, indent=1, ensure_ascii=False), encoding='utf-8')
        print(f'{i + 1}/{len(merged)} {p["key"][:50]} done ({time.time() - t0:.0f} s)', flush=True)
    store = {k: v for k, v in store.items() if k in merged}
    OUT.write_text(json.dumps(store, indent=1, ensure_ascii=False), encoding='utf-8')
    report(list(store.values()))


if __name__ == '__main__': main()
