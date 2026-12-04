#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt); every live source (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Screens candidate papers (title and abstract) against seed papers with three local embedding models and a majority vote (JP, 2026-11-30). It runs before the first step of a run and tells JP which candidates look like the seed papers.

  python3 screen_papers.py DATASET [--candidates TAB] [--seeds TAB] [--vault-seeds] [--out DIR] [--pdfs FILE.pdf ...]

DATASET is a local .xlsx, .csv or .tsv file, or a link to one (a Google Sheets link works when the sheet is shared with 'anyone with the link'; otherwise download it as .xlsx first).
  candidates   the first tab (or --candidates TAB): one row per paper, with a title column and, if there is one, an abstract column (headers are found by name: title, abstract, year, doi, authors, url)
  negatives    an optional tab whose name has 'negative': papers that are NOT relevant; they are scored too and give the specificity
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
    """Title and abstract, whole (no character cut since 2026-12-02: JP, 'don't cap content characters without asking me')."""
    return f"{title}. {abstract}".strip() if title else (abstract or '').strip()


def seed_text(s):
    """The text embedded for a seed: its own 'text' (TL;DR, question and methods of its SRC page) when it has one, else title and abstract."""
    return s.get('text') or text_of(s['title'], s['abstract'])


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


def src_seeds(vault, tldr_only=False):
    """Seeds from the SRC pages of the vault (JP, 2026-12-02): per page the TL;DR callout, the Question(s) section and the Methods section; the YAML front matter (tags, ratings) and all other sections are left out; nothing is cut."""
    out = []
    files = sorted((vault / 'sysrev' / 'dgraph' / 'archive' / '2026-11-29-older-src-pages').glob('@*.md')) + sorted((vault / 'sysrev' / 'dgraph' / 'source').glob('*.md'))
    link = lambda x: re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', x)   # [[target|shown]] -> shown
    for f in files:
        t = f.read_text(encoding='utf-8'); m = re.match(r'---\n(.*?)\n---\n', t, re.S); fm, body = (m.group(1), t[m.end():]) if m else ('', t)
        title = next((mm.group(1) for k in ('title', 'displayTitle', 'citekey') for mm in [re.search(r'^' + k + r':\s*"?(.*?)"?\s*$', fm, re.M)] if mm and mm.group(1)), f.stem)
        lines = body.split('\n'); tl = []; i = next((j for j, l in enumerate(lines) if re.match(r'>\s*\[!\w+\]\s*\*\*(?:TL;DR|Summary)\*\*', l)), None)
        if i is not None:
            for l in lines[i + 1:]:
                if not l.startswith('>'): break
                tl.append(l.lstrip('> ').rstrip())
        def sect(pat):
            j = next((k for k, l in enumerate(lines) if re.match(r'###\s+' + pat + r'\s*$', l)), None)
            if j is None: return ''
            e = next((k for k in range(j + 1, len(lines)) if re.match(r'#{1,3}\s', lines[k])), len(lines)); return '\n'.join(lines[j + 1:e]).strip()
        q, me = sect(r'(?:\u2753\s*)?Questions?'), sect(r'(?:\U0001F52C\s*)?Methods')
        parts = {'TL;DR': ' '.join(x for x in tl if x), 'Question': link(q), 'Methods': link(me)}
        miss = [k for k, v in parts.items() if not v]
        if miss: raise SystemExit(f'SRC page {f.name} lacks: {miss}; ask JP')
        out.append({'title': title, 'abstract': '', 'text': parts['TL;DR'] if tldr_only else '\n\n'.join(f'{k}: {v}' for k, v in parts.items()), 'year': '', 'doi': '', 'url': '', 'authors': f.stem, 'src_file': str(f)})
    return out


def vault_seeds(vault):
    mode = os.environ.get('LIVES_SEED_MODE', 'abstract')   # default since 2026-12-02 (JP): abstracts of the 27 seed PDFs; 'titles' = the old PDF file-name titles; 'src' and 'tldr' = SRC pages
    if mode == 'titles': return _title_seeds(vault)
    if mode == 'abstract':   # abstracts of the 27 seed PDFs, copied into Seed papers column B of the Google workbook (JP, 2026-12-02)
        return [{'title': x['pdf'][:-4], 'abstract': '', 'text': x['abstract'], 'year': '', 'doi': '', 'url': '', 'authors': ''} for x in json.loads((Path(__file__).resolve().parents[1] / 'config' / 'seed_abstracts.json').read_text(encoding='utf-8'))]
    if mode == 'tldr': return src_seeds(vault, tldr_only=True)   # TL;DR callout of each SRC page only (JP, 2026-12-02)
    if mode == 'src': return src_seeds(vault)   # SRC-page seeds (see src_seeds)
    raise SystemExit('LIVES_SEED_MODE must be abstract, titles, tldr or src')


def _title_seeds(vault):
    """The seed papers of the vault: the titles in the file names of sysrev/dgraph/source/pdfs/seed-papers ('Author - Year - Title.pdf'), else the titles of the source pages."""
    out = []; seen = set(); pdfs = vault / 'sysrev' / 'dgraph' / 'source' / 'pdfs' / 'seed-papers'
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
    neg_name = next((n for n in names if re.search(r'negative', n, re.I)), None)   # known not-relevant papers (optional tab named like Negatives)
    seed_name = seed_tab or next((n for n in names if re.search(r'seed|example|include', n, re.I) and n != neg_name), None)
    cand_name = cand_tab or next((n for n in names if n not in (seed_name, neg_name)), None)
    if cand_name is None: raise SystemExit('the dataset has no candidate tab (the first tab that is not the seed tab); tabs: ' + ', '.join(names))
    seeds = papers_of(tabs[seed_name]) if seed_name and not use_vault else []
    if use_vault or not seeds: seeds = vault_seeds(vault or Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2])); seed_name = 'vault source pages'
    return papers_of(tabs[cand_name]), seeds, cand_name, seed_name, (papers_of(tabs[neg_name]) if neg_name else [])


# ---------------------------------------------------------------- embedding (runs under the embedding environment)
def active_models():
    """All three models, or the ones named in LIVES_SCREEN_MODELS (comma list) for a fast screen (JP, 2026-12-01: EmbeddingGemma 2 and harrier take about 0.7 s per text together, DNA-VL-STEER-2B about 0.8 s alone)."""
    sel = os.environ.get('LIVES_SCREEN_MODELS'); names = [x.strip() for x in sel.split(',')] if sel else None
    return [m for m in MODELS if not names or m[0] in names]


def embed_missing(texts):
    """Makes sure every text is in the cache of every model; runs the worker under the embedding environment when something is missing."""
    hs = {sha(t): t for t in texts}; need = {}
    for name, folder, *_ in active_models():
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
        m = SentenceTransformer(str(M / folder), **kw); cfg = json.loads((M / folder / 'config.json').read_text(encoding='utf-8')); lim = cfg.get('max_position_embeddings') or (cfg.get('text_config') or {}).get('max_position_embeddings') or 8192
        m.max_seq_length = lim   # no cut (JP, 2026-12-02); a text longer than the model accepts stops the run so JP can decide
        longest = max(len(m.tokenizer(t)['input_ids']) for t in texts)
        if longest > lim: raise SystemExit(f'{name}: a text has {longest} tokens, over the model limit of {lim}; nothing was cut; ask JP')
        print(f'  {name}: longest text {longest} tokens (limit {lim})', flush=True); bs = bs if longest <= 1024 else 1
        for i in range(0, len(texts), 200):   # chunks of 200 texts, saved after each chunk (JP, 2026-12-02: a one-call run of 4,554 texts stalled for 1 h 40 min with no progress and nothing saved)
            part = texts[i:i + 200]
            e = m.encode(part, batch_size=bs, normalize_embeddings=True, prompt_name=pn) if pn else m.encode(part, batch_size=bs, normalize_embeddings=True)
            for t, v in zip(part, e): cache[sha(t)] = v.astype('float32')
            np.savez(store, cache=np.array(cache, dtype=object)); print(f'  {name}: {min(i + 200, len(texts))} of {len(texts)} text(s) embedded', flush=True)
        print(f'  {name}: {len(texts)} text(s) embedded', flush=True); del m


def vectors(texts):
    out = {}
    for name, folder, *_ in active_models():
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


def loo_table(seed_texts):
    """For each seed: what each model and the majority say when that seed is judged against the other seeds only (thresholds from the other seeds)."""
    texts = list(seed_texts); embed_missing(texts); Es = vectors(texts); n = len(texts); out = []
    for k in range(n):
        keep = [j for j in range(n) if j != k]; row = {'models': {}}; votes = 0
        for name, E in Es.items():
            S = E[keep] @ E[keep].T; np.fill_diagonal(S, -1); th = float(np.percentile(S.max(axis=1), PCT)); sim = float((E[k] @ E[keep].T).max()); v = sim >= th; votes += v; row['models'][name] = (sim, th, v)
        row['votes'] = int(votes); row['majority'] = votes >= len(Es) // 2 + 1; out.append(row)
    return out


def loo_sensitivity(seed_texts):
    t = loo_table(seed_texts); return sum(r['majority'] for r in t), len(t)


# ---------------------------------------------------------------- the result file
NOTES = {
 'Rank': 'Position when the candidates are sorted by the margin over the thresholds (1 = most like the seed papers).',
 'Decision': 'Majority rule: include = at least 2 of the 3 models vote similar; maybe = exactly 1; exclude = none.',
 'Votes (of 3)': 'How many of the 3 models voted similar (their similarity reached their own threshold).',
 'Title': 'Title of the candidate paper from the dataset.', 'Year': 'Year or date from the dataset.',
 'Margin over thresholds': 'Mean over the 3 models of (similarity minus that model\'s threshold). Higher = more like the seed papers; used for the rank.',
 'Nearest seed (majority model)': 'The seed paper that most models found nearest to this candidate.', 'DOI': 'DOI from the dataset.', 'URL': 'Link from the dataset.',
 'JP: relevant? (yes/no)': 'YOUR LABEL: is this paper relevant to the review (yes) or not (no)? The Analysis tab uses these labels for recall, specificity, precision and F1. Leave blank when unsure.',
 'JP: note': 'Anything you want to record about this paper.'}


def write_xlsx(out, cands, seeds, res, th, cand_name, seed_name, loo, source, loo_rows=None, negs=None, neg_res=None):
    """The workbook: ABOUT, Candidates (ranked), Seed papers, Seed leave-one-out, Negatives, Analysis. The Analysis tab is made of formulas that read the other tabs, so it fills itself as labels and negative examples are added."""
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.styles import Font
    import sheet_style as SS
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'; names = [m[0] for m in MODELS]; nm = {n: n for n in names}
    for r in [('Screening of candidate papers against seed papers', ''), ('Dataset', str(source)), ('Candidate tab', f'{cand_name} ({len(cands)} papers)'), ('Seed papers', f'{seed_name} ({len(seeds)} papers)'),
              ('Models', 'EmbeddingGemma 2, harrier-oss-v1-0.6b, DNA-VL-STEER-2B (local)'), ('Rule', 'Each model gives the similarity of a candidate to its nearest seed paper; it votes "similar" at or above its own threshold (10th percentile of the seeds\' similarity to their nearest other seed). include = 2 or 3 votes, maybe = 1 vote, exclude = 0.'),
              ('Thresholds', '; '.join(f'{n}: {th[n]:.3f}' for n in names)), ('Check on the seeds', f'{loo[0]} of {loo[1]} seed papers are given back by the majority rule when each is judged against the other seeds (tab Seed leave-one-out). This measures sensitivity only.'),
              ('Counts', ', '.join(f'{k}: {v}' for k, v in collections.Counter(r['decision'] for r in res).items())), ('What to do', 'Read Candidates (ranked) from the top and fill the yellow JP columns; add negative examples in the Negatives tab. The Analysis tab then fills in. Nothing is dropped by the script.')]: ab.append(list(r))
    # candidates
    ws = wb.create_sheet('Candidates (ranked)'); hdr = ['Rank', 'Decision', 'Votes (of 3)', 'Title', 'Year', 'Margin over thresholds']
    for n in names: hdr += [f'{n} similarity', f'{n} votes similar']
    hdr += ['Nearest seed (majority model)', 'DOI', 'URL', 'JP: relevant? (yes/no)', 'JP: note']; ws.append(hdr)
    for rank, i in enumerate(sorted(range(len(cands)), key=lambda i: -res[i]['score']), 1):
        c, r = cands[i], res[i]; nn = collections.Counter(r['nearest'].values()).most_common(1)[0][0]; row = [rank, r['decision'], r['votes'], c['title'], c['year'], round(r['score'], 3)]
        for n in names: row += [round(r['sims'][n], 3), 'yes' if r['sims'][n] >= th[n] else 'no']
        ws.append(row + [seeds[nn]['title'][:100], c['doi'], c['url'], '', ''])
    SS.polish(ws, jp_from=len(hdr) - 1)
    for k, h in enumerate(hdr, 1):
        txt = NOTES.get(h) or (f'Similarity of the candidate to its nearest seed paper under {h.rsplit(" similarity", 1)[0]} (cosine, 0 to 1).' if h.endswith(' similarity') else (f'yes when this model\'s similarity reached its own threshold ({h.rsplit(" votes similar", 1)[0]}).' if h.endswith(' votes similar') else ''))
        if txt: ws.cell(1, k).comment = Comment(txt, 'screening')
    for k, wdt in enumerate([6, 10, 8, 70, 7, 10] + [12, 10] * 3 + [50, 24, 30, 14, 30], 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = wdt
    wk = wb.create_sheet('Seed papers'); wk.append(['Title', 'Abstract or question used']); [wk.append([x['title'], x['abstract'][:300]]) for x in seeds]; SS.polish(wk); wk.column_dimensions['A'].width = 70; wk.column_dimensions['B'].width = 70
    # seed leave-one-out
    wl = wb.create_sheet('Seed leave-one-out'); lh = ['Seed paper']
    for n in names: lh += [f'{n} similarity to nearest other seed', f'{n} threshold', f'{n} votes similar']
    wl.append(lh + ['Votes (of 3)', 'Majority gives the seed back? (yes/no)'])
    for sd, r in zip(seeds, loo_rows or []): wl.append([sd['title']] + [x for n in names for x in (round(r['models'][n][0], 3), round(r['models'][n][1], 3), 'yes' if r['models'][n][2] else 'no')] + [r['votes'], 'yes' if r['majority'] else 'no'])
    SS.polish(wl); wl.column_dimensions['A'].width = 70
    for k, h in enumerate(lh + ['Votes (of 3)', 'Majority gives the seed back? (yes/no)'], 1):
        wl.cell(1, k).comment = Comment('Each seed paper is judged against the other seeds only, as if it were a candidate: its similarity to the nearest other seed, the model\'s threshold computed from the other seeds, and whether the model votes similar. Majority = at least 2 of the 3 models.' if k == 1 else ('A model votes similar when the similarity reaches its threshold.' if 'votes' in h.lower() or 'threshold' in h.lower() else h + '.'), 'screening')
    # negatives
    wn = wb.create_sheet('Negatives'); nh = ['Title', 'Abstract', 'Decision', 'Votes (of 3)'] + [f'{n} votes similar' for n in names]
    if negs:
        wn.append(nh)
        for ng, r in zip(negs, neg_res): wn.append([ng['title'], ng['abstract'][:300], r['decision'], r['votes']] + ['yes' if r['sims'][n] >= th[n] else 'no' for n in names])
        wn.cell(1, 1).comment = Comment('Papers you gave as NOT relevant. They are scored like candidates; a negative that is included is a false include. Used for specificity on the Analysis tab.', 'screening')
    else:
        wn.append(nh); wn.append(['(add papers that are NOT relevant to the review here: title and abstract; then run the screening again, or send the tab to Claude)', '', '', '']); wn.cell(1, 1).comment = Comment('TODO for JP: add negative example papers (title, optionally abstract). They give the specificity on the Analysis tab. The script scores them when the screening is run again.', 'screening')
    SS.polish(wn); wn.column_dimensions['A'].width = 70; wn.column_dimensions['B'].width = 70
    # analysis
    wa = wb.create_sheet('Analysis'); bold = Font(bold=True); CR = "'Candidates (ranked)'!"; LR = "'Seed leave-one-out'!"; NR = 'Negatives!'; last = max(len(cands), len(seeds), 50) + 5
    def put(r, c, v, note=None, b=False):
        cell = wa.cell(r, c, v)
        if b: cell.font = bold
        if note: cell.comment = Comment(note, 'screening')
        return cell
    put(1, 1, 'Analysis of the screening (formulas that read the other tabs; blank until the data they need exists)', b=True)
    put(2, 1, 'Sensitivity needs only the seed papers and is available now. Recall, specificity, precision and the F1 scores need your labels (Candidates (ranked), column JP: relevant?) or negative examples (Negatives tab).')
    put(4, 1, 'A. Sensitivity from the seed papers (each seed left out in turn)', b=True)
    for c, (h, t) in enumerate([('Method', 'The model, or the majority rule (at least 2 of 3 models vote similar).'), ('Seed papers', 'Number of seed papers.'), ('Given back', 'Seeds that the method judges similar to the other seeds when left out.'), ('Sensitivity', 'Given back divided by seed papers. It measures whether the method recovers papers that are known to be relevant. It does not measure false includes.')], 1): put(5, c, h, t, True)
    cols = {names[0]: 'D', names[1]: 'G', names[2]: 'J'}
    for r, (lab, col) in enumerate([(n, cols[n]) for n in names] + [('Majority (2 of 3)', 'L')], 6):
        put(r, 1, lab); put(r, 2, f'=COUNTA({LR}A2:A{last})'); put(r, 3, f'=COUNTIF({LR}{col}2:{col}{last},"yes")'); put(r, 4, f'=IF(B{r}=0,"",C{r}/B{r})')
    put(11, 1, 'B. Specificity from negative examples (Negatives tab)', b=True)
    for c, (h, t) in enumerate([('Method', 'The model, or the majority rule.'), ('Negatives', 'Number of papers you listed as not relevant.'), ('Excluded', 'Negatives that the method does not include.'), ('Specificity', 'Excluded divided by negatives: the share of not-relevant papers that the method keeps out. Blank until negatives are added.')], 1): put(12, c, h, t, True)
    ncols = {names[0]: 'E', names[1]: 'F', names[2]: 'G'}
    for r, lab in enumerate(names + ['Majority (2 of 3)'], 13):
        put(r, 1, lab)
        if lab in ncols: put(r, 2, f'=COUNTIF({NR}{ncols[lab]}2:{ncols[lab]}{last},"yes")+COUNTIF({NR}{ncols[lab]}2:{ncols[lab]}{last},"no")'); put(r, 3, f'=COUNTIF({NR}{ncols[lab]}2:{ncols[lab]}{last},"no")')
        else: put(r, 2, f'=COUNTIF({NR}C2:C{last},"include")+COUNTIF({NR}C2:C{last},"maybe")+COUNTIF({NR}C2:C{last},"exclude")'); put(r, 3, f'=COUNTIF({NR}C2:C{last},"maybe")+COUNTIF({NR}C2:C{last},"exclude")')
        put(r, 4, f'=IF(B{r}=0,"",C{r}/B{r})')
    put(19, 1, 'C. Labeled candidates (needs your labels in Candidates (ranked), column JP: relevant?)', b=True)
    hdrC = [('Method', 'The model, or a vote rule: Majority = at least 2 of 3 models (include); Lenient = at least 1; Strict = all 3.'), ('True positives', 'Labeled relevant and predicted include.'), ('False negatives', 'Labeled relevant but predicted not include.'), ('False positives', 'Labeled not relevant but predicted include.'), ('True negatives', 'Labeled not relevant and predicted not include.'),
            ('Labeled', 'Candidates with a yes or no label.'), ('Recall', 'True positives / (true positives + false negatives): the share of the relevant papers in the candidate set that the method includes. Blank until relevant papers are labeled.'), ('Specificity', 'True negatives / (true negatives + false positives): the share of not-relevant candidates kept out.'),
            ('Precision', 'True positives / (true positives + false positives): the share of included papers that are relevant.'), ('F1 (include class)', 'Harmonic mean of precision and recall for the include class.'), ('F1 (exclude class)', 'Harmonic mean of precision and recall for the exclude class (recall = specificity; precision = true negatives / (true negatives + false negatives)).'),
            ('Macro-F1', 'Mean of the F1 of the include class and the F1 of the exclude class: both classes count the same, whatever their size.'), ('Micro-F1', 'F1 pooled over both classes. With one label per paper and two classes it equals accuracy: (true positives + true negatives) / labeled.')]
    for c, (h, t) in enumerate(hdrC, 1): put(20, c, h, t, True)
    L = f'{CR}$P$2:$P${last}'; meths = [(names[0], f'{CR}$H$2:$H${last}', '"yes"', f'{CR}$H$2:$H${last}', '"no"'), (names[1], f'{CR}$J$2:$J${last}', '"yes"', f'{CR}$J$2:$J${last}', '"no"'), (names[2], f'{CR}$L$2:$L${last}', '"yes"', f'{CR}$L$2:$L${last}', '"no"'),
        ('Majority (2 of 3)', f'{CR}$B$2:$B${last}', '"include"', f'{CR}$B$2:$B${last}', '"<>include"'), ('Lenient (1 or more of 3)', f'{CR}$C$2:$C${last}', '">=1"', f'{CR}$C$2:$C${last}', '0'), ('Strict (3 of 3)', f'{CR}$C$2:$C${last}', '3', f'{CR}$C$2:$C${last}', '"<3"')]
    for r, (lab, pr, pc, nr, nc) in enumerate(meths, 21):
        put(r, 1, lab); put(r, 2, f'=COUNTIFS({L},"yes",{pr},{pc})'); put(r, 3, f'=COUNTIFS({L},"yes",{nr},{nc})'); put(r, 4, f'=COUNTIFS({L},"no",{pr},{pc})'); put(r, 5, f'=COUNTIFS({L},"no",{nr},{nc})'); put(r, 6, f'=B{r}+C{r}+D{r}+E{r}')
        put(r, 7, f'=IF(B{r}+C{r}=0,"",B{r}/(B{r}+C{r}))'); put(r, 8, f'=IF(E{r}+D{r}=0,"",E{r}/(E{r}+D{r}))'); put(r, 9, f'=IF(B{r}+D{r}=0,"",B{r}/(B{r}+D{r}))')
        put(r, 10, f'=IF(OR(G{r}="",I{r}=""),"",IF(G{r}+I{r}=0,"",2*G{r}*I{r}/(G{r}+I{r})))'); put(r, 11, f'=IF(OR(H{r}="",E{r}+C{r}=0),"",IF(H{r}+E{r}/(E{r}+C{r})=0,"",2*H{r}*(E{r}/(E{r}+C{r}))/(H{r}+E{r}/(E{r}+C{r}))))')
        put(r, 12, f'=IF(OR(J{r}="",K{r}=""),"",(J{r}+K{r})/2)'); put(r, 13, f'=IF(F{r}=0,"",(B{r}+E{r})/F{r})')
    put(28, 1, 'D. Headline slots (majority rule on the labeled candidates)', b=True)
    for k, (lab, ref, t) in enumerate([('F1 overall', 'J23', 'F1 of the include class for the majority rule (2 of 3 models): the headline number once candidates are labeled.'), ('Macro-F1', 'L23', 'Mean of the include-class and exclude-class F1 for the majority rule.'), ('Micro-F1', 'M23', 'F1 pooled over both classes (equals accuracy) for the majority rule.')], 29):
        put(k, 1, lab, t, True); put(k, 2, f'=IF({ref}="","",{ref})')
    put(33, 1, 'TODO for JP', b=True)
    for k, t in enumerate(['Label the candidates in Candidates (ranked), column JP: relevant? (yes/no). Even the top 30 and bottom 30 give a first recall and precision.', 'Add negative examples (papers that are NOT relevant) in the Negatives tab; they give specificity without labeling every candidate.',
                           'Say whether "maybe" (1 vote) should count as included or not; both rules are in table C (Majority and Lenient).', 'The seed papers are titles only when the vault is the seed source; add abstracts to the Seed papers tab (or a Seeds tab in the dataset) if you want the abstracts used.', 'Decide a threshold rule other than the 10th percentile of the seeds if labeled data show a better trade-off.'], 34): put(k, 1, f'{k - 33}. {t}')
    for c, wdt in enumerate([34, 12, 12, 12, 12, 10, 10, 11, 10, 13, 13, 11, 11], 1): wa.column_dimensions[wa.cell(5, c).column_letter].width = wdt
    out.parent.mkdir(parents=True, exist_ok=True); wb.save(out)


def run(dataset, out_dir, cand_tab=None, seed_tab=None, use_vault=False):
    """Screens the dataset and writes out_dir/screening.xlsx; returns (candidates, results, thresholds, seeds)."""
    cands, seeds, cn, sn, negs = load(dataset, cand_tab, seed_tab, use_vault)
    if len(seeds) < 3: raise SystemExit(f'only {len(seeds)} seed paper(s) found; at least 3 are needed (a tab named "Seeds" in the dataset, or --vault-seeds)')
    seed_texts = [seed_text(s) for s in seeds]; cand_texts = [text_of(c['title'], c['abstract']) for c in cands]
    res, th, _ = score(cand_texts, seed_texts); lt = loo_table(seed_texts); loo = (sum(r['majority'] for r in lt), len(lt)); neg_res = score([text_of(x['title'], x['abstract']) for x in negs], seed_texts, th)[0] if negs else None
    out = Path(out_dir) / 'screening.xlsx'; write_xlsx(out, cands, seeds, res, th, cn, sn, loo, dataset, lt, negs, neg_res)
    cnt = collections.Counter(r['decision'] for r in res); print(f'screened {len(cands)} candidate(s) against {len(seeds)} seed(s) from {sn}: include {cnt["include"]}, maybe {cnt["maybe"]}, exclude {cnt["exclude"]}; seeds given back when left out: {loo[0]} of {loo[1]}' + (f'; {len(negs)} negative example(s) scored' if negs else '') + f'; result: {out}')
    return cands, res, th, seeds


def screen_pdfs(pdfs, seeds, th):
    """Decision of each PDF (title and first-page text as its abstract) against the same seeds and thresholds."""
    import fitz
    texts = []
    for p in pdfs:
        d = fitz.open(p); first = ' '.join((d[0].get_text() if len(d) else '').split())[:1800]; texts.append(text_of((d.metadata or {}).get('title') or Path(p).stem, first))
    seed_texts = [seed_text(s) for s in seeds]; res, _, _ = score(texts, seed_texts, th)
    return res


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['_embed']: _worker(a[1]); sys.exit(0)
    if not a: print(__doc__); sys.exit(0)
    ap = argparse.ArgumentParser(); ap.add_argument('dataset'); ap.add_argument('--candidates'); ap.add_argument('--seeds'); ap.add_argument('--vault-seeds', action='store_true'); ap.add_argument('--out', default='screening'); ap.add_argument('--pdfs', nargs='*', default=[]); x = ap.parse_args(a)
    cands, res, th, seeds = run(x.dataset, x.out, x.candidates, x.seeds, x.vault_seeds)
    if x.pdfs:
        for p, r in zip(x.pdfs, screen_pdfs(x.pdfs, seeds, th)): print(f"{Path(p).name}: {r['decision']} ({r['votes']} of 3 models similar)")
