#!/usr/bin/env python3
"""PIRD-OT extraction from full-text PDFs, one batch (JP, 2026-12-04). Role `extract` (Gemini 4 Neon), batch API only, prompt prompts/pird-ot-v1.md.
  python3 pird_extract.py [PDF_OR_FOLDER ...] [--limit N]    dry run (the default): prints the planned requests and the cost; calls no API
  python3 pird_extract.py ... --submit                       uploads the PDFs, submits ONE batch, saves job.json (only after JP has approved)
  python3 pird_extract.py --fetch                            waits for the batch, runs the span check, writes pird-fulltext/<paper>.json and pird-fulltext.csv
With no PDF argument it reads the PDFs in sysrev/dgraph/source/pdfs/seed-papers and off-shoot-papers (JP picks the yes-labelled ones by passing PDFs or --limit).
Findings carry one value each for P, I, R, D, T, context and a list of metrics (outcome accuracy, consistency, time or cost; measure, value, unit, page); the paper block carries task_type. Span check: every span must be found in the PDF and every number's and every metric's digits must be on its cited PDF page.
The CSV has one row per finding: P, I, R, D, T in one column each, then metric1_outcome, metric1_measure, metric1_value, metric1_unit, metric1_page, metric1_problem, metric2_..., up to the largest number of metrics in any finding (written dynamically)."""
import csv, json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, config as C, llm_batch as L, pdf_pages as pp
import fitz
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parent)); from pdf_dirs import task_dirs, all_pdfs, find_pdf
MODEL = C.role_model(C.ROLES['extract']); PROMPT = C.VAULT / 'pipeline/prompts/pird-ot-v1.md'; OUT = cl.RUNS / 'pird-fulltext'
SRC = C.VAULT / 'sysrev/dgraph/source/pdfs'; EXPECT = C.PIPE['tokens']['expected_share_used']['picost']
slug = lambda p: re.sub(r'[^A-Za-z0-9]+', '-', Path(p).stem).strip('-')[:48] or 'paper'

def pdfs(args):
    paths = [Path(a).expanduser() for a in args] or [d for r in (SRC / 'seed-papers', SRC / 'off-shoot-papers', SRC / 'off-shoot-papers/open-data', SRC / 'off-shoot-papers/closed-data') for d in task_dirs(r)]
    return [f for p in paths for f in ([p] if p.is_file() else sorted(p.glob('*.pdf')))]

def requests(files):
    sysm = PROMPT.read_text(encoding='utf-8'); mx = C.max_output(MODEL, batch=True)
    return [L.Req(slug(f), MODEL, "Pages: give every page as the PDF page (position in the file, first page = 1), never a printed page number.\nExtract the findings now.", sysm, str(f), 'high', mx) for f in files]

def plan(reqs):
    pi, po = L.PRICE[MODEL]; d = C.batch_discount(MODEL); tot = worst = 0
    for r in reqs:
        pages = fitz.open(r.pdf).page_count; tin = (len(r.system) + len(r.text)) / 3.5 + C.PIPE['tokens']['per_page_input']['google'] * pages
        e = (tin * pi + EXPECT * r.max_tokens * po) / 1e6 * d; w = (tin * pi + r.max_tokens * po) / 1e6 * d; tot += e; worst += w
        print(f'{r.id:50.50} {pages:3d} pages  input ~{tin:,.0f} tokens  max output {r.max_tokens:,}  expected ${e:.2f}  worst ${w:.2f}')
    plan.expected = tot; print(f'{len(reqs)} requests, ONE batch, model {MODEL} (batch API), prompt {PROMPT.name}; expected ${tot:.2f}, worst case ${worst:.2f} (cap_usd {C.PIPE["limits"]["cap_usd"]})')

def _on_page(pn, v, pg):
    """True when the digits of value v are on PDF page pg (or when the value is too short or the page is not given, so nothing can be checked)."""
    k = pp.norm(re.sub(r'[^\d.]', '', str(v)))
    return not (len(k) >= 2 and isinstance(pg, int) and 1 <= pg <= len(pn) and k not in pn[pg - 1])

def check(doc, f):
    """Span check: returns the problems of one finding (spans not in the PDF, numbers and metric values whose digits are not on the cited PDF page). Metric problems read 'metric N value ... not on PDF page ...'."""
    bad = [f'span not found: {s.get("text", "")[:60]}' for s in f.get('spans', []) if not pp.find_quote(doc, s.get('text', ''))['found']]; pn = pp._norms(doc)[0]
    for n in f.get('numbers', []):
        if not _on_page(pn, n.get('value', ''), n.get('pdf_page')): bad.append(f'number {n.get("value")} not on PDF page {n.get("pdf_page")}')
    for i, m in enumerate(f.get('metrics', []), 1):
        if not _on_page(pn, m.get('value', ''), m.get('pdf_page')): bad.append(f'metric {i} value {m.get("value")} not on PDF page {m.get("pdf_page")}')
    return bad

METRIC_KEYS = ('outcome', 'measure', 'value', 'unit', 'page')

def csv_row(rid, f, task_type):
    """One CSV row for a finding: P, I, R, D, T in one column each, then a column group per metric (metric1_outcome ... metric1_page, metric1_problem)."""
    row = {'paper': rid, 'id': f['id'], 'tier': f.get('tier'), **{k: f.get(k, '') for k in ('P', 'I', 'R', 'D', 'T', 'context')}, 'task_type': task_type, 'statement': f.get('statement'), 'span_problems': '; '.join(f.get('span_check', []))}
    for i, m in enumerate(f.get('metrics', []), 1):
        row.update({f'metric{i}_{k}': m.get('pdf_page' if k == 'page' else k, '') for k in METRIC_KEYS}); row[f'metric{i}_problem'] = '; '.join(p for p in f.get('span_check', []) if p.startswith(f'metric {i} '))
    return row

def csv_columns(rows):
    """Fixed columns first, then the metric column groups up to the largest number of metrics found in any row."""
    fixed = ['paper', 'id', 'tier', 'P', 'I', 'R', 'D', 'T', 'context', 'task_type', 'statement', 'span_problems']
    n = max((int(m.group(1)) for r in rows for k in r for m in [re.match(r'metric(\d+)_', k)] if m), default=0)
    return fixed + [f'metric{i}_{k}' for i in range(1, n + 1) for k in METRIC_KEYS + ('problem',)]

def submit(reqs):
    ids = [r.id for r in reqs]
    if len(set(ids)) != len(ids): sys.exit('two PDFs give the same request id; rename one')
    if plan.expected > C.PIPE['limits']['cap_usd']: sys.exit(f'expected cost ${plan.expected:.2f} is over cap_usd; use --limit (or ask JP to raise the cap in config/pipeline.json)')
    L.FILE_API_MIN_MB = 0; L.upload_pdfs(reqs, {})   # every PDF goes through the Gemini File API: an inline batch must stay under 19 MB
    OUT.mkdir(parents=True, exist_ok=True); t0 = time.strftime('%Y-%m-%d %H:%M:%S'); job = L.submit_batch(reqs)
    job['started'] = t0; job['pdfs'] = {r.id: r.pdf for r in reqs}; (OUT / 'job.json').write_text(json.dumps(job), encoding='utf-8'); print('submitted', job['id'], len(reqs), t0)

def fetch():
    job = json.loads((OUT / 'job.json').read_text()); rows = []; tin = tout = bad = 0
    while L.poll_batch(job) == 'running': time.sleep(30)
    for rid, r in L.fetch_batch(job).items():
        try:
            if not r.ok: raise ValueError(r.err or r.finish)
            t = r.text; d = json.loads(t[t.index('{'):t.rindex('}') + 1]); doc = fitz.open(job['pdfs'][rid]); tin += r.tin; tout += r.tout
            for f in d['findings']: f['span_check'] = check(doc, f); rows.append(csv_row(rid, f, d['paper'].get('task_type', '')))
            (OUT / f'{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
        except Exception as e: bad += 1; print('failed', rid, e)
    if rows:
        with open(OUT / 'pird-fulltext.csv', 'w', newline='', encoding='utf-8') as fh: w = csv.DictWriter(fh, csv_columns(rows), restval=''); w.writeheader(); w.writerows(rows)
    print('papers failed', bad, 'findings', len(rows), 'with span problems', sum(1 for r in rows if r['span_problems']), 'cost USD', round(L.cost(MODEL, tin, tout, batch=True), 2), 'started', job['started'], 'finished', time.strftime('%Y-%m-%d %H:%M:%S'), '(batch-level times; the API gives none per paper)')

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fetch' in a: fetch()
    else:
        lim = int(a[a.index('--limit') + 1]) if '--limit' in a else 0; pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] != '--limit')]
        fl = pdfs(pos)[:lim or None]; rq = requests(fl); plan(rq)
        if '--submit' in a: submit(rq)
        else: print('DRY RUN: no API was called; add --submit after JP approves')
