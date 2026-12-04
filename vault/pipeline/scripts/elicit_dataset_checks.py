#!/usr/bin/env python3
"""Dataset check and Dataset FAIRness check for papers without their PDFs (JP, 2026-12-03). Input: DOIs of the papers JP marked yes on the Elicit tab.

  python3 elicit_dataset_checks.py lookup   step 1 and 2: for each paper ask OpenAlex, Unpaywall, Crossref and DataCite for open-access status and linked datasets
  python3 elicit_dataset_checks.py fair     step 3: for each dataset found, run data_checker (repository and persistent identifier) and FAIR-Checker (12 metrics)
Reads ~/.cache/lives-bench/screening/elicit_dataset/yes_rows.json ([[doi, url], ...]); writes lookup.json, fair.json and summary.csv in the same folder.
Unpaywall requires an email address; it is read from UNPAYWALL_EMAIL in ~/.config/lives-ai-raters/.env and never printed."""
import csv, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).resolve().parent / 'provenance'))
import _http, data_checker, fair_checker

D = Path.home() / '.cache/lives-bench/screening/elicit_dataset'


def env(k):
    if k not in os.environ:
        p = Path.home() / '.config/lives-ai-raters/.env'
        for line in p.read_text().splitlines() if p.exists() else []:
            if line.startswith(k + '='): os.environ[k] = line.split('=', 1)[1].strip().strip('"\'')
    return os.environ.get(k)


def get(url, params=None, headers=None):
    r = _http.fetch('GET', url, params=params, headers=headers, retries=2)
    try: return r['status'], json.loads(r['text'])
    except ValueError: return r['status'], None


def resolve(doi, url):
    if doi: return doi.lower()
    m = re.search(r'arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})', url)
    if m: return '10.48550/arxiv.' + m.group(1)
    m = re.search(r'doi\.org/(10\..+)$', url)
    if m: return m.group(1).lower()
    m = re.search(r'semanticscholar\.org/paper/([0-9a-f]{40})', url)
    if m:
        k = env('SEMANTIC_SCHOLAR_API_KEY'); s, d = get(f'https://api.semanticscholar.org/graph/v1/paper/{m.group(1)}', {'fields': 'externalDoi,externalIds'}, {'x-api-key': k} if k else None)
        if d: return ((d.get('externalIds') or {}).get('DOI') or '').lower()
    m = re.search(r'PMC\d+', url)
    if m:
        s, d = get('https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/', {'ids': m.group(0), 'format': 'json'})
        if d: return ((d.get('records') or [{}])[0].get('doi') or '').lower()
    return ''


def dataset_hits(doi):
    out = []
    s, d = get('https://api.datacite.org/dois', {'query': f'relatedIdentifiers.relatedIdentifier:"{doi}"', 'resource-type-id': 'dataset', 'page[size]': 10})
    for x in (d or {}).get('data', []):
        a = x['attributes']; rel = [r.get('relationType') for r in a.get('relatedIdentifiers') or [] if (r.get('relatedIdentifier') or '').lower() == doi]
        out.append({'found_by': 'DataCite: dataset names this paper', 'doi': x['id'], 'url': a.get('url'), 'title': ((a.get('titles') or [{}])[0].get('title') or '')[:120], 'publisher': a.get('publisher'), 'relation': rel})
    s, d = get(f'https://api.datacite.org/dois/{quote(doi, safe="/")}')   # the paper itself may be a DataCite DOI (arXiv, Zenodo, OSF)
    for r in ((d or {}).get('data', {}).get('attributes', {}).get('relatedIdentifiers') or []):
        if r.get('resourceTypeGeneral') == 'Dataset' or (r.get('relationType') in ('IsSupplementedBy', 'IsSupplementTo', 'References') and re.search(r'zenodo|figshare|dryad|osf|dataverse|huggingface|kaggle', r.get('relatedIdentifier') or '', re.I)):
            out.append({'found_by': 'DataCite: paper record lists it', 'doi': r.get('relatedIdentifier') if r.get('relatedIdentifierType') == 'DOI' else '', 'url': r.get('relatedIdentifier') if r.get('relatedIdentifierType') == 'URL' else '', 'title': '', 'publisher': '', 'relation': [r.get('relationType')]})
    s, d = get(f'https://api.crossref.org/works/{quote(doi, safe="/")}')
    rel = ((d or {}).get('message') or {}).get('relation') or {}
    for k in ('is-supplemented-by', 'has-dataset', 'references', 'is-referenced-by'):
        for r in rel.get(k, []):
            if k in ('is-supplemented-by', 'has-dataset') or re.search(r'zenodo|figshare|dryad|osf\.io|dataverse|huggingface|kaggle|mendeley', r.get('id') or '', re.I):
                out.append({'found_by': f'Crossref relation: {k}', 'doi': r['id'] if r.get('id-type') == 'doi' else '', 'url': r['id'] if r.get('id-type') != 'doi' else '', 'title': '', 'publisher': '', 'relation': [k]})
    seen, uniq = set(), []
    for h in out:
        key = (h['doi'] or h['url'] or '').lower()
        if key and key not in seen: seen.add(key); uniq.append(h)
    return uniq


REPO = r'(?:zenodo\.org|figshare\.com|datadryad\.org|osf\.io|dataverse|huggingface\.co/datasets|kaggle\.com/datasets|github\.com|10\.5281/zenodo|10\.6084/m9\.figshare|10\.5061/dryad|10\.17605/osf\.io|10\.7910/dvn)'


def eupmc(doi):
    """Europe PMC: its data flags and, for open full texts, the data availability section (statement text and repository links)."""
    import xml.etree.ElementTree as ET
    s, d = get('https://www.ebi.ac.uk/europepmc/webservices/rest/search', {'query': f'DOI:"{doi}"', 'format': 'json', 'resultType': 'core'})
    r = ((d or {}).get('resultList') or {}).get('result') or []
    if not r: return {}
    r = r[0]; out = {'pmcid': r.get('pmcid'), 'epmc_has_data': r.get('hasData'), 'epmc_has_suppl': r.get('hasSuppl'), 'epmc_db_xrefs': r.get('hasDbCrossReferences'), 'epmc_open_access': r.get('isOpenAccess')}
    if r.get('pmcid') and r.get('isOpenAccess') == 'Y':
        x = _http.fetch('GET', f"https://www.ebi.ac.uk/europepmc/webservices/rest/{r['pmcid']}/fullTextXML", retries=2)
        if x['status'] == 200:
            try: root = ET.fromstring(x['text'])
            except ET.ParseError: return out
            stm = []
            for sec in root.iter():
                if sec.tag in ('sec', 'notes', 'fn') or sec.tag.endswith('back'):
                    ttl = ''.join((sec.find('title').itertext() if sec.find('title') is not None else [])) if sec.tag != 'back' else ''
                    if re.search(r'data (?:and code )?availab|availab\w* of (?:data|supporting)|data sharing|code availab|open (?:science|data)', ttl, re.I) or sec.get('sec-type') in ('data-availability', 'supplementary-material'): stm.append(' '.join(''.join(sec.itertext()).split()))
            for sec in root.iter('notes'):
                if sec.get('notes-type') in ('data-availability',) : stm.append(' '.join(''.join(sec.itertext()).split()))
            txt = ' || '.join(dict.fromkeys(stm))[:1500]
            out['data_availability_text'] = txt; out['data_availability_urls'] = list(dict.fromkeys(w.strip('.,;:()[]<>"\'') for w in (re.split(r'[)\]]', x)[0] for x in re.split(r'\s+', txt)) if re.search(REPO, w, re.I)))[:6]
    return out


def lookup_one(row):
    doi_in, url = row; doi = resolve(doi_in, url); res = {'doi_input': doi_in, 'url_input': url, 'doi': doi}
    if not doi: return {**res, 'error': 'no DOI could be resolved'}
    s, w = get(f'https://api.openalex.org/works/doi:{quote(doi, safe="/")}', {'select': 'title,open_access,best_oa_location'})
    if w: res.update(title=w.get('title'), oa_status=(w.get('open_access') or {}).get('oa_status'), oa_url=(w.get('open_access') or {}).get('oa_url'), oa_pdf=(w.get('best_oa_location') or {}).get('pdf_url'))
    em = env('UNPAYWALL_EMAIL')
    if em:
        s, u = get(f'https://api.unpaywall.org/v2/{quote(doi, safe="/")}', {'email': em})
        if u and u.get('is_oa') is not None: res.update(unpaywall_oa=u['is_oa'], unpaywall_status=u.get('oa_status'), unpaywall_pdf=(u.get('best_oa_location') or {}).get('url_for_pdf'), unpaywall_license=(u.get('best_oa_location') or {}).get('license'))
        else: res['unpaywall_http'] = s
    res['datasets'] = dataset_hits(doi); res.update(eupmc(doi))
    for u in res.get('data_availability_urls', []): res['datasets'].append({'found_by': 'Europe PMC full text: data availability section', 'doi': '', 'url': u.rstrip('.'), 'title': '', 'publisher': '', 'relation': []})
    return res


def fair_one(h):
    target = ('https://doi.org/' + h['doi']) if h['doi'] else (('https://doi.org/' + h['url']) if h['url'].startswith('10.') else h['url'])
    try: dc = data_checker.check(target)
    except Exception as e: dc = {'error': str(e)[:200]}
    try: fc = fair_checker.check(target)
    except Exception as e: fc = {'assessed': False, 'error': str(e)[:200]}
    return {'target': target, 'paper_doi': h['paper_doi'], 'found_by': h['found_by'], 'repository_check': dc, 'fair_checker': fc}


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'lookup':
        rows = json.load(open(D / 'yes_rows.json')); print(len(rows), 'papers', flush=True)
        with ThreadPoolExecutor(4) as ex: res = list(ex.map(lookup_one, rows))
        json.dump(res, open(D / 'lookup.json', 'w'), ensure_ascii=False, indent=1)
        n = len(res); r = lambda f: sum(1 for x in res if f(x))
        print('DOI resolved', r(lambda x: x['doi']), '| open access (OpenAlex)', r(lambda x: x.get('oa_status') not in (None, 'closed')), '| open access (Unpaywall)', r(lambda x: x.get('unpaywall_oa')), '| with a linked dataset', r(lambda x: x.get('datasets')), 'of', n)
    else:
        res = json.load(open(D / 'lookup.json')); hs = []
        for x in res:
            for h in x.get('datasets', []): hs.append({**h, 'paper_doi': x['doi']})
        print(len(hs), 'datasets', flush=True); print('F-UJI:', json.dumps(fair_checker.fuji_probe()), flush=True)
        with ThreadPoolExecutor(2) as ex: out = list(ex.map(fair_one, hs))
        json.dump(out, open(D / 'fair.json', 'w'), ensure_ascii=False, indent=1)
        with open(D / 'summary.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['paper DOI', 'dataset', 'found by', 'repository', 'persistent identifier', 'FAIR-Checker assessed', 'F', 'A', 'I', 'R'])
            for o in out:
                g = (o['fair_checker'].get('groups') or {}); sc = lambda k: (f"{g[k]['score']}/{g[k]['max']}" if g.get(k) and g[k]['score'] is not None else '')
                pi = (o['repository_check'].get('persistent_identifier') or {}); w.writerow([o['paper_doi'], o['target'], o['found_by'], o['repository_check'].get('host_kind'), pi.get('is_persistent') if isinstance(pi, dict) else pi, o['fair_checker'].get('assessed'), sc('F'), sc('A'), sc('I'), sc('R')])
        print('done', len(out))
