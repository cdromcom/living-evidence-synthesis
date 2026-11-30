#!/usr/bin/env python3
"""Screens candidate papers (title and abstract) against seed papers with three local embedding models and a majority vote (JP, 2026-11-30). It runs before the first step of a run and tells JP which candidates look like the seed papers.

  python3 screen_papers.py DATASET [--candidates TAB] [--seeds TAB] [--vault-seeds] [--out DIR] [--pdfs FILE.pdf ...]

DATASET is a local .xlsx, .csv or .tsv file, or a link to one (a Google Sheets link works when the sheet is shared with 'anyone with the link'; otherwise download it as .xlsx first).
  candidates   the first tab (or --candidates TAB): one row per paper, with a title column and, if there is one, an abstract column (headers are found by name: title, abstract, year, doi, authors, url)
  seeds        a tab whose name has 'seed', 'example' or 'include' (or --seeds TAB); --vault-seeds uses the papers of the vault instead (the titles in the file names of sysrev/dgraph/source/pdfs, else the source pages)
Models (the three local embedding models of screen_all.py, JP's 2026-11-25 choice): EmbeddingGemma 2, harrier-oss-v1-0.6b and DNA-VL-STEER-2B. For every candidate each model gives the similarity to its nearest seed paper; a model votes 'similar'
when that is at or above its own threshold, the 10th percentile of the same figure for the seeds themselves (each seed against the other seeds). Decision: include when at least 2 of the 3 models vote similar (majority), maybe when 1 does, exclude when none does.
Candidates are ranked by the mean margin over the thresholds. The result is an .xlsx for JP to review: nothing is dropped, JP decides. The models have not been validated for this use: the ABOUT tab reports how many seed papers the rule gives back when each is left out (a check of sensitivity only, with no negative examples).
Embeddings are cached by text (the cache of screen_all.py), so a text embedded before is not embedded again. Embedding runs in the embedding environment (~/.cache/lives-bench/venv-embed); the rest needs numpy and openpyxl."""
import argparse, collections, csv, hashlib, io, json, os, re, subprocess, sys, tempfile, urllib.request
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))

M = Path.home() / '.cache/lives-bench/models'; W = Path.home() / '.cache/lives-bench/screening/all'; VENV_PY = Path.home() / '.cache/lives-bench/venv-embed/bin/python'
MODELS = [('EmbeddingGemma 2', 'embeddinggemma-2', None, 'float32', 32), ('harrier-oss-v1-0.6b', 'harrier-oss-v1-0.6b', 'sts_query', 'float32', 32), ('DNA-VL-STEER-2B', 'DNA-VL-STEER-2B', None, 'float16', 16)]
PCT = 10   # a model's threshold: the 10th percentile of the seeds' own nearest-other-seed similarity
COLS = {'title': ('title',), 'abstract': ('abstract', 'summary'), 'year': ('year', 'published'), 'doi': ('doi',), 'authors': ('author',), 'url': ('url', 'link')}


def text_of(title, abstract=''):
    return f"{title}. {abstract}".strip()[:2000]


def sha(t):
    return hashlib.sha1(t.encode()).hexdigest()[:20]


# ---------------------------------------------------------------- reading the dataset
def fetch(src):
    """A local path, or a downloaded copy of a link (a Google Sheets link becomes its .xlsx export)."""
    if not re.match(r'^https?://', src): return Path(src).expanduser()
    m = re.search(r'docs\.google\.com/spreadsheets/d/([\w-]+)', src); url = f'https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=xlsx' if m else src
    req = urllib.request.Request(url, headers={'User-Agent': 'lives-screening'})
    try: r = urllib.request.urlopen(req, timeout=60); data = r.read(); final = r.geturl()
    except Exception as e: raise SystemExit(f'could not download {src} ({type(e).__name__}); share the sheet with "anyone with the link" or download it as .xlsx and give the file path')
    if 'accounts.google.com' in final or data[:15].lower().startswith(b'<!doctype html') or data[:5].lower() == b'<html': raise SystemExit('the link returned a sign-in page, not a file; share the sheet with "anyone with the link" or download it as .xlsx and give the file path')
    suffix = '.xlsx' if m or url.lower().split('?')[0].endswith('.xlsx') else ('.tsv' if url.lower().split('?')[0].endswith('.tsv') else '.csv')
    f = Path(tempfile.mkdtemp()) / ('dataset' + suffix); f.write_bytes(data); return f


def read_tabs(path):
    """{tab name: list of row dicts}; a .csv or .tsv has one tab."""
    path = Path(path)
    if path.suffix.lower() in ('.xlsx', '.xlsm'):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True); out = {}
        for ws in wb.worksheets:
            rows = list(ws.iter_rows(values_only=True))
            if not rows: continue
            head = [str(h).strip() if h is not None else '' for h in rows[0]]; out[ws.title] = [dict(zip(head, ['' if v is None else v for v in r])) for r in rows[1:] if any(v not in (None, '') for v in r)]
        return out
    delim = '\t' if path.suffix.lower() == '.tsv' else ','
    csv.field_size_limit(10 ** 9)
    with open(path, encoding='utf-8-sig', newline='') as fh: return {path.stem: [dict(r) for r in csv.DictReader(fh, delimiter=delim)]}


def col(row_keys, kind):
    for k in row_keys:
        if any(w in k.lower() for w in COLS[kind]): return k
    return None


def papers_of(rows):
    """[{'title', 'abstract', 'year', 'doi', 'url', 'authors'}] from rows with a title column."""
    if not rows: return []
    keys = list(rows[0].keys()); c = {k: col(keys, k) for k in COLS}
    if not c['title']: raise SystemExit('no title column found (a header with the word "title" is needed); columns: ' + ', '.join(keys))
    out = []
    for r in rows:
        t = str(r.get(c['title'], '')).strip()
        if t: out.append({k: (str(r.get(v, '')).strip() if v else '') for k, v in c.items()})
    return out


def vault_seeds(vault):
    """The seed papers of the vault: the titles in the file names of sysrev/dgraph/source/pdfs ('Author - Year - Title.pdf'), else the titles of the source pages."""
    out = []; seen = set(); pdfs = vault / 'sysrev' / 'dgraph' / 'source' / 'pdfs'
    for p in sorted(pdfs.glob('*.pdf')) if pdfs.exists() else []:
        parts = p.stem.split(' - ', 2); title = (parts[2] if len(parts) == 3 else p.stem).strip()
        if 'supplement' in title.lower() or title.lower() in seen: continue
        seen.add(title.lower()); out.append({'title': title, 'abstract': '', 'year': '', 'doi': '', 'url': '', 'authors': parts[0] if len(parts) == 3 else ''})
    if out: return out
    for d in (vault / 'sysrev' / 'dgraph' / 'source', vault / 'source'):
        for p in sorted(d.glob('*.md')):
            m = re.search(r'^(?:displayTitle|title):\s*"?(.+?)"?\s*$', p.read_text(encoding='utf-8')[:12000], re.M); out.append({'title': m.group(1) if m else p.stem, 'abstract': '', 'year': '', 'doi': '', 'url': '', 'authors': ''})
    return out


def load(dataset, cand_tab=None, seed_tab=None, use_vault=False, vault=None):
    tabs = read_tabs(fetch(dataset)); names = list(tabs)
    seed_name = seed_tab or next((n for n in names if re.search(r'seed|example|include', n, re.I)), None)
    cand_name = cand_tab or next((n for n in names if n != seed_name), None)
    if cand_name is None: raise SystemExit('the dataset has no candidate tab (the first tab that is not the seed tab); tabs: ' + ', '.join(names))
    seeds = papers_of(tabs[seed_name]) if seed_name and not use_vault else []
    if use_vault or not seeds: seeds = vault_seeds(vault or Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2])); seed_name = 'vault source pages'
    return papers_of(tabs[cand_name]), seeds, cand_name, seed_name


# ---------------------------------------------------------------- embedding (runs under the embedding environment)
def embed_missing(texts):
    """Makes sure every text is in the cache of every model; runs the worker under the embedding environment when something is missing."""
    hs = {sha(t): t for t in texts}; need = {}
    for name, folder, *_ in MODELS:
        store = W / f'emb-{folder}.npz'; cache = np.load(store, allow_pickle=True)['cache'].item() if store.exists() else {}
        miss = [h for h in hs if h not in cache]
        if miss: need[folder] = [hs[h] for h in miss]
    if not need: return
    W.mkdir(parents=True, exist_ok=True); job = Path(tempfile.mkdtemp()) / 'texts.json'; job.write_text(json.dumps(need), encoding='utf-8')
    py = str(VENV_PY) if VENV_PY.exists() else sys.executable
    print(f'embedding {sum(len(v) for v in need.values())} text(s) with {len(need)} model(s) (the first run loads each model, a few minutes)', flush=True)
    r = subprocess.run([py, str(Path(__file__).resolve()), '_embed', str(job)])
    if r.returncode: raise SystemExit('the embedding worker failed; see the messages above')


def _worker(job):
    from sentence_transformers import SentenceTransformer
    import torch
    need = json.loads(Path(job).read_text(encoding='utf-8'))
    for name, folder, pn, dtype, bs in MODELS:
        texts = need.get(folder)
        if not texts: continue
        store = W / f'emb-{folder}.npz'; cache = dict(np.load(store, allow_pickle=True)['cache'].item()) if store.exists() else {}
        kw = {'model_kwargs': {'torch_dtype': getattr(torch, dtype)}} if dtype == 'float16' else {}
        m = SentenceTransformer(str(M / folder), **kw); m.max_seq_length = 512
        e = m.encode(texts, batch_size=bs, normalize_embeddings=True, prompt_name=pn) if pn else m.encode(texts, batch_size=bs, normalize_embeddings=True)
        for t, v in zip(texts, e): cache[sha(t)] = v.astype('float32')
        np.savez(store, cache=np.array(cache, dtype=object)); print(f'  {name}: {len(texts)} text(s) embedded', flush=True); del m


def vectors(texts):
    out = {}
    for name, folder, *_ in MODELS:
        c = np.load(W / f'emb-{folder}.npz', allow_pickle=True)['cache'].item(); out[name] = np.stack([c[sha(t)] for t in texts])
    return out


# ---------------------------------------------------------------- scoring
def thresholds(Es, n_seeds):
    """Per model: the PCT-th percentile of each seed's similarity to its nearest OTHER seed."""
    th = {}
    for name, E in Es.items():
        S = E[:n_seeds] @ E[:n_seeds].T; np.fill_diagonal(S, -1); th[name] = float(np.percentile(S.max(axis=1), PCT))
    return th


def score(cand_texts, seed_texts, th=None):
    """Per candidate: {'sims': {model: nearest-seed similarity}, 'nearest': {model: seed index}, 'votes': n similar, 'decision', 'score'}; also the thresholds used."""
    texts = list(seed_texts) + list(cand_texts); embed_missing(texts); Es = vectors(texts); ns = len(seed_texts); th = th or thresholds(Es, ns); out = []
    for i in range(len(cand_texts)):
        sims = {}; near = {}
        for name, E in Es.items(): s = E[ns + i] @ E[:ns].T; near[name] = int(s.argmax()); sims[name] = float(s.max())
        v = sum(sims[n] >= th[n] for n in sims); need = len(sims) // 2 + 1
        out.append({'sims': sims, 'nearest': near, 'votes': v, 'decision': 'include' if v >= need else ('maybe' if v >= 1 else 'exclude'), 'score': float(np.mean([sims[n] - th[n] for n in sims]))})
    return out, th, Es


def loo_sensitivity(seed_texts):
    """How many seeds the rule gives back when each seed is judged against the other seeds (thresholds from the other seeds only)."""
    texts = list(seed_texts); embed_missing(texts); Es = vectors(texts); n = len(texts); hit = 0
    for k in range(n):
        keep = [j for j in range(n) if j != k]; votes = 0
        for name, E in Es.items():
            S = E[keep] @ E[keep].T; np.fill_diagonal(S, -1); th = float(np.percentile(S.max(axis=1), PCT)); votes += float((E[k] @ E[keep].T).max()) >= th
        hit += votes >= len(Es) // 2 + 1
    return hit, n


# ---------------------------------------------------------------- the result file
def write_xlsx(out, cands, seeds, res, th, cand_name, seed_name, loo, source):
    from openpyxl import Workbook
    import sheet_style as SS
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'; names = [m[0] for m in MODELS]
    for r in [('Screening of candidate papers against seed papers', ''), ('Dataset', str(source)), ('Candidate tab', f'{cand_name} ({len(cands)} papers)'), ('Seed papers', f'{seed_name} ({len(seeds)} papers)'),
              ('Models', 'EmbeddingGemma 2, harrier-oss-v1-0.6b, DNA-VL-STEER-2B (local)'), ('Rule', 'Each model gives the similarity of a candidate to its nearest seed paper; it votes "similar" at or above its own threshold (10th percentile of the seeds\' similarity to their nearest other seed). include = 2 or 3 votes, maybe = 1 vote, exclude = 0.'),
              ('Thresholds', '; '.join(f'{n}: {th[n]:.3f}' for n in names)), ('Check on the seeds', f'{loo[0]} of {loo[1]} seed papers are given back by the majority rule when each is judged against the other seeds. This measures sensitivity only; there are no negative examples, so false includes are not measured.'),
              ('Counts', ', '.join(f'{k}: {v}' for k, v in collections.Counter(r['decision'] for r in res).items())), ('What to do', 'Read the Candidates tab from the top. Fill the yellow JP columns. Nothing is dropped by the script.')]: ab.append(list(r))
    ws = wb.create_sheet('Candidates (ranked)'); hdr = ['Rank', 'Decision', 'Votes (of 3)', 'Title', 'Year', 'Margin over thresholds'] + [f'{n} similarity' for n in names] + ['Nearest seed (majority model)', 'DOI', 'URL', 'JP: include? (yes/no)', 'JP: note']; ws.append(hdr)
    order = sorted(range(len(cands)), key=lambda i: -res[i]['score'])
    for rank, i in enumerate(order, 1):
        c, r = cands[i], res[i]; nm = collections.Counter(r['nearest'].values()).most_common(1)[0][0]
        ws.append([rank, r['decision'], r['votes'], c['title'], c['year'], round(r['score'], 3)] + [round(r['sims'][n], 3) for n in names] + [seeds[nm]['title'][:100], c['doi'], c['url'], '', ''])
    SS.polish(ws, jp_from=len(hdr) - 1)
    for i, wdt in enumerate([6, 10, 8, 70, 7, 10, 12, 12, 12, 50, 24, 30, 14, 30], 1): ws.column_dimensions[ws.cell(1, i).column_letter].width = wdt
    wk = wb.create_sheet('Seed papers'); wk.append(['Title', 'Abstract or question used']); [wk.append([s['title'], s['abstract'][:300]]) for s in seeds]; SS.polish(wk); wk.column_dimensions['A'].width = 70; wk.column_dimensions['B'].width = 70
    out.parent.mkdir(parents=True, exist_ok=True); wb.save(out)


def run(dataset, out_dir, cand_tab=None, seed_tab=None, use_vault=False):
    """Screens the dataset and writes out_dir/screening.xlsx; returns (candidates, results, thresholds, seeds)."""
    cands, seeds, cn, sn = load(dataset, cand_tab, seed_tab, use_vault)
    if len(seeds) < 3: raise SystemExit(f'only {len(seeds)} seed paper(s) found; at least 3 are needed (a tab named "Seeds" in the dataset, or --vault-seeds)')
    seed_texts = [text_of(s['title'], s['abstract']) for s in seeds]; cand_texts = [text_of(c['title'], c['abstract']) for c in cands]
    res, th, _ = score(cand_texts, seed_texts); loo = loo_sensitivity(seed_texts); out = Path(out_dir) / 'screening.xlsx'; write_xlsx(out, cands, seeds, res, th, cn, sn, loo, dataset)
    cnt = collections.Counter(r['decision'] for r in res); print(f'screened {len(cands)} candidate(s) against {len(seeds)} seed(s) from {sn}: include {cnt["include"]}, maybe {cnt["maybe"]}, exclude {cnt["exclude"]}; seeds given back when left out: {loo[0]} of {loo[1]}; result: {out}')
    return cands, res, th, seeds


def screen_pdfs(pdfs, seeds, th):
    """Decision of each PDF (title and first-page text as its abstract) against the same seeds and thresholds."""
    import fitz
    texts = []
    for p in pdfs:
        d = fitz.open(p); first = ' '.join((d[0].get_text() if len(d) else '').split())[:1800]; texts.append(text_of((d.metadata or {}).get('title') or Path(p).stem, first))
    seed_texts = [text_of(s['title'], s['abstract']) for s in seeds]; res, _, _ = score(texts, seed_texts, th)
    return res


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['_embed']: _worker(a[1]); sys.exit(0)
    if not a: print(__doc__); sys.exit(0)
    ap = argparse.ArgumentParser(); ap.add_argument('dataset'); ap.add_argument('--candidates'); ap.add_argument('--seeds'); ap.add_argument('--vault-seeds', action='store_true'); ap.add_argument('--out', default='screening'); ap.add_argument('--pdfs', nargs='*', default=[]); x = ap.parse_args(a)
    cands, res, th, seeds = run(x.dataset, x.out, x.candidates, x.seeds, x.vault_seeds)
    if x.pdfs:
        for p, r in zip(x.pdfs, screen_pdfs(x.pdfs, seeds, th)): print(f"{Path(p).name}: {r['decision']} ({r['votes']} of 3 models similar)")
