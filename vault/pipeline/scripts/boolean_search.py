#!/usr/bin/env python3
"""Boolean database searches for the living review (JP, 2026-12-01). Runs without a Claude session.

  python3 boolean_search.py run [--sources pubmed,epmc,acl,openalex[,arxiv]] [--full] [--max N]     (default sources: pubmed, epmc, acl, openalex; arxiv only when named)
        For each source: count the hits of the whole search (from the start date in config/boolean_searches.json to today; English only for PubMed; Europe PMC has no language filter since 2026-12-01 because preprint records carry no language field and the filter dropped every preprint), fetch the records (the first run fetches all; later runs fetch what is new since the
        last run minus 28 days; 14 before 2026-12-05), drop duplicates (same DOI, same title, or a title that matches by 92% or more; against every earlier source, including Elicit and Undermind), queue the new
        records for the screen (python3 daily_candidates.py screen-pending --max N does the screening through screen_core.screen, in resumable chunks: Perplexity Decider 1.3 decides, relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry ERROR; Sonnet 5.5 is consulted in its own columns; the embedding vote is retired). One line per source goes to the search log.
  python3 boolean_search.py counts          only the hit counts of every source (cheap)
  python3 boolean_search.py strings         print the search string of every source
  python3 boolean_search.py status          the search log so far
  python3 boolean_search.py sample [--per-source 40]   a tab of random queued records of each source for you to label yes or no; it computes the precision of each search with a 95% interval

Strings: config/boolean_searches.json (term lists; each source builds its own syntax). Keys (optional): .env file with NCBI_API_KEY, OPENALEX_API_KEY (the sources work without them but slower or limited).
Every record of every source goes through the same dedup and screen as the Elicit and Undermind records (daily_candidates.ingest, then screen-pending: screen_core.screen)."""
import contextlib, gzip, io, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import daily_candidates as DC, fetch_pdfs as FP, config as C
CFG = json.loads((C.CFG / 'boolean_searches.json').read_text(encoding='utf-8'))
CACHE = Path.home() / '.cache/lives-bench/boolean'; ORDER = ['pubmed', 'epmc', 'acl', 'openalex']   # arXiv is no longer a weekly source (JP, 2026-12-04): the one-time local snapshot is done and the weekly OpenAlex ingest covers arXiv; the arXiv code and `--sources arxiv` stay
LABEL = {'pubmed': 'PubMed', 'epmc': 'Europe PMC', 'acl': 'ACL Anthology', 'arxiv': 'arXiv', 'openalex': 'OpenAlex'}


def http(url, data=None, headers=None, tries=4, timeout=120, binary=False):
    h = {'User-Agent': 'LIVES-review-search/1.0 (research use)', **(headers or {})}; last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=(urllib.parse.urlencode(data).encode() if isinstance(data, dict) else data), headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r: b = r.read()
            return b if binary else b.decode('utf-8', 'ignore')
        except Exception as e:
            last = e; time.sleep(5 * (k + 1))
    raise RuntimeError(f'{url[:80]}: {last}')


def expand(t):
    """Explicit word forms (for databases without wildcard support inside phrases)."""
    if t in CFG['wildcards']: return CFG['wildcards'][t]
    if t.endswith('*'): s = t[:-1]; return [s, s + 's'] if ' ' in s else [s]
    return [t]


def q(t): return f'"{t}"' if re.search(r'[\s\-]', t) else t


# ------------------------------------------------------------------ search strings
def s_pubmed():
    f = lambda L: ' OR '.join(f'{q(t)}[tiab]' for t in L)
    return f"({f(CFG['c1'])} OR " + ' OR '.join(f'"{m}"[Mesh]' for m in CFG['mesh1']) + f") AND ({f(CFG['c2'])} OR " + ' OR '.join(f'"{m}"[Mesh]' for m in CFG['mesh2']) + f") AND ({f(CFG['c4'])}) AND english[la]"


def s_epmc(start, end):
    ex = lambda L: ' OR '.join(q(x) for t in L for x in expand(t))
    return (f"(TITLE_ABS:({ex(CFG['c1'])}) OR " + ' OR '.join(f'(MESH:"{m}")' for m in CFG['mesh1']) + f") AND (TITLE_ABS:({ex(CFG['c2'])}) OR " + ' OR '.join(f'(MESH:"{m}")' for m in CFG['mesh2']) +
            f") AND TITLE_ABS:({ex(CFG['c4'])}) AND FIRST_PDATE:[{start} TO {end}]")


def s_arxiv(start, end):
    f = lambda L: ' OR '.join(f'all:{q(t)}' for t in L); cats = ' OR '.join(f'cat:{c}' for c in CFG['arxiv_categories'])
    return f"({f(CFG['c1'])}) AND ({f(CFG['c2'])}) AND ({f(CFG['c4'])}) AND ({cats}) AND submittedDate:[{start.replace('-', '')}0000 TO {end.replace('-', '')}2359]"


def s_openalex(start, end):
    ex = lambda L: ' OR '.join(q(x) for t in L for x in expand(t))
    c2 = [t for t in CFG['c2'] if t not in CFG['openalex_drop_c2']]
    return f"title_and_abstract.search:({ex(CFG['c1'])}) AND ({ex(c2)}) AND ({ex(CFG['c4'])}),from_publication_date:{start},to_publication_date:{end},language:en,primary_location.source.id:!S4306400562"   # JP, 2026-12-15: Zenodo (OpenAlex source S4306400562) is left out; the weekly Zenodo route in preprint_weekly.py searches it directly


# ------------------------------------------------------------------ fetchers: return (total hits of the whole search, records)
def rec(**k): return {'title': '', 'abstract': '', 'doi': '', 'authors': '', 'year': '', 'venue': '', 'urls': '', 'elicitId': '', **k}


def f_pubmed(start, end, since, maxn):
    key = os.environ.get('NCBI_API_KEY'); base = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'; term = s_pubmed()
    def es(extra):
        d = {'db': 'pubmed', 'term': term, 'usehistory': 'y', 'retmax': 0, **extra}
        if key: d['api_key'] = key
        x = ET.fromstring(http(base + 'esearch.fcgi', d)); return int(x.findtext('Count')), x.findtext('WebEnv'), x.findtext('QueryKey')
    total = es({'datetype': 'pdat', 'mindate': start.replace('-', '/'), 'maxdate': end.replace('-', '/')})[0]
    n, env, qk = es({'datetype': 'edat', 'mindate': (since or start).replace('-', '/'), 'maxdate': end.replace('-', '/')}) if since else es({'datetype': 'pdat', 'mindate': start.replace('-', '/'), 'maxdate': end.replace('-', '/')})
    out = []
    for st in range(0, min(n, maxn), 500):
        d = {'db': 'pubmed', 'query_key': qk, 'WebEnv': env, 'retstart': st, 'retmax': 500, 'retmode': 'xml'}
        if key: d['api_key'] = key
        root = ET.fromstring(http(base + 'efetch.fcgi', d))
        for a in root.findall('.//PubmedArticle'):
            art = a.find('MedlineCitation/Article'); ti = ''.join(art.find('ArticleTitle').itertext()) if art.find('ArticleTitle') is not None else ''
            ab = ' '.join(''.join(x.itertext()) for x in art.findall('Abstract/AbstractText')); doi = ''
            for i in a.findall('PubmedData/ArticleIdList/ArticleId'):
                if i.get('IdType') == 'doi': doi = i.text or ''
            au = ', '.join((x.findtext('ForeName') or x.findtext('Initials') or '') + ' ' + (x.findtext('LastName') or '') for x in art.findall('AuthorList/Author') if x.findtext('LastName'))
            yr = art.findtext('Journal/JournalIssue/PubDate/Year') or (art.findtext('ArticleDate/Year') or (re.search(r'(20\d\d)', art.findtext('Journal/JournalIssue/PubDate/MedlineDate') or '') or [None, ''])[1])
            out.append(rec(title=ti, abstract=ab, doi=doi, authors=au.strip(), year=yr, venue=art.findtext('Journal/Title') or '', urls=f"https://pubmed.ncbi.nlm.nih.gov/{a.findtext('MedlineCitation/PMID')}/", elicitId='PMID:' + (a.findtext('MedlineCitation/PMID') or '')))
        time.sleep(0.4 if key else 0.5)
    return total, out


def f_epmc(start, end, since, maxn):
    u = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
    def go(a, b, cur, n):
        return json.loads(http(u + '?' + urllib.parse.urlencode({'query': s_epmc(a, b), 'format': 'json', 'resultType': 'core', 'pageSize': n, 'cursorMark': cur})))
    total = go(start, end, '*', 1)['hitCount']; a = since or start; out = []; cur = '*'
    while len(out) < maxn:
        d = go(a, end, cur, 1000)
        for r in d['resultList']['result']:
            out.append(rec(title=(r.get('title') or '').strip(), abstract=re.sub(r'<[^>]+>', '', r.get('abstractText') or ''), doi=r.get('doi') or '', authors=r.get('authorString') or '', year=r.get('pubYear') or '',
                           venue=r.get('journalTitle') or '', urls=f"https://europepmc.org/article/{r.get('source')}/{r.get('id')}", elicitId=f"{r.get('source')}:{r.get('id')}"))
        nxt = d.get('nextCursorMark')
        if not nxt or nxt == cur or not d['resultList']['result']: break
        cur = nxt; time.sleep(0.4)
    return total, out


def f_arxiv(start, end, since, maxn):
    ns = {'a': 'http://www.w3.org/2005/Atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/', 'x': 'http://arxiv.org/schemas/atom'}
    def go(a, st, n):
        time.sleep(3.1); u = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': s_arxiv(a, end), 'start': st, 'max_results': n, 'sortBy': 'submittedDate', 'sortOrder': 'descending'})
        return ET.fromstring(http(u, tries=3))
    total = int(go(start, 0, 1).find('o:totalResults', ns).text); a = since or start; out = []; st = 0 if since else RESUME.get('arxiv', 0)
    while st < maxn:
        if time.time() > DEAD.get('arxiv', 1e18): NOTE['arxiv'] = f'partial: time budget used up at offset {st}; continues next run'; RESUME['arxiv'] = st; return total, out
        try: root = go(a, st, 25)
        except Exception as e: NOTE['arxiv'] = f'partial: stopped at offset {st} ({str(e)[-40:]}); continues next run'; RESUME['arxiv'] = st; return total, out
        es = root.findall('a:entry', ns)
        for e in es:
            doi = e.findtext('x:doi', default='', namespaces=ns); aid = e.findtext('a:id', namespaces=ns).split('/abs/')[-1]
            out.append(rec(title=' '.join((e.findtext('a:title', namespaces=ns) or '').split()), abstract=' '.join((e.findtext('a:summary', namespaces=ns) or '').split()), doi=doi or f"10.48550/arxiv.{re.sub(r'v\d+$', '', aid)}",
                           authors=', '.join(x.findtext('a:name', namespaces=ns) for x in e.findall('a:author', ns)), year=(e.findtext('a:published', namespaces=ns) or '')[:4], venue='arXiv', urls=f'https://arxiv.org/abs/{aid}', elicitId='arXiv:' + aid))
        st += 25
        if len(es) < 25: break
    RESUME.pop('arxiv', None)
    return total, out


def f_acl(start, end, since, maxn):
    CACHE.mkdir(parents=True, exist_ok=True); f = CACHE / 'acl-anthology+abstracts.bib'
    if not f.exists() or time.time() - f.stat().st_mtime > 6 * 86400:
        f.write_bytes(gzip.decompress(http('https://aclanthology.org/anthology+abstracts.bib.gz', binary=True, timeout=300)))
    txt = f.read_text(encoding='utf-8', errors='ignore'); out = []
    def fld(e, n):
        m = re.search(r'\n\s*' + n + r'\s*=\s*"(.*?)"\s*,?\n', e, re.S); return re.sub(r'\s+', ' ', m.group(1)) if m else ''
    clean = lambda s: re.sub(r'[{}\\]', '', s)
    import importlib.util
    def rx(t):
        toks = [x for x in re.split(r'[\s\-]+', t.lower()) if x]; core = r'[\s\-]*'.join(re.escape(x).replace(r'\*', r'\w*') for x in toks)
        return re.compile(r'(?<![a-z0-9])' + core + ('' if t.endswith('*') else r'(?![a-z0-9])'))
    G = [[rx(t) for t in CFG[k]] for k in ('c1', 'c2', 'c4')]
    for e in re.split(r'\n(?=@)', txt):
        if not e.startswith(('@inproceedings', '@article')): continue
        y = fld(e, 'year')
        if not y.isdigit() or int(y) < int(start[:4]): continue
        ti, ab = clean(fld(e, 'title')), clean(fld(e, 'abstract')); low = (ti + ' ' + ab).lower()
        if all(any(r.search(low) for r in g) for g in G):
            out.append(rec(title=ti, abstract=ab, doi=fld(e, 'doi').lower(), authors=clean(fld(e, 'author')).replace(' and ', ', '), year=y, venue=clean(fld(e, 'booktitle') or fld(e, 'journal')), urls=fld(e, 'url'), elicitId='ACL:' + fld(e, 'url').rsplit('/', 2)[-2]))
    return len(out), out


def f_openalex(start, end, since, maxn):
    key = os.environ.get('OPENALEX_API_KEY'); base = 'https://api.openalex.org/works'; filt = s_openalex(since or start, end); full = s_openalex(start, end)
    def go(flt, cur, n, sel):
        p = {'filter': flt, 'per-page': n, 'cursor': cur, 'select': sel}
        if key: p['api_key'] = key
        return json.loads(http(base + '?' + urllib.parse.urlencode(p), tries=3))
    total = go(full, '*', 1, 'id')['meta']['count']; out = []; cur = '*'
    def ab(ii):
        if not ii: return ''
        pos = {p: k for k, v in ii.items() for p in v}; return ' '.join(pos[i] for i in sorted(pos))
    while len(out) < maxn:
        d = go(filt, cur, 200, 'id,doi,title,publication_year,abstract_inverted_index,authorships,primary_location')
        for w in d['results']:
            pl = (w.get('primary_location') or {}).get('source') or {}; doi = (w.get('doi') or '').replace('https://doi.org/', '')
            out.append(rec(title=(w.get('title') or '').strip(), abstract=ab(w.get('abstract_inverted_index')), doi=doi, authors=', '.join(((a.get('author') or {}).get('display_name') or '') for a in (w.get('authorships') or [])[:12]),
                           year=str(w.get('publication_year') or ''), venue=pl.get('display_name') or '', urls=(f'https://doi.org/{doi}' if doi else w.get('id')), elicitId=w.get('id', '').rsplit('/', 1)[-1]))
        cur = d['meta'].get('next_cursor')
        if not cur or not d['results']: break
        time.sleep(0.3)
    return total, out


RESUME = {}; NOTE = {}; DEAD = {}   # offsets to resume from, notes for the log, and the time budget (seconds since epoch) per source
BUDGET = 900


FETCH = {'pubmed': f_pubmed, 'epmc': f_epmc, 'acl': f_acl, 'arxiv': f_arxiv, 'openalex': f_openalex}


# ------------------------------------------------------------------ run
def run(sources, full=False, maxn=10 ** 9):
    """Fetches all sources at the same time (each with its own time budget, so one slow or failing source never holds up the others), then deduplicates and queues them one after the other."""
    from concurrent.futures import ThreadPoolExecutor
    FP.load_env(); st = DC.load_state(); end = date.today().strftime('%Y-%m-%d'); start = CFG['start_date']; B = st.setdefault('boolean', {'last_run': {}, 'log': []}); RESUME.update(B.get('resume', {})); rows_log = []
    plan = {}
    for s in sources:
        last = B['last_run'].get(s); plan[s] = None if (full or not last or s == 'acl') else (datetime.strptime(last, '%Y-%m-%d') - timedelta(days=28)).strftime('%Y-%m-%d')
        DEAD[s] = time.time() + BUDGET
    def job(s):
        t0 = time.time()
        for attempt in (1, 2, 3):   # JP 2026-12-08: a source that fails with any error is tried again, at most 3 attempts in all (waits 60 s, then 120 s)
            DEAD[s] = time.time() + BUDGET
            try: total, recs = FETCH[s](start, end, plan[s], maxn); err = ''; break
            except Exception as e:
                total, recs, err = '', [], f'failed after {attempt} attempt{"s" if attempt > 1 else ""}: {str(e)[:120]}'
                print(f'{LABEL[s]} attempt {attempt} failed: {str(e)[:120]}', flush=True)
                if attempt < 3: time.sleep(60 * attempt)
        return s, total, recs, err, time.time() - t0
    with ThreadPoolExecutor(max_workers=len(sources)) as ex: results = list(ex.map(job, sources))
    for s, total, recs, err, secs in results:
        note = err or NOTE.get(s, ''); since = plan[s]
        if recs and maxn < 10 ** 9: note = f'limited to the first {maxn}'
        noabs = sum(1 for r in recs if not r['abstract'])
        if full: S_ = DC.load_state()['seen']; print(f'{LABEL[s]} full re-run: {sum(1 for r in recs if not any(k in S_ for k in DC.keys_of(r)))} unseen of {len(recs)} fetched (by DOI or title), counted before queuing', flush=True)
        agg = {'in_result': 0, 'already_seen': 0, 'new': 0, 'include': 0, 'maybe': 0, 'exclude': 0}
        for i in range(0, len(recs), 3000):
            tmp = CACHE / f'{s}_{i}.json'; CACHE.mkdir(parents=True, exist_ok=True); tmp.write_text(json.dumps({'papers': recs[i:i + 3000]}), encoding='utf-8')
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): DC.ingest(str(tmp), f'boolean {CFG["version"]}', s, defer=True)
            o = json.loads([l for l in buf.getvalue().splitlines() if l.startswith('{')][-1]); [agg.__setitem__(k, agg[k] + o.get(k, 0)) for k in agg]; tmp.unlink()
        if not err: B['last_run'][s] = end if not note.startswith('partial') else B['last_run'].get(s)
        row = [end, LABEL[s], f"Boolean {CFG['version']}", f'{start} to {end}' + (f' (new since {since})' if since else ''), total, len(recs), noabs, agg['already_seen'], agg['new'], agg['include'], agg['maybe'], agg['exclude'], note]
        rows_log.append(row); B['log'].append(row)
        print(f'{LABEL[s]}: hits {total}, fetched {len(recs)}, duplicates {agg["already_seen"]}, new {agg["new"]} {note} [{secs:.0f}s]', flush=True)
    with DC.locked():
        st2 = DC.load_state(); B2 = st2.get('boolean', {'last_run': {}, 'log': []}); B2['last_run'].update(B['last_run']); B2['log'] = B2.get('log', []) + rows_log; B2['resume'] = dict(RESUME); B2['last_full'] = end if (full and set(sources) == set(ORDER)) else B2.get('last_full'); st2['boolean'] = B2; DC.save_state(st2)
    return rows_log


def s_semanticscholar():
    """Semantic Scholar bulk search syntax (from memory, untested): + = AND, | = OR, quotes = phrase, * = suffix wildcard; add the parameters year=2020- and fields=title,abstract,externalIds,year,venue,authors."""
    f = lambda L: '(' + ' | '.join(q(t) for t in L) + ')'
    return f"{f(CFG['c1'])} + {f(CFG['c2'])} + {f(CFG['c4'])}"


def s_osf():
    """OSF Preprints (PsyArXiv, MetaArXiv, SocArXiv and others) search box (untested): plain Boolean text with quoted phrases; restrict Provider to PsyArXiv or MetaArXiv and the date to 2020-01-01 onward in the filters."""
    ex = lambda L: ' OR '.join(q(x) for t in L for x in expand(t))
    return f"({ex(CFG['c1'])}) AND ({ex(CFG['c2'])}) AND ({ex(CFG['c4'])})"


def sample(per_source=40, title=None):
    """Random sample of the queued (deduplicated) records of each source, as a tab to label yes or no: gives the precision of each search with a 95% interval (Wilson), before or after the screen."""
    import random
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.worksheet.datavalidation import DataValidation
    pf = DC.DIR / 'pending.jsonl'; rows = []
    if pf.exists(): rows += [json.loads(l) for l in pf.read_text(encoding='utf-8').splitlines() if l.strip()]
    by = {}
    for x in rows: by.setdefault(x['src'], []).append(x['paper'])
    rnd = random.Random(20261201); title = title or f'Precision sample {date.today():%Y-%m-%d}'; wb = Workbook(); ws = wb.active; ws.title = title
    head = ['Source', 'Title', 'Year', 'DOI', 'URL', 'Abstract', 'JP: relevant? (yes/no)']; ws.append(head); n = 0
    for k, h in enumerate(head, 1):
        c = ws.cell(1, k); c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
        if k == 7: c.fill = PatternFill('solid', fgColor='FFF2CC'); c.comment = Comment('YOUR LABEL (Human Expert): is this paper relevant to the review (yes) or not (no)? Judge it as if you were screening it for inclusion. Leave blank when unsure; blanks are not counted.', 'search')
    for src in ORDER:
        ps = by.get(src, []); take = rnd.sample(ps, min(per_source, len(ps)))
        for p in take: ws.append([LABEL[src], p['title'], p.get('year'), p.get('doi'), p.get('urls'), p.get('abstract') or '', '']); n += 1
    dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'G2:G{n + 1}')
    for k, w in enumerate([14, 60, 7, 24, 34, 90, 14], 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = w
    ws.freeze_panes = 'A2'; hd = ['Source', 'Labeled', 'Relevant (yes)', 'Precision', 'Lower 95%', 'Upper 95%']
    for k, h in enumerate(hd): c = ws.cell(1, 9 + k, h); c.font = Font(bold=True)
    notes = ['Search source of the sampled records.', 'Number of sampled records you labeled yes or no.', 'Number labeled yes.', 'Yes divided by labeled: the share of the search results (after deduplication) that are relevant. A precision estimate for the search, not for the screen.', 'Lower end of the 95% Wilson interval.', 'Upper end of the 95% Wilson interval.']
    for k, t in enumerate(notes): ws.cell(1, 9 + k).comment = Comment(t, 'search')
    for i, src in enumerate(ORDER + ['All'], 2):
        r = i; cond = f'$A$2:$A${n + 1},"{LABEL[src]}",' if src != 'All' else ''
        ws.cell(r, 9, LABEL.get(src, 'All sources')); ws.cell(r, 10, f'=COUNTIFS({cond}$G$2:$G${n + 1},"yes")+COUNTIFS({cond}$G$2:$G${n + 1},"no")'); ws.cell(r, 11, f'=COUNTIFS({cond}$G$2:$G${n + 1},"yes")')
        ws.cell(r, 12, f'=IF(J{r}=0,"",K{r}/J{r})')
        ws.cell(r, 13, f'=IF(J{r}=0,"",(L{r}+1.96^2/(2*J{r})-1.96*SQRT(L{r}*(1-L{r})/J{r}+1.96^2/(4*J{r}^2)))/(1+1.96^2/J{r}))')
        ws.cell(r, 14, f'=IF(J{r}=0,"",(L{r}+1.96^2/(2*J{r})+1.96*SQRT(L{r}*(1-L{r})/J{r}+1.96^2/(4*J{r}^2)))/(1+1.96^2/J{r}))')
    for col in 'LMN':
        for r in range(2, 8): ws[f'{col}{r}'].number_format = '0.0%'
    out = DC.DIR / f'precision_sample_{date.today():%Y%m%d}.xlsx'; wb.save(out)
    import hashlib; print(json.dumps({'xlsx': str(out), 'sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'tab_title': title, 'rows': n, 'per_source': {LABEL[k]: min(per_source, len(by.get(k, []))) for k in ORDER}}))


def main(a):
    if not a or a[0] not in ('run', 'counts', 'strings', 'status', 'sample'): print(__doc__); return
    opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d); src = opt('--sources', ','.join(ORDER)).split(',')
    if a[0] == 'strings':
        e = date.today().strftime('%Y-%m-%d'); s0 = CFG['start_date']
        for k, v in (('PubMed', s_pubmed()), ('Europe PMC', s_epmc(s0, e)), ('arXiv', s_arxiv(s0, e)), ('OpenAlex', s_openalex(s0, e)), ('Semantic Scholar (bulk search; manual, untested)', s_semanticscholar()), ('OSF Preprints: PsyArXiv, MetaArXiv (manual, untested)', s_osf())): print(f'## {k}\n{v}\n')
    elif a[0] == 'counts':
        FP.load_env(); e = date.today().strftime('%Y-%m-%d')
        for s in src:
            try: print(LABEL[s], FETCH[s](CFG['start_date'], e, None, 0)[0])
            except Exception as ex: print(LABEL[s], 'failed', str(ex)[:100])
    elif a[0] == 'sample': sample(int(opt('--per-source', 40)), opt('--title'))
    elif a[0] == 'run': run(src, '--full' in a, int(opt('--max', 10 ** 9)))
    else:
        for r in DC.load_state().get('boolean', {}).get('log', []): print(r)


if __name__ == '__main__':
    main(sys.argv[1:])
