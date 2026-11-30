#!/usr/bin/env python3
"""Checks that each table and figure crop of a paper goes with its own caption, with the three local embedding models and a majority vote (JP, 2026-11-30: table-to-table-caption and figure-to-figure-caption matching).

  python3 caption_match.py PDF [--out DIR]          every table and figure of the PDF
  python3 caption_match.py RUN PAPER_FOLDER         the PDF of that run's paper; writes <run>/<paper>/caption_check.json and .tsv
  python3 caption_match.py verify RUN PAPER_FOLDER  Sonnet 5.5 (medium effort, batch) looks at each flagged crop and says whether it goes with its caption; the ones it does not pass are for a person (caption_verify.tsv)

For each table (and each figure) the script cuts the same crop that the SRC page uses (src_crops.make_crop) and asks, separately for tables and for figures: of all the captions of this kind in the paper, which one does the crop match best?
  EmbeddingGemma 2 and DNA-VL-STEER-2B (both embed images and text in one space): the crop image against the captions. harrier-oss-v1-0.6b (text only): the text printed inside the crop region against the captions.
A model votes 'matches' when the crop's own caption is its best match. Majority (2 of 3) = the caption fits the crop; otherwise the item is flagged for JP's content check (content_verify.py shows the flag next to every node that cites that table or figure).
A paper with only one table (or one figure) cannot be tested for that kind, and says so. The test finds a crop that was cut at the wrong place or paired with the wrong caption; it does not read the table.
Embedding runs under ~/.cache/lives-bench/venv-embed (like screen_papers.py); the rest needs PyMuPDF and numpy."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_crops as K

M = Path.home() / '.cache/lives-bench/models'; VENV_PY = Path.home() / '.cache/lives-bench/venv-embed/bin/python'
IMG_MODELS = [('EmbeddingGemma 2', 'embeddinggemma-2', 'float32'), ('DNA-VL-STEER-2B', 'DNA-VL-STEER-2B', 'float16')]
TXT_MODEL = ('harrier-oss-v1-0.6b', 'harrier-oss-v1-0.6b', 'sts_query', 'float32')


def labels(doc):
    """[(kind, num)] of every table and figure that has a caption line in the PDF, in order of appearance."""
    out = []; pat = {k: re.compile(rf'^\s*{v}\s*(\d+)\s*[.:]', re.M) for k, v in K.LABEL.items()}
    for pg in doc:
        t = pg.get_text()
        for kind, rx in pat.items():
            for m in rx.finditer(t):
                if (kind, m.group(1)) not in out: out.append((kind, m.group(1)))
    return out


def items_of(doc, outdir):
    """Crops and captions of every table and figure: [{'label', 'kind', 'num', 'caption', 'crop', 'page', 'body'}] (items with an error carry 'error')."""
    out = []
    for kind, num in labels(doc):
        f = Path(outdir) / f'{kind}{num}.png'; r = K.make_crop(doc, kind, num, f); lab = f'{kind.capitalize()} {num}'
        if 'error' in r: out.append({'label': lab, 'kind': kind, 'num': num, 'error': r['error']}); continue
        page = doc[r['pdf_page'] - 1]; body = ' '.join(page.get_text(clip=tuple(r['bbox'])).split())
        cap = re.sub(r'^\s*\S+\s+\d+\s*[.:]\s*', '', r['caption'] or '').strip()
        out.append({'label': lab, 'kind': kind, 'num': num, 'caption': cap, 'crop': str(f), 'page': r['pdf_page'], 'body': body[:1500], 'method': r.get('method')})
    return out


def _small(img, side=896):
    w, h = img.size; k = min(1.0, side / max(w, h)); return img.resize((max(28, int(w * k)), max(28, int(h * k)))) if k < 1 else img


def _worker(job, out):
    """Under the embedding environment: similarity matrices of each kind's crops (or body text) against that kind's captions, per model."""
    from sentence_transformers import SentenceTransformer
    import torch
    from PIL import Image
    J = json.loads(Path(job).read_text(encoding='utf-8')); res = {}
    for name, folder, dtype in IMG_MODELS:
        kw = {'model_kwargs': {'torch_dtype': getattr(torch, dtype)}} if dtype == 'float16' else {}
        m = SentenceTransformer(str(M / folder), **kw)   # no max_seq_length: the image tokens must not be cut
        for kind, g in J.items():
            caps = m.encode([c['caption'][:1500] for c in g], normalize_embeddings=True); imgs = m.encode([{'image': _small(Image.open(c['crop']).convert('RGB'))} for c in g], normalize_embeddings=True)
            res.setdefault(name, {})[kind] = (imgs @ caps.T).tolist()
        del m
    name, folder, pn, dtype = TXT_MODEL; m = SentenceTransformer(str(M / folder)); m.max_seq_length = 512
    for kind, g in J.items():
        caps = m.encode([c['caption'][:1500] for c in g], normalize_embeddings=True, prompt_name=pn); body = m.encode([(c['body'] or c['caption'])[:1500] for c in g], normalize_embeddings=True, prompt_name=pn)
        res.setdefault(name, {})[kind] = (body @ caps.T).tolist()
    Path(out).write_text(json.dumps(res), encoding='utf-8')


def check(doc, outdir):
    """Returns {'items': [...], 'untestable': [...], 'summary': {...}}; each tested item has 'votes' (models whose best caption is its own), 'decision' ('matches' or 'FLAG') and the rank each model gave its own caption."""
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True); its = items_of(doc, outdir); ok = [i for i in its if 'error' not in i]; groups = {k: [i for i in ok if i['kind'] == k] for k in ('table', 'figure')}
    test = {k: g for k, g in groups.items() if len(g) >= 2}; untest = [k for k, g in groups.items() if g and len(g) < 2]
    if test:
        job = Path(tempfile.mkdtemp()) / 'job.json'; outj = job.with_name('out.json'); job.write_text(json.dumps({k: [{'caption': i['caption'], 'crop': i['crop'], 'body': i['body']} for i in g] for k, g in test.items()}), encoding='utf-8')
        py = str(VENV_PY) if VENV_PY.exists() else sys.executable
        r = subprocess.run([py, str(Path(__file__).resolve()), '_vote', str(job), str(outj)])
        if r.returncode: raise SystemExit('the embedding worker failed; see the messages above')
        R = json.loads(outj.read_text(encoding='utf-8'))
        for kind, g in test.items():
            for idx, it in enumerate(g):
                it['ranks'] = {}; v = 0
                for name, per in R.items():
                    row = np.array(per[kind][idx]); rank = int((row > row[idx]).sum()) + 1; it['ranks'][name] = rank; v += rank == 1
                it['votes'] = v; it['decision'] = 'matches' if v >= 2 else 'FLAG'
    for it in its:
        if 'error' in it: it['decision'] = 'no crop: ' + it['error']
        elif 'decision' not in it: it['decision'] = 'not tested (only one ' + it['kind'] + ')'
    tested = [i for i in its if i.get('votes') is not None]
    return {'items': its, 'untestable': untest, 'summary': {'items': len(its), 'tested': len(tested), 'matches': sum(i['decision'] == 'matches' for i in tested), 'flagged': [i['label'] for i in tested if i['decision'] == 'FLAG'], 'no_crop': [i['label'] for i in its if 'error' in i]}}


def write(res, outdir, stem='caption_check'):
    outdir = Path(outdir); (outdir / f'{stem}.json').write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding='utf-8'); names = [m[0] for m in IMG_MODELS] + [TXT_MODEL[0]]
    with open(outdir / f'{stem}.tsv', 'w', encoding='utf-8') as f:
        f.write('\t'.join(['label', 'page', 'decision', 'models whose best caption is its own (of 3)'] + [f'rank of its own caption, {n}' for n in names] + ['caption']) + '\n')
        for i in res['items']: f.write('\t'.join([i['label'], str(i.get('page', '')), i['decision'], str(i.get('votes', ''))] + [str((i.get('ranks') or {}).get(n, '')) for n in names] + [(i.get('caption') or '')[:160]]) + '\n')


def verify(run, paper, cap=0.5):
    """Sonnet 5.5 (roles.caption_verify, medium effort, batch API) looks at each flagged crop and says whether it goes with its caption. One request per paper with all its flagged crops; writes caption_verify.json and caption_verify.tsv in the paper folder and returns the items (verdict, best_label, reason)."""
    import call_logger as cl, config as C, llm_batch as L, write_src as WS
    pdir = cl.RUNS / run / paper; f = pdir / 'caption_check.json'
    if not f.exists(): raise SystemExit(f'no caption_check.json in {pdir}; run caption_match.py {run} {paper} first')
    res = json.loads(f.read_text(encoding='utf-8')); flagged = [i for i in res['items'] if i.get('decision') == 'FLAG']
    if not flagged: print(f'{paper}: nothing flagged'); return []
    role = C.ROLES['caption_verify']; model, effort = C.role_model(role), C.role_effort(role, 'medium'); pf = 'pipeline/prompts/caption-verify-v1.md'
    lines = []
    for n, it in enumerate(flagged, 1):
        others = '; '.join(f"{o['label']}: {(o.get('caption') or '')[:70]}" for o in res['items'] if o['kind'] == it['kind'] and o['label'] != it['label'] and 'caption' in o)
        lines.append(f"Image {n}: {it['label']} (page {it['page']}). Own caption: {it['caption'][:400]}\nOther captions of the same kind: {others}")
    req = {paper: L.Req(f'{paper}__caption_verify', model, '\n\n'.join(lines), system=WS.system_prompt(pf), effort=effort, max_tokens=6000, images=[it['crop'] for it in flagged])}
    r, _, _ = WS.run_stage(run, 'caption_verify', model, effort, pf, req, {paper: pdir}, 6000, cap)
    try: ans = json.loads(re.search(r'\{.*\}', r[paper].text, re.S).group(0))['items']
    except Exception: raise SystemExit('no usable answer from the verifier; see ' + str(pdir / 'caption_verify_response.json'))
    by = {x.get('label'): x for x in ans}; out = []
    for it in flagged:
        x = by.get(it['label'], {}); out.append({'label': it['label'], 'page': it['page'], 'caption': it['caption'], 'crop': it['crop'], 'embedding_votes': it.get('votes'), 'verdict': x.get('verdict', 'no answer'), 'best_label': x.get('best_label', ''), 'reason': x.get('reason', '')})
    (pdir / 'caption_verify.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
    with open(pdir / 'caption_verify.tsv', 'w', encoding='utf-8') as fh:
        fh.write('\t'.join(['label', 'page', 'embedding votes (of 3)', 'Sonnet verdict', 'Sonnet best label', 'Sonnet reason', 'caption', 'crop file', 'JP: crop goes with its caption? (yes/no)', 'JP: note']) + '\n')
        for o in out: fh.write('\t'.join([o['label'], str(o['page']), str(o['embedding_votes']), o['verdict'], o['best_label'], o['reason'], o['caption'][:200], Path(o['crop']).name, '', '']) + '\n')
    print(f"{paper}: {sum(o['verdict'] == 'matches' for o in out)} of {len(out)} flagged crops pass the Sonnet check; for a person: " + ', '.join(o['label'] for o in out if o['verdict'] != 'matches'))
    return out


def needs_person(paper_dir):
    """Labels whose Sonnet verdict is not 'matches' (empty when the verification was not run)."""
    f = Path(paper_dir) / 'caption_verify.json'
    return {o['label'] for o in json.loads(f.read_text(encoding='utf-8')) if o['verdict'] != 'matches'} if f.exists() else set()


def flagged_labels(paper_dir):
    """Set of 'Table 5' style labels flagged in <paper_dir>/caption_check.json (empty when the check was not run)."""
    f = Path(paper_dir) / 'caption_check.json'
    return set(json.loads(f.read_text(encoding='utf-8'))['summary']['flagged']) if f.exists() else set()


def run_for_run(M):
    """Runs the check for every paper of the run that has a PDF and no caption_check.json yet (called by content_verify.write); prints a note and goes on when a paper cannot be checked."""
    import fitz
    for ck, p in M.m['papers'].items():
        pdf = Path(str(p.get('pdf', '')).replace('~', str(Path.home()), 1))
        if p.get('failed') or not p.get('pdf') or not pdf.exists() or (M.dir / ck / 'caption_check.json').exists(): continue
        try:
            res = check(fitz.open(pdf), M.dir / ck / 'caption_crops'); write(res, M.dir / ck); s = res['summary']
            print(f"caption check {ck[:30]}: {s['tested']} of {s['items']} tables and figures tested, flagged: {', '.join(s['flagged']) or 'none'}")
            if s['flagged']: verify(M.m['run_id'], ck)   # Sonnet 5.5 (medium) looks at each flagged crop; only the ones it does not pass go to a person
        except BaseException as e: print(f'caption check skipped for {ck[:30]} ({type(e).__name__}: {str(e)[:100]})')


def pdf_of(run, paper):
    import call_logger as cl
    man = json.loads((cl.RUNS / run / 'manifest.json').read_text(encoding='utf-8')); return Path(str(man['papers'][paper]['pdf']).replace('~', str(Path.home()), 1))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['_vote']: _worker(a[1], a[2]); sys.exit(0)
    if a[:1] == ['verify']: verify(a[1], a[2]); sys.exit(0)
    if not a: print(__doc__); sys.exit(0)
    import fitz
    if a[0].lower().endswith('.pdf'): pdf = Path(a[0]); out = Path(a[a.index('--out') + 1]) if '--out' in a else Path('caption_check')
    else:
        import call_logger as cl; pdf = pdf_of(a[0], a[1]); out = cl.RUNS / a[0] / a[1]
    res = check(fitz.open(pdf), out / 'caption_crops'); write(res, out); s = res['summary']
    print(f"{pdf.name}: {s['tested']} of {s['items']} table and figure crops tested; {s['matches']} match their caption (majority of 3 models); flagged: {', '.join(s['flagged']) or 'none'}" + (f"; no crop: {', '.join(s['no_crop'])}" if s['no_crop'] else '') + (f"; too few to test: {', '.join(res['untestable'])}" if res['untestable'] else ''))
    for i in res['items']: print(f"  {i['label']:10s} page {str(i.get('page', '')):3s} {i['decision']:10s} votes {i.get('votes', '')} ranks {i.get('ranks', '')}")
