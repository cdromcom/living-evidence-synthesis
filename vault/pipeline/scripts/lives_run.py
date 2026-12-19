#!/usr/bin/env python3
"""LIVES batch runner: PDFs in, checked PIRD-OT records out, with a hard limit of max_papers papers per batch (config/pipeline.json; 5 since 2026-12-04, JP) and a review gate (no new batch until JP has reviewed the earlier ones), a spending cap, stop rules and a run manifest (JP, 2026-11-25).

  python3 lives_run.py PDF [PDF ...] [--mode standard|batch] [--cap 5.55] [--question "..."] [--dry-run]
  python3 lives_run.py --resume RUN_ID              continue a stopped or interrupted run (a submitted batch job is picked up again, not paid twice)

Stages (one request per paper, or per paper with flagged findings, per stage; the whole stage goes out as ONE batch or one parallel standard run):
  0 screening   (RETIRED per JP 2026-12-04: the three-embedding vote, Haiku and Sonnet as the decider are retired; --screen and the prompt for a dataset remain in the code but are not part of a run; screening is screen_core.screen, where Perplexity pplx-decider-v1.3 decides and Sonnet 5.5 is consulted) (JP, 2026-11-30) before the first step the run asks for a dataset (a .xlsx, .csv or Google Sheet with candidate papers and, in a tab named Seeds, example papers; or the vault's own papers as seeds) and screens the candidates and the given PDFs against the seeds with three local embedding models and a majority vote (screen_papers.py); JP reads the result and decides; nothing is dropped. --screen DATASET gives it without the question; --no-screen skips it
  1 picost      Gemini 4 Neon reads each PDF and returns PIRD-OT records (P, I, R, D, T, context, metrics) with locators and verbatim spans (prompts/pirdot-v2.md since 2026-12-19, v1 before; the stage key and picost.json keep their old names)
  2 spans       local, free: PyMuPDF finds every span, returns bounding boxes, saves highlighted pages, checks that each number is on the page; flags low-confidence,
                multi-page, scanned and not-found items
  2g guard      local, free (JP, 2026-12-19; picost_guard.py, lives_verify.stage_guard): numbers and names that a finding's own PDF lacks and another paper of the run has,
                'Not reported' timeframes where the PDF has a date, papers without a version; flagged findings join the Sol recheck; RUN/guard.json
  3 recheck     GPT-6.2 Sol re-extracts the flagged findings from the PDF; since 2026-12-12 it is given each finding's statement and numbers list to know which finding is meant (prompts/recheck-v4.md)
  4 adjudicate  roles.adjudicate (Claude Sonnet 5.5 since 2026-11-27) decides, from the PDF, where Neon and Sol disagree (prompts/adjudicate-v2.md)
  5 checks      decision models score every finding (relevancy, fidelity, quote and table grounding); Sol vision on flagged, low-confidence and 10% sampled crops; Opus on rare disputes
  2b qmerge     (JP, 2026-11-28) question_merges.py proposes merges (EmbeddingGemma 2 candidates, a cheap model's judgement); STOP FOR REVIEW question_merges: the run stops before draft until JP has decided each proposal
  6 draft       EVD, QUE, CLM, CVT nodes: roles.authors draft, roles.critics revise, roles.voters vote, roles.tiebreak breaks ties (see config/models.json); drafts stay in the run folder
  6a            (JP, 2026-11-30) que_tier.py proposes the tier of every drafted question (Sonnet 5.5, batch); STOP FOR REVIEW question_tiers: a human expert decides which questions are primary (shown on LIVES) and which are left out (secondary, tertiary; they stay in drafts.json and in the review workbook); in a terminal the run offers the review at once, otherwise: python3 que_tier.py review RUN, then --resume RUN --approve question_tiers
  6b            STOP FOR REVIEW node_review: the run stops after draft until a human expert has approved or revised every node name (node_review.py; then --resume RUN --approve node_review)
  6b2           (JP, 2026-11-30) link_reasons.py: Sonnet 5.5 (high effort, batch) flags the links that look wrong or only loosely fit; STOP FOR REVIEW link_review: a human expert reviews the links, flagged ones first, in the sheet tab 'Links (review)' (link_review.tsv); corrections are applied with link_review.py apply; in a terminal the run offers the review at once
  6c            (JP, 2026-11-30) STOP FOR REVIEW content_verification: JP checks the content of every kept node against the paper (statement, numbers, quote, page, links; content_verify.py) before quality signals start and before any SRC page is drafted; in a terminal the run offers the review at once, otherwise: python3 content_verify.py review RUN, then --resume RUN --approve content_verification
  7 qs          quality signals and TRIPOD-LLM rows: roles.raters rate with a confidence, roles.qs_fallback re-rates low-confidence rows, still low = needs_human (--skip checks draft qs leaves stages out)
  then STOP: status awaiting_spot_check_a. A person reviews review.md; writing nodes and the decision-model gates are separate, later steps.

Safety rails (constants below, not options):
  MAX_PAPERS = 5          more PDFs are refused; PDFs already processed (same SHA-256) are refused unless --allow-repeat
  CAP = cap_usd in config/pipeline.json ($24.0 since 2026-12-06; was $5.55 at first)   --cap may lower it, never raise it. Before each stage the worst case (all input tokens plus the full max output) is added to the spend so far;
                          if that would pass the cap, the run stops BEFORE submitting. After each stage the actual spend is added.
  stop-the-batch rules    spend over the cap; a stage costing more than 1.5 times its expected cost; two or more papers failing a stage; more than 25% of a paper's
                          spans not found in its PDF (the extraction is unreliable); a file named STOP in the run folder (touch it to halt before the next stage).
                          A halt cancels any batch job still running.
  The cap covers calls made by this runner. Google AI Studio and OpenAI also allow a monthly limit per project: set one as a second fence.
Standard mode is for pilots and when someone is waiting (full price); batch mode is about half price and takes minutes to hours (up to 24 h).
Outputs (not in the public repo): pipeline/runs/<run_id>/{manifest.json, calls.jsonl, responses/, <citekey>/{picost.json, review.md, highlights/}}"""
import argparse, hashlib, json, os, platform, re, sys, time
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, llm_batch as L, pdf_pages as pp, lives_stages as S, pirdot as PX
import transformed_copy as TC
import table_cells_check as TCC
import fitz

import config as C
LIM = C.PIPE['limits']; TOK = C.PIPE['tokens']
MAX_PAPERS = LIM['max_papers']; CAP = LIM['cap_usd']; OVERRUN = LIM['overrun_factor']; MAX_SPAN_MISS = LIM['max_span_miss']   # all from pipeline/config/pipeline.json
TOK_PER_PAGE = TOK['per_page_input']   # input tokens per PDF page (measured on the 27 seed PDFs and billed calls)
MAX_FINDINGS = LIM['worst_case_findings_per_paper']   # planning number for output budgets only; there is no cap on findings (JP, 2026-11-25)
STAGE_MODEL = {'picost': C.ROLES['extract'], 'recheck': C.ROLES['recheck'], 'adjudicate': C.ROLES['adjudicate']}   # roles in pipeline/config/models.json
STAGE_PROMPT = {'picost': 'pipeline/prompts/pirdot-v2.md', 'recheck': 'pipeline/prompts/recheck-v4.md', 'adjudicate': 'pipeline/prompts/adjudicate-v2.md'}
def max_out(stage, n=0):   # n = pages for picost, flagged or disputed findings for recheck and adjudicate
    """Output plus thinking budget (max tokens) per request, from pipeline/config/pipeline.json. Measured on real runs: Neon 27,317 tokens for 10 pages and 12 findings (about 11,000 visible,
    16,000 thinking); Sol about 670 per flagged finding; Opus about 226 per dispute plus a thinking floor (it ran out at 1,450 on one dispute). Beyond 10 pages the picost growth is an extrapolation."""
    lim = C.max_output(C.role_model(STAGE_MODEL[stage]), batch=True)   # never above what the model allows (JP, 2026-11-27: no paper is cut off)
    if stage == 'picost': t = TOK['picost']; return min(lim, t['max'], t['base'] + t['per_page'] * max(n, 10))
    t = TOK[stage]; return min(lim, t['max'], t['base'] + t['per_finding'] * max(n, 1))
STAGE_MAX_OUT = {'picost': max_out('picost', 20), 'recheck': max_out('recheck', MAX_FINDINGS), 'adjudicate': max_out('adjudicate', MAX_FINDINGS)}   # worst case, used by the dry run
VAULT = cl.VAULT; RUNS = cl.RUNS
now = lambda: datetime.now(timezone.utc).isoformat(timespec='seconds')
sha = lambda b: hashlib.sha256(b).hexdigest()


Halt = S.Halt
GEM_FILES = {}   # PDFs already uploaded to the Gemini File API in this process


# ---------------------------------------------------------------- manifest
class Manifest:
    def __init__(self, run_id, d=None):
        import threading; self.lock = threading.RLock(); self.gem_files = GEM_FILES; self.dir = RUNS / run_id; self.path = self.dir / 'manifest.json'; self.dir.mkdir(parents=True, exist_ok=True)
        self.m = json.loads(self.path.read_text()) if self.path.exists() else d
        os.environ.setdefault('LIVES_TAPE', str(self.dir / 'tape.jsonl'))   # every model answer of this run, for replay_run.py (JP, 2026-12-18)
    def save(self):
        with self.lock: tmp = self.path.with_suffix('.tmp'); tmp.write_text(json.dumps(self.m, indent=1, ensure_ascii=False, default=str), encoding='utf-8'); tmp.replace(self.path)   # atomic
    def event(self, msg):
        self.m.setdefault('events', []).append({'t': now(), 'msg': msg}); print(msg, flush=True); self.save()


def environment():
    import importlib.metadata as md
    pk = {}
    for n in ('anthropic', 'openai', 'pymupdf'):
        try: pk[n] = md.version(n)
        except Exception: pk[n] = None
    here = Path(__file__).resolve().parent
    return {'python': platform.python_version(), 'platform': platform.platform(), 'packages': pk,
            'scripts_sha256': {f: sha((here / f).read_bytes())[:16] for f in ('lives_run.py', 'llm_batch.py', 'call_logger.py', 'pdf_pages.py', 'picost_guard.py')},
            'prompts_sha256': {Path(p).name: sha((VAULT / p).read_bytes())[:16] for p in STAGE_PROMPT.values()}, 'seed': L.SEED, 'sampling': L.SAMPLING}


def snapshot_code(run_dir):
    """Save the code, config and prompts this run uses as run_dir/code_snapshot.zip, so replay_run.py can rebuild the run with the code of that day
    (JP, 2026-12-18). Returns what the manifest records: file, SHA-256, the GitHub commit (origin/main) and the files that differ from it."""
    import zipfile
    P = VAULT / 'pipeline'; files = [f for f in sorted((P / 'scripts').glob('*.py'))] + [f for f in sorted((P / 'config').rglob('*')) if f.is_file() and '.pre-' not in f.name and f.name != '.DS_Store' and f.stat().st_size < 2e6] + sorted((P / 'prompts').glob('*.md'))
    z = Path(run_dir) / 'code_snapshot.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for f in files: zf.write(f, str(f.relative_to(VAULT)))
    off = [str(f.relative_to(VAULT)) for f in files if cl.repo_status(f)['prompt_state'] != 'committed']
    return {'snapshot': z.name, 'sha256': sha(z.read_bytes()), 'files': len(files), 'github_commit': cl._git(['rev-parse', cl.REPO_REF], cl.REPO) or None, 'files_not_on_github': off}


# ---------------------------------------------------------------- helpers
def ex(p): return str(Path(p).expanduser())   # manifests store ~ instead of the home folder


def slug(p): return re.sub(r'[^A-Za-z0-9]+', '-', Path(p).stem).strip('-')[:48] or 'paper'


def preflight(pdf):
    doc = fitz.open(pdf); n = len(doc); chars = [len(pp.page_text(doc[i])) for i in range(n)]; pm = pp.page_map(doc); doc.close()
    return {'pages': n, 'chars_per_page': round(sum(chars) / max(n, 1)), 'text_layer': sum(chars) / max(n, 1) >= 200, 'page_map': pm, 'printed_page_source': pm[0]['source'] if pm else None, 'size_mb': round(Path(pdf).stat().st_size / 1e6, 2)}


def slice_pdf(pdf, pages, out, around=1, limit=0.5):
    """An excerpt of the PDF: the cited pages plus `around` neighbours on each side. Sol and Opus read only these pages (cheaper, and the long papers of the seed set run to 60 pages);
    returns (path, original page numbers) or (pdf, None) when the excerpt would be more than `limit` of the paper."""
    d = fitz.open(pdf); n = len(d); keep = sorted({q for pg in pages if pg for q in range(max(1, pg - around), min(n, pg + around) + 1)})
    if not keep or len(keep) > limit * n: d.close(); return pdf, None
    o = fitz.open()
    for q in keep: o.insert_pdf(d, from_page=q - 1, to_page=q - 1)
    o.save(out); o.close(); d.close(); return out, keep


def supp_note(p):
    if not p.get('supplements'): return ''
    n = p['main_pages']; out = f"\nPDF pages 1 to {n} are the paper. "
    for s_ in p['supplements']: out += f"PDF pages {n + 1} to {n + s_['pages']} are supplementary material ({s_['file']}); say 'Supplement' in the locator for evidence from them. "; n += s_['pages']
    return out


def excerpt_note(keep): return '' if not keep else '\nThis PDF is an excerpt. Its pages, in order, are original PDF pages ' + ', '.join(map(str, keep)) + '; use the ORIGINAL page numbers in your answer.'


def find_supplements(pdf):
    """Supplementary files of a PDF: '<name> - supplement*.pdf' or '<name> - appendix*.pdf' in the same folder, and the PDFs in the folder '<name> - Supplementary'."""
    pdf = Path(pdf); out = []
    for x in sorted(pdf.parent.glob('*.pdf')):
        n = x.stem.lower()
        if x != pdf and any(n.startswith(pdf.stem.lower() + ' - ' + w) for w in ('supplement', 'appendix', 'supplementary')): out.append(x)
    sd = pdf.parent / f'{pdf.stem} - Supplementary'   # the folder find_supp_mat.py fills ("Author - Year - Supplementary - n.pdf"); only its PDFs are read, other files stay as they are
    if sd.is_dir(): out += sorted(f for f in sd.glob('*.pdf') if not f.name.startswith('.'))
    return out


def combine_pdfs(main, supps, out):
    """One PDF: the paper, then each supplementary file; returns the page count of the paper and of each supplement."""
    o = fitz.open(); spans = []
    for f in [main] + list(supps):
        d = fitz.open(f); o.insert_pdf(d); spans.append((Path(f).name, len(d))); d.close()
    Path(out).parent.mkdir(parents=True, exist_ok=True); o.save(out); o.close(); return spans


def parse_json(text):
    t = text.strip(); t = re.sub(r'^```(?:json)?|```$', '', t, flags=re.M).strip(); i, j = t.find('{'), t.rfind('}')
    return json.loads(t[i:j + 1])


def pagemap_text(pm): return '; '.join(f"PDF page {r['pdf']} = printed page {r['printed']}" for r in pm[:80])


def est_tokens(r): return (len(r.system) + len(r.text)) / 3.5 + (TOK_PER_PAGE[L.provider_of(r.model)] * fitz.open(r.pdf).page_count if r.pdf else 0)


EXPECT_OUT = TOK['expected_share_used']   # expected share of the output budget actually used (the picost budget is sized close to need: 27,317 of 32,000 in the test)


def stage_cost(reqs, batch):
    worst = expected = 0.0
    for r in reqs:
        tin = est_tokens(r); pi, po = L.PRICE[r.model]; d = L.BATCH_DISCOUNT if batch else 1; fr = EXPECT_OUT.get(r.id.split('__')[-1], 0.7)
        worst += (tin * pi + r.max_tokens * po) / 1e6 * d; expected += (tin * pi + fr * r.max_tokens * po) / 1e6 * d
    return worst, expected


def digits_text(f):
    t = ' '.join([str(f.get('statement', ''))] + [str(x.get('text', '')) for x in f.get('spans', [])] + [str(n.get('value', '')) for n in f.get('numbers', [])])
    return {norm_num(x) for x in re.findall(r'-?\d*\.?\d+', t.replace(',', ''))}


def conflict(a, b):
    """True when the second reading (Sol) has a number that the first (Neon) lacks everywhere (numbers, statement, spans). A first-reader-only number (for example a sample
    size Sol left out) is not a conflict: the first real test counted every finding as a disagreement because Neon listed one more number than Sol, and Opus sided with Neon every time."""
    na = {norm_num(n.get('value')) for n in a.get('numbers', [])}; nb = {norm_num(n.get('value')) for n in b.get('numbers', [])}
    return any(x not in digits_text(a) for x in nb - na)   # the second reader found a value the first does not have: a different value or one the first missed. A number only the first reader has is not a conflict here: it was already checked to be on the PDF page


def norm_num(v):
    s = str(v).replace('−', '-').replace(',', '').replace('%', '').replace(' ', '').lower(); m = re.search(r'-?\d*\.?\d+', s); return m.group(0).lstrip('0') or '0' if m else s


# ---------------------------------------------------------------- requests per stage
def recheck_line(f, pages):
    """One finding of a recheck request (prompts/recheck-v4.md; JP, 2026-12-12): id, the first reader's statement, its metrics (PX.metrics_text), its numbers list
    (value, table or figure, row, column, PDF page) and the pages to look at. Before v4 only the metrics were sent; for 36 of 134 findings rechecked in the
    numbers redo of 2026-12-12 they were 'Not reported', and all 22 'not found' answers came from those (Shereefdeen 2025 EVD F24, Woelfle 2024 EVD F1).
    The fixed instructions are the system prompt, sent before the PDF and this text, so a provider's prompt cache can reuse them when they are long enough (OpenAI needs 1,024 tokens; recheck-v4 is about 800, so 0 were cached in numbers redo 2). Statement and numbers list are sent whole."""
    ns = [{k: n.get(k) for k in ('value', 'unit', 'table_or_figure', 'row', 'column', 'pdf_page') if n.get(k) not in (None, '')} for n in f.get('numbers', [])]
    return (f"- {f['id']}: statement: {f.get('statement', '')}; metrics: {PX.metrics_text(f)[:200]}; numbers: {json.dumps(ns, ensure_ascii=False)}; "
            f"section: {f.get('section', '')}; look at PDF pages {pages}")


def build(stage, M, run):
    P = M.m['papers']; reqs = []; system = (VAULT / STAGE_PROMPT[stage]).read_text(encoding='utf-8')
    q = f"\nReview-level question (context only; the paper's own questions come first): {M.m['question']}\n" if M.m.get('question') else ''
    for ck, p in P.items():
        if p.get('failed'): continue
        if stage == 'picost':
            if 'picost' in p.get('stages', {}): continue   # already extracted: a resume skips this paper. A paper marked failed (the line above) is also skipped on every resume; it is not retried (see docs, section Failed paper)
            reqs.append(L.Req(f'{ck}__picost', STAGE_MODEL[stage], f"{q}Pages: give every page as the PDF page (position in the file, first page = 1), never a printed page number. {supp_note(p)}\nExtract the findings now.", system, ex(p['pdf']), M.m.get('extract_effort', 'high'), max_out('picost', p['preflight']['pages'])))
        elif stage == 'recheck':
            fl = [f for f in p.get('flagged', [])]
            if not fl or p.get('stages', {}).get('recheck', {}).get('status') == 'done': continue   # a finished recheck is not paid for twice on resume
            ps = json.loads((run / ck / 'picost.json').read_text())
            lines = []
            for f in ps['findings']:
                if f['id'] in fl:
                    pages = sorted({s.get('pdf_page') for s in f.get('spans', []) if s.get('pdf_page')} | {n.get('pdf_page') for n in f.get('numbers', []) if n.get('pdf_page')})
                    lines.append(recheck_line(f, pages))
            pgs = sorted({s.get('pdf_page') for f in ps['findings'] if f['id'] in fl for s in f.get('spans', [])} | {n.get('pdf_page') for f in ps['findings'] if f['id'] in fl for n in f.get('numbers', [])}); sp, keep = slice_pdf(ex(p['pdf']), pgs, str(run / ck / 'slice_recheck.pdf'))
            reqs.append(L.Req(f'{ck}__recheck', STAGE_MODEL[stage], f"Pages: give every page as the PDF page (position in the file, first page = 1), never a printed page number. {excerpt_note(keep)}\nFindings to extract independently:\n" + '\n'.join(lines), system, sp, 'high', max_out('recheck', len(fl))))
        elif stage == 'adjudicate':
            dis = p.get('disagreements', [])
            if not dis or p.get('stages', {}).get('adjudicate', {}).get('status') == 'done': continue
            ps = {f['id']: f for f in json.loads((run / ck / 'picost.json').read_text())['findings']}; rc = {f['id']: f for f in p.get('recheck', {}).get('findings', [])}
            blob = json.dumps([{'id': i, 'reader_A': {k: ps[i].get(k) for k in ('statement',) + PX.FIELDS + ('numbers', 'spans')}, 'reader_B': rc.get(i)} for i in dis], ensure_ascii=False)
            pgs = sorted({s.get('pdf_page') for i in dis for s in ps[i].get('spans', [])} | {s.get('pdf_page') for i in dis for s in (rc.get(i) or {}).get('spans', [])}); sp, keep = slice_pdf(ex(p['pdf']), pgs, str(run / ck / 'slice_adjudicate.pdf'))
            reqs.append(L.Req(f'{ck}__adjudicate', STAGE_MODEL[stage], f"Pages: give every page as the PDF page (position in the file, first page = 1), never a printed page number. {excerpt_note(keep)}\nFindings in dispute:\n{blob}", system, sp, 'high', max_out('adjudicate', len(dis))))
    return reqs


# ---------------------------------------------------------------- local stage: spans
NUM_IN_TEXT = re.compile(r'(?<![A-Za-z0-9.\-])-?\d+(?:[.,]\d+)*%?(?![A-Za-z0-9]|-[A-Za-z])')   # numbers in running text; skips the digits inside names such as GPT-4, PRECIS-2, o3-mini and 5-shot
NUM_IN_LIST = re.compile(r'\d+(?:\.\d+)?')
LABEL_WORD = re.compile(r'(?:Rater|Reviewer|Annotator|Expert|Run|Round|Table|Tables|Figure|Fig\.?|Step|Prompt|Version|Study|Experiment|Condition|Group|Persona|Level|Stage|Phase|Task|Set|Section|Appendix|Item|Question|Q|F|RQ|Abstract)\s*$')


def _num(t):
    try: return float(t.replace(',', '').rstrip('%'))
    except ValueError: return None


def numbers_list_gaps(f):
    """JP, 2026-11-26: every number written in a finding's statement must have an entry in the finding's Numbers list, and that entry must say where the number sits. Returns {'missing': [numbers with no list entry], 'no_location': [numbers whose entry has no table, figure or page]}. Years are skipped; a percent may be listed as a fraction (89% and 0.89 match)."""
    entries = []
    for n in f.get('numbers', []):
        vals = {v for v in (_num(t) for t in NUM_IN_LIST.findall(str(n.get('value', '')) + ' ' + str(n.get('label', '')))) if v is not None}
        loc = bool(str(n.get('table_or_figure', '')).strip() or n.get('pdf_page') or str(n.get('printed_page', '')).strip())
        entries.append((vals, loc))
    missing = []; noloc = []
    st_ = f.get('statement', '')
    for m_ in NUM_IN_TEXT.finditer(st_):
        t = m_.group(0)
        if re.fullmatch(r'(19|20)\d\d', t): continue
        if LABEL_WORD.search(st_[:m_.start()]): continue   # "Human Rater 1", "Table 2", "Round 3": a label, not a result
        v = _num(t)
        if v is None: continue
        hit = [loc for vals, loc in entries if any(abs(v - x) < 1e-9 or abs(v / 100 - x) < 1e-9 or abs(v * 100 - x) < 1e-9 for x in vals)]
        if not hit: missing.append(t)
        elif not any(hit): noloc.append(t)
    return {'missing': sorted(set(missing)), 'no_location': sorted(set(noloc))}


def repair_and_fix_pages(f, doc, pmap):
    """JP, 2026-11-26: errors the model keeps making are corrected by code, not flagged. (1) A quote that is not in the PDF text is replaced by the PDF's own words when at least 90% of its letters and digits match one stretch of one page ('repaired'; the model's wording is kept in text_model). (2) Every span gets the page where its words were found, and every page gets its printed number from the page map, so the model's page numbers are never trusted. (3) A number whose value is not on its cited page moves to the one page that has it (the finding's own pages first). Each span records how exactly it matches: exact, letters_digits, repaired or not_found."""
    pnorm = pp._norms(doc)[0]; mapping = {e['pdf']: e['printed'] for e in pmap}; span_pages = set()
    for s in f.get('spans', []):
        txt = s.get('text', ''); r = pp.find_quote(doc, txt); s['match'] = 'not_found'
        if not r['found']:
            rep = pp.repair_quote(doc, txt, s.get('pdf_page'))
            if rep and pp.find_quote(doc, rep['text'])['found']: s['text_model'] = txt; s['text'] = rep['text']; r = pp.find_quote(doc, rep['text']); s['match'] = 'repaired'
        if r['found']:
            if s['match'] != 'repaired': s['match'] = pp.match_level(doc, s['text'], r['pages'][:1])
            if s.get('pdf_page') and s['pdf_page'] not in r['pages']: s['model_pdf_page'] = s['pdf_page']; s['page_corrected'] = True
            s['pdf_page'] = r['pages'][0]; s['printed_page'] = mapping.get(s['pdf_page']); span_pages.add(s['pdf_page'])
    for n in f.get('numbers', []):
        toks = [t for t in re.findall(r'\d+(?:[.,]\d+)?', str(n.get('value', ''))) if len(re.sub(r'\D', '', t)) >= 2]; pg = n.get('pdf_page')
        if toks and pnorm:
            k = pp.norm(toks[0]); has = [i + 1 for i, t in enumerate(pnorm) if k and k in t]
            if has and (not pg or pg not in has):
                cand = [x for x in has if x in span_pages] or has
                if len(cand) == 1: n['model_pdf_page'] = pg; n['pdf_page'] = cand[0]; n['page_corrected'] = True
        if n.get('pdf_page'): n['printed_page'] = mapping.get(n['pdf_page'], n.get('printed_page'))


def stage_spans(M, run):
    P = M.m['papers']
    for ck, p in P.items():
        if p.get('failed') or 'picost' not in p.get('stages', {}): continue
        out = run / ck; hl = out / 'highlights'; hl.mkdir(parents=True, exist_ok=True); ps = json.loads((out / 'picost.json').read_text()); doc = fitz.open(ex(p['pdf'])); flagged = {}; total = miss = 0; ptxt = ' '.join(pp.norm(pp.page_text(doc[i])) for i in range(len(doc)))
        pmap = p['preflight']['page_map']
        TCC._CACHE.clear(); tc = TC.load(ck, p)   # cell-check cache is keyed by id(doc), which a new document can reuse; transformed copy (plan step A4, JP, 2026-12-11): a quote or number missing from the PDF text layer counts as found if the copy has it; None when the paper has no copy for this PDF, and then nothing below changes
        for f in ps.get('findings', []):
            repair_and_fix_pages(f, doc, pmap)
            why = []; regs = {}
            if f.get('confidence', 'high') == 'low': why.append('low_confidence')
            if M.m.get('flag_medium') and f.get('confidence') == 'medium': why.append('medium_confidence')
            pgs = {s.get('pdf_page') for s in f.get('spans', []) if s.get('pdf_page')} | {n.get('pdf_page') for n in f.get('numbers', []) if n.get('pdf_page')}
            if len(pgs) > 1: why.append('multi_page')   # judged from the pages actually cited: the first real test showed Neon's own multi_page flag was true for 24 of 29 single-page findings, which cost $0.64 in needless rechecks
            elif f.get('multi_page'): f['model_says_multi_page_but_one_page'] = True
            if not p['preflight']['text_layer']: why.append('no_text_layer')
            for k, s in enumerate(f.get('spans', [])):
                total += 1; r = pp.find_quote(doc, s.get('text', ''))
                s['found'] = r['found']; s['pages_found'] = r['pages']
                if not r['found'] and tc and TC.find_quote(tc, s.get('text', ''))['found']:   # only the transformed copy has it: found, page from the A3 map, flag found_in_transformed_copy_only
                    tq = TC.find_quote(tc, s['text'], hint_page=s.get('pdf_page')); s['found'] = True; s['found_in'] = 'transformed_copy_only'; s['pages_found'] = tq['pages']; why.append('found_in_transformed_copy_only')
                    if tq['pages'] and s.get('pdf_page') not in tq['pages']: s['model_pdf_page'] = s.get('pdf_page'); s['pdf_page'] = tq['pages'][0]; s['printed_page'] = {e['pdf']: e['printed'] for e in pmap}.get(s['pdf_page']); s['page_corrected'] = True
                    continue
                if not r['found']: miss += 1; why.append('span_not_found'); continue
                page = doc[r['pages'][0] - 1]; rects = pp.locate_rects(page, s['text']); s['bbox'] = [[round(x, 1) for x in (q.x0, q.y0, q.x1, q.y1)] for q in rects]
                if rects: regs.setdefault(r['pages'][0], []).extend(s['bbox'])
                if rects:
                    pg = fitz.open(ex(p['pdf']))[r['pages'][0] - 1]
                    for q in rects: a = pg.add_highlight_annot(q); a.set_colors(stroke=pp.HIGHLIGHT['EVD']); a.update()
                    pg.get_pixmap(dpi=120).save(str(hl / f"{f['id']}_s{k + 1}_p{r['pages'][0]}.png"))
            if len(regs) > 1:   # evidence over a page break: one merged screenshot, pieces stacked with a thin white gap
                m = pp.merge_regions(ex(p['pdf']), sorted(regs.items()), str(hl / f"{f['id']}_merged_p{'-'.join(map(str, sorted(regs)))}.png"), dpi=150); f['merged_screenshot'] = Path(m['out']).name if m.get('ok') else None
            for n in f.get('numbers', []):   # loosened (JP, 2026-11-25): look at each number inside the value, ignore single digits, and flag only if fewer than half of them are anywhere in the PDF text
                toks = [t for t in re.findall(r'\d+(?:[.,]\d+)?', str(n.get('value', ''))) if len(re.sub(r'\D', '', t)) >= 2]
                kind, _lab = TCC.label_kind(n.get('table_or_figure'))
                for k_ in ('image_check', 'figure_value', 'cell_match', 'cell_text', 'cell_check', 'found_elsewhere', 'statement_check', 'image_check_result'): n.pop(k_, None)   # a rerun (numbers redo) starts from a clean entry
                nc = TCC.non_cell_label(n) if kind else None
                if nc:   # a caption, header, footnote, total, 'all rows' or 'not reported' label, or no row and no column (JP, 2026-12-12; the rule is table_cells_check.non_cell_label): no cell check, no image check; the statement check (stage 9, numbers_on_pages.check) looks for the value on the cited pages
                    n['statement_check'] = nc
                    if toks and sum(1 for t in toks if pp.norm(t) in ptxt) / len(toks) < 0.5 and not (tc and sum(1 for t in toks if pp.norm(t) in ptxt or TC.number_pages(tc, t) is not None) / len(toks) >= 0.5): why.append('number_not_in_pdf_text')
                    continue
                if toks and sum(1 for t in toks if pp.norm(t) in ptxt) / len(toks) < 0.5:
                    if tc and sum(1 for t in toks if pp.norm(t) in ptxt or TC.number_pages(tc, t) is not None) / len(toks) >= 0.5:
                        n['found_in'] = 'transformed_copy_only'; n['transformed_copy_pages'] = sorted({x for t in toks for x in (TC.number_pages(tc, t) or [])}); why.append('found_in_transformed_copy_only')
                    elif kind == 'figure': n['figure_value'] = True; n['image_check'] = 'figure'; why.append('figure_value')   # change 4 (JP, 2026-12-11): a value read off a figure is not in a text layer by nature; stage 9 looks for it on the whole-figure crop (numbers_on_pages.image_check)
                    else: why.append('number_not_in_pdf_text')
                if kind == 'table':   # changes 1 and 2 (JP, 2026-12-11): the named cell of the named table, in the PDF, else in the transformed copy's table with the same label
                    cc = TCC.cell_check(doc, n, tc); n['cell_match'] = cc['match']; n['cell_text'] = cc.get('cell'); n['cell_check'] = {k: v for k, v in cc.items() if k != 'cell'}
                    if cc['match'] is False: n['found_elsewhere'] = bool(toks) and all(pp.norm(t) in ptxt for t in toks); why.append('number_not_in_named_cell')
                    if cc['match'] == 'not_located': why.append('table_cell_not_located')   # visible flag (JP, 2026-12-12): the named row or column was not found, so the cell was not checked
                    if cc['match'] is not True: n['image_check'] = 'table'   # JP addition, 2026-12-11: what the cell lookup leaves goes to the Liquid check on the whole-table crop in stage 9
            gaps = numbers_list_gaps(f); f['numbers_list_gaps'] = gaps
            if gaps['missing']: why.append('number_not_in_numbers_list')
            if gaps['no_location']: why.append('numbers_list_entry_without_location')
            f['flags'] = sorted(set(why))
            if why: flagged[f['id']] = f['flags']   # every flag, found_in_transformed_copy_only included, still sends the finding to the recheck stage (2026-12-11: kept as before until JP decides otherwise)
        qmiss = 0
        for kind, key_ in (('questions', 'original_wording'), ('claims', None), ('caveats', None)):   # the quotes behind the questions, claims and caveats must be in the PDF too
            for it in ps.get(kind, []):
                qt = it.get(key_) if key_ else (it.get('span') or {}).get('text', '')
                r_ = pp.find_quote(doc, qt) if qt else {'found': False, 'pages': []}; it['match'] = 'not_found'
                if qt and not r_['found']:
                    rep = pp.repair_quote(doc, qt, it.get('pdf_page') or (it.get('span') or {}).get('pdf_page'))
                    if rep and pp.find_quote(doc, rep['text'])['found']:
                        r_ = pp.find_quote(doc, rep['text']); it['match'] = 'repaired'; it['text_model'] = qt
                        if key_: it[key_] = rep['text']
                        else: (it.get('span') or {})['text'] = rep['text']
                if qt and not r_['found'] and tc:
                    tq = TC.find_quote(tc, it.get(key_) if key_ else (it.get('span') or {}).get('text', ''))
                    if tq['found']: r_ = {'found': True, 'pages': tq['pages']}; it['match'] = 'transformed_copy_only'; it['found_in'] = 'transformed_copy_only'
                if r_['found'] and it['match'] not in ('repaired', 'transformed_copy_only'): it['match'] = pp.match_level(doc, it.get(key_) if key_ else it['span']['text'], r_['pages'][:1])
                it['found'] = bool(r_['found']); qmiss += 0 if it['found'] else 1
                pgq = it.get('pdf_page') or (it.get('span') or {}).get('pdf_page') or (r_['pages'][0] if r_['pages'] else None)
                if pgq: it['pdf_page'] = pgq; it['printed_page'] = {e['pdf']: e['printed'] for e in pmap}.get(pgq, it.get('printed_page'))
        p['quotes_not_found_other'] = qmiss
        doc.close(); (out / 'picost.json').write_text(json.dumps(ps, indent=1, ensure_ascii=False), encoding='utf-8')
        p['flagged'] = sorted(flagged); p['span_miss_rate'] = round(miss / max(total, 1), 3); p['stages']['spans'] = {'status': 'done', 'spans': total, 'not_found': miss, 'flagged': len(flagged)}
        M.event(f"[{ck}] spans: {total} checked, {miss} not found, {len(flagged)} of {len(ps.get('findings', []))} findings flagged")
        if total and miss / total > MAX_SPAN_MISS: raise Halt(f'{ck}: {miss} of {total} spans not found in the PDF (over {MAX_SPAN_MISS:.0%}): the extraction is unreliable')


# ---------------------------------------------------------------- remote stage
def stop_file(M): return (M.dir / 'STOP').exists()


def run_stage(stage, M, mode):
    run = M.dir; reqs = build(stage, M, run); st = M.m['stage_log'].setdefault(stage, {})
    if st.get('status') == 'done': return
    if not reqs: st.update(status='done', note='nothing to do'); M.event(f'stage {stage}: nothing to do'); return
    batch = mode == 'batch'; worst, expected = stage_cost(reqs, batch)
    if 'job' not in st:   # fresh submission
        if stop_file(M): raise Halt('STOP file present')
        if M.m['spent_usd'] + worst > M.m['cap_usd']: raise Halt(f"stage {stage}: spent ${M.m['spent_usd']:.2f} + worst case ${worst:.2f} would pass the ${M.m['cap_usd']:.2f} cap; nothing was submitted")
        st.update(model=STAGE_MODEL[stage], mode=mode, requests=len(reqs), est_expected_usd=round(expected, 3), est_worst_usd=round(worst, 3), started=now()); M.save()
        M.event(f"stage {stage}: {len(reqs)} request(s) to {STAGE_MODEL[stage]} ({mode}); expected ${expected:.2f}, worst case ${worst:.2f}; spent so far ${M.m['spent_usd']:.2f} of ${M.m['cap_usd']:.2f}")
        up = L.upload_pdfs(reqs, GEM_FILES)
        if up: M.m.setdefault('gemini_files', []).extend(up); M.save(); M.event(f'{len(up)} PDF(s) sent through the Gemini File API')
        if batch:
            job = L.submit_batch(reqs); st['job'] = job; M.save(); M.event(f"stage {stage}: batch job {job['id']} submitted")
        else:
            res = L.run_standard(reqs); st['job'] = {'provider': L.provider_of(STAGE_MODEL[stage]), 'id': 'standard', 'ids': {r.id: r.id for r in reqs}, 'results': {k: vars(v) for k, v in res.items()}}; M.save()
    job = st['job']
    strag = S.wait_jobs(M, [job]) if job['id'] != 'standard' else False   # a batch job: wait; stragglers are cancelled after the grace period and go to human review
    if job['id'] != 'standard' and not strag and L.poll_batch(job) == 'failed': raise Halt(f"stage {stage}: batch job {job['id']} failed or expired")
    first = {k: L.Res(**v) for k, v in job['results'].items()} if job['id'] == 'standard' else L.fetch_batch(job)
    results = S.cutoff_ladder(M, stage, reqs, first, mode)   # JP, 2026-11-27: a cut-off request is retried at medium effort, then in standard mode; the retries are paid and logged by their own stages (<stage>_cut1, <stage>_cut2)
    actual = 0.0; failed = 0; held = 0; toks = {'tokens_in': 0, 'tokens_out': 0, 'cached_tokens': 0}
    for r in reqs:
        x = first[r.id]; ck = r.id.split('__')[0]; c = L.cost(r.model, x.tin, x.tout, batch); actual += c   # cost of the first round only
        toks['tokens_in'] += x.tin; toks['tokens_out'] += x.tout; toks['cached_tokens'] += x.cache_read   # cached_tokens: input tokens the provider says it served from its prompt cache (counted in tokens_in at the full price)
        cl.record(M.m['run_id'], stage, r.model, STAGE_PROMPT[stage], provider=L.provider_of(r.model), citekey=ck, effort=r.effort, tokens_in=x.tin, tokens_out=x.tout, latency_s=None, output_text=x.text or None, notes=f"mode={mode}; cost_usd={c:.4f}; finish={x.finish}; err={x.err}", model_version=getattr(x, 'model_version', None) or None)
        p = M.m['papers'][ck]; x = results[r.id]   # the result after the ladder
        try:
            if not x.ok or S.is_cut(x): raise ValueError(f'request not completed ({x.finish} {x.err})')
            data = parse_json(x.text)
            if stage == 'picost':
                (run / ck).mkdir(exist_ok=True); (run / ck / 'picost.json').write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding='utf-8'); p['stages']['picost'] = {'status': 'done', 'findings': len(data.get('findings', [])), 'tokens_in': x.tin, 'tokens_out': x.tout, 'cost_usd': round(c, 4)}
            elif stage == 'recheck':
                p['recheck'] = data; ps = {f['id']: f for f in json.loads((run / ck / 'picost.json').read_text())['findings']}; dis = []
                for f in data.get('findings', []):
                    if conflict(ps.get(f['id'], {}), f) or not f.get('found', True): dis.append(f['id'])
                p['disagreements'] = dis; p['stages']['recheck'] = {'status': 'done', 'rechecked': len(data.get('findings', [])), 'disagree': len(dis), 'cost_usd': round(c, 4)}
            elif stage == 'adjudicate':
                p['adjudication'] = data; p['unsure'] = [a['id'] for a in data.get('adjudications', []) if a.get('verdict') in ('unsure', 'neither')]; p['stages']['adjudicate'] = {'status': 'done', 'unsure': len(p['unsure']), 'cost_usd': round(c, 4)}
        except Exception as e:
            if str(x.err).startswith('needs JP'): held += 1; p['needs_jp'] = True; p['failed'] = f'needs JP: {stage} output cut off after every retry ({x.finish})'; M.event(f"[{ck}] {stage}: {p['failed']}")   # recoverable by JP: not counted as a failed paper
            else: failed += 1; p['failed'] = f'{stage}: {str(e)[:200]}'; M.event(f"[{ck}] {stage} did not complete: {p['failed']}")
    M.m['spent_usd'] = round(M.m['spent_usd'] + actual, 4); st.update(status='done', actual_usd=round(actual, 4), ended=now(), failed=failed, needs_jp=held, **toks); M.save()
    M.event(f"stage {stage}: done, actual ${actual:.3f} (expected ${expected:.3f}); total spent ${M.m['spent_usd']:.2f} of ${M.m['cap_usd']:.2f}")
    if M.m['spent_usd'] > M.m['cap_usd']: raise Halt('spend passed the cap')
    if actual > OVERRUN * expected: raise Halt(f'stage {stage} cost ${actual:.2f}, more than {OVERRUN}x its expected ${expected:.2f}')
    if len(failed_papers(M)) >= 2: raise Halt('two or more papers failed. A resume will skip these papers, not retry them. Look at the events in the manifest, fix the cause, and start a new run for the failed papers')


def failed_papers(M):
    """Papers that failed a stage. A paper stopped with status 'needs JP' (output cut off after every retry) is waiting for JP and is not counted: it does not trigger the 'two or more papers failed' stop."""
    return [ck for ck, p in M.m['papers'].items() if p.get('failed') and not p.get('needs_jp')]


# ---------------------------------------------------------------- final report
def finish(M):
    for ck, p in M.m['papers'].items():
        if p.get('failed'): continue
        ps = json.loads((M.dir / ck / 'picost.json').read_text()); lines = [f"# Review: {ck}", '', f"PDF: {Path(p['pdf']).name} ({p['preflight']['pages']} pages, text layer: {p['preflight']['text_layer']})", '', '## Spot check A (JP): read these first', '']
        adj = {a['id']: a for a in (p.get('adjudication') or {}).get('adjudications', [])}
        for f in ps.get('findings', []):
            tag = f.get('flags', []); a = adj.get(f['id'])
            mark = 'NEEDS JP' if (f['id'] in p.get('unsure', [])) else ('adjudicated: ' + a['verdict'] if a else ('agreed by GPT-6.2 Sol' if f['id'] in p.get('flagged', []) and f['id'] not in p.get('disagreements', []) else 'not flagged'))
            lines.append(f"- **{f['id']}** ({f.get('tier', '?')}) [{mark}] {f.get('statement', '')[:220]} (flags: {', '.join(tag) or 'none'})")
        (M.dir / ck / 'review.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    M.m['status'] = 'awaiting_spot_check_a'; M.event(f"run finished: status awaiting_spot_check_a; spent ${M.m['spent_usd']:.2f} of ${M.m['cap_usd']:.2f}")
    with open(RUNS / 'ledger.jsonl', 'a') as f: f.write(json.dumps({'run_id': M.m['run_id'], 'date': now(), 'mode': M.m['mode'], 'spent_usd': M.m['spent_usd'], 'status': M.m['status'], 'pdf_sha256': [p['sha256'] for p in M.m['papers'].values()]}) + '\n')


def seen_hashes():
    f = RUNS / 'ledger.jsonl'; return {h for l in f.read_text().splitlines() if l.strip() for h in json.loads(l).get('pdf_sha256', [])} if f.exists() else set()


def cleanup_files(M):
    for n in M.m.pop('gemini_files', []): L.gemini_delete(n)   # uploaded PDFs are deleted when the run ends
    M.save()


def halt(M, reason):
    cleanup_files(M)
    for st in M.m['stage_log'].values():
        j = st.get('job')
        if j and j.get('id') != 'standard' and st.get('status') != 'done': M.event(f"cancelling batch job {j['id']}: {L.cancel_batch(j)}")
    M.m['status'] = 'stopped'; M.m['stop_reason'] = reason; M.event(f'STOPPED: {reason}'); sys.exit(2)


# ---------------------------------------------------------------- stops for human review (JP, 2026-11-28; a "gate" in the code is a stop where the run waits for a person)
GATE_TEXT = {'question_merges': ('awaiting_question_merges', 'JP decides the question merges before any node is drafted: see {d}/question_merge_proposals.tsv (if the proposal step failed, compare the questions by hand and approve with --approve question_merges). For each group: python3 question_merges.py --decide QM-nn merge [--wording "..."] or --decide QM-nn separate. Then: python3 lives_run.py --resume {r}'),
             'question_tiers': ('awaiting_question_tiers', 'A human expert decides which questions are primary (shown on LIVES, with the evidence, claims and caveats that connect to them) and which are left out: python3 que_tier.py review {r}. The proposed tiers are also in the Drafts tab of the review workbook (columns Question tier and On LIVES). Then: python3 lives_run.py --resume {r} --approve question_tiers'),
             'link_review': ('awaiting_link_review', 'STOP: a human expert reviews the links between nodes (for example an evidence item that answers a question). Links that Sonnet 5.5 doubted come first. Choose one way: A. In the terminal: python3 link_review.py review {r}  (Enter keeps a link, r removes it, c changes its target, q saves and stops). B. In the sheet: open the tab Links (review) of the review workbook, or the file {d}/link_review.tsv, fill the columns JP: link decision (keep, remove or change), JP: new target id, JP: corrected reason, then run: python3 link_review.py apply {r} SOURCE  (SOURCE is the saved TSV file, or the sheet link, with --gid for the tab). Check progress with: python3 link_review.py status {r}. When every flagged link has a decision, continue with: python3 lives_run.py --resume {r} --approve link_review.'),
             'content_verification': ('awaiting_content_verification', 'JP checks the content of every node that connects to a primary question against the paper before the quality signals run and before any SRC page is drafted (statement, numbers, quote and page, links; the source crops are in {d}/content_verification.html and the sheet is {d}/content_verification.tsv): python3 content_verify.py review {r}  (or fill the TSV and run: python3 content_verify.py apply {r} FILE). Then: python3 lives_run.py --resume {r} --approve content_verification'),
             'node_review': ('awaiting_node_review', 'STOP: a human expert reviews the names of the drafted QUE, CLM, EVD and CVT nodes. The decision models and judges have already checked and restyled them. 1. Open the tab Drafts of the review workbook, or the file {d}/node_name_review.tsv. 2. In the yellow columns write approve or disapprove, and your own wording if you revise a name. 3. Apply the decisions: python3 node_review.py apply {r} FILE.tsv (FILE.tsv is the saved TSV, or the sheet tab downloaded as TSV). 4. Check progress with: python3 node_review.py status {r}. 5. When every node is approved or revised, continue with: python3 lives_run.py --resume {r} --approve node_review. A node that is disapproved without a revision keeps the run stopped.')}


def gate_status(M, name): return (M.m.get('gates') or {}).get(name, {}).get('status')


def open_gate(M, name, note='', manual=False):
    g = M.m.setdefault('gates', {})
    new = name not in g
    if new: g[name] = {'status': 'pending', 'opened': now(), 'note': note, **({'manual': True} if manual else {})}; M.event(f'review stop {name} opened: {note}'); M.save()
    import os, subprocess; _al = os.path.expanduser('~/.config/run-alerts/alarm.sh')   # JP, 2026-12-05: a loud alarm, speech and an urgent phone push when a review stop opens
    if new and os.path.exists(_al) and not os.environ.get('LIVES_OFFLINE'): subprocess.Popen([_al, f'Review stop {name} is ready. Return to your laptop.'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def approve_gate(M, name, by='JP'):
    g = M.m.setdefault('gates', {}).setdefault(name, {'opened': now()}); g.update(status='approved', approved=now(), by=by); M.event(f'review stop {name} approved by {by}'); M.save()


def wait_for_gate(M, name):
    """Stops the run (not a failure: no batch job is running) until the person has approved this review stop. question_merges counts as approved when no merge proposal is waiting for a decision."""
    if name == 'question_merges' and gate_status(M, name) != 'approved' and not (M.m.get('gates') or {}).get(name, {}).get('manual'):
        import question_merges as QM
        if not QM.pending(): approve_gate(M, name, 'no proposal waiting')
    if gate_status(M, name) == 'approved': return
    if name == 'question_tiers':   # JP, 2026-11-30: at a terminal the human expert reviews the proposed tiers now; otherwise the run pauses with the instructions
        import que_tier as QT
        if sys.stdin.isatty():
            print('\nThe proposed question tiers are ready for your review (primary = shown on LIVES; secondary and tertiary stay in the run files and the review workbook).')
            if input('Review them now? [Y/n] ').strip().lower() in ('', 'y', 'yes') and QT.review(M): approve_gate(M, name, 'confirmed in the terminal'); return
        elif QT.all_confirmed(M)[0]: approve_gate(M, name, 'tiers already confirmed'); return
    if name == 'link_review':   # JP, 2026-11-30: a human expert reviews the links, flagged ones first
        import link_review as LRV
        if LRV.all_decided(M)[0]: approve_gate(M, name, 'every flagged link has a decision'); return
        if sys.stdin.isatty():
            print('\nThe links flagged by the models are ready for your review (all links: ' + str(M.dir / 'link_review.tsv') + ').')
            if input('Review the flagged links now? [Y/n] ').strip().lower() in ('', 'y', 'yes') and LRV.review(M): approve_gate(M, name, 'reviewed in the terminal'); return
    if name == 'content_verification':   # JP, 2026-11-30: the human in the loop checks the content before it feeds the next stages
        import content_verify as CV
        if CV.all_verified(M)[0]: approve_gate(M, name, 'every kept node verified'); return
        if sys.stdin.isatty():
            print('\nThe kept nodes are ready for your content check against the paper (source crops: ' + str(M.dir / 'content_verification.html') + ').')
            if input('Check them now? [Y/n] ').strip().lower() in ('', 'y', 'yes') and CV.review(M): approve_gate(M, name, 'verified in the terminal'); return
    status, msg = GATE_TEXT[name]; cleanup_files(M); M.m['status'] = status; M.event(f'PAUSED for review ({name}): a person decides first'); M.save()
    print('\nPAUSED (' + status + '): ' + msg.format(d=M.dir, r=M.m['run_id'])); sys.exit(3)


def unreviewed_batches():
    """Earlier batches whose review JP has not marked done (jp_review is 'pending' or missing). Test runs and superseded batches do not count."""
    out = []
    for d in sorted(RUNS.glob('20??-??-??_batch*')):
        f = d / 'manifest.json'
        if not f.exists(): continue
        m = json.loads(f.read_text())
        if m.get('status') == 'planned' and not m.get('papers'): continue
        if m.get('jp_review', 'pending') == 'pending': out.append(d.name)
    return out


def mark_reviewed(runs, status):
    for r in runs:
        M = Manifest(r)
        if not M.m: print('no such run:', r); continue
        M.m['jp_review'] = status; M.m['jp_review_at'] = now(); M.save(); print(r, '->', status)


def recheck_numbers_list(run):
    """Apply numbers_list_gaps to every finding of a finished run: adds the flags to picost.json and to the manifest, and prints the counts."""
    M = Manifest(run); total = gaps_n = noloc_n = 0; ex = []
    for ck, p in M.m['papers'].items():
        f_ = M.dir / ck / 'picost.json'
        if not f_.exists(): continue
        ps = json.loads(f_.read_text(encoding='utf-8')); fl = set(p.get('flagged', []))
        for f in ps.get('findings', []):
            total += 1; g = numbers_list_gaps(f); f['numbers_list_gaps'] = g; flags = set(f.get('flags', [])) - {'number_not_in_numbers_list', 'numbers_list_entry_without_location'}
            if g['missing']: flags.add('number_not_in_numbers_list'); gaps_n += 1; ex.append((ck.split('-')[0], f['id'], g['missing'][:4]))
            if g['no_location']: flags.add('numbers_list_entry_without_location'); noloc_n += 1
            f['flags'] = sorted(flags)
            if flags: fl.add(f['id'])
        p['flagged'] = sorted(fl); f_.write_text(json.dumps(ps, indent=1, ensure_ascii=False), encoding='utf-8')
    M.save(); print(f'{run}: {total} findings; {gaps_n} have a number in the statement with no Numbers-list entry; {noloc_n} have a listed number without a location')
    for e in ex[:6]: print('  e.g.', e)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('pdfs', nargs='*'); ap.add_argument('--mode', choices=['standard', 'batch'], default='batch', help='batch (default, JP 2026-11-26: standard mode is too expensive) is about half price and slower; standard answers now at full price')
    ap.add_argument('--cap', type=float, default=CAP); ap.add_argument('--question', default=C.PIPE.get('project_question', ''), help='the overarching project question (default: project_question in pipeline.json); every question found in a paper is taken to fit under it. Pass "" to leave it out'); ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--resume'); ap.add_argument('--new-batch', action='store_true', help='with --resume: start a new batch of the same run with a fresh cap (the earlier spend is kept in spent_previous_batches)'); ap.add_argument('--run-id')
    ap.add_argument('--screen', metavar='DATASET', help='a spreadsheet (.xlsx, .csv, .tsv or a Google Sheets link) of candidate papers (title, abstract) with a Seeds tab; the candidates and the PDFs are screened against the seed papers before the run (screen_papers.py)'); ap.add_argument('--screen-seeds', help='the tab of seed papers (default: a tab named like seed, example or include)'); ap.add_argument('--vault-seeds', action='store_true', help='screen against the papers of the vault instead of a Seeds tab'); ap.add_argument('--no-screen', action='store_true', help='do not ask for a screening dataset')
    ap.add_argument('--approve', nargs='+', choices=['question_merges', 'question_tiers', 'node_review', 'link_review', 'content_verification'], metavar='REVIEW', help='with --resume: record JP\'s approval of a review stop (question_merges is approved by deciding every proposal; node_review after the expert review of the drafted nodes)')
    ap.add_argument('--extract-effort', choices=['medium', 'high'], default='high', help='Gemini thinking level for the extraction; use medium for a long, table-heavy paper whose extraction ends with finishReason CONTINUATION (the thinking tokens leave too little room for the answer)'); ap.add_argument('--recheck-numbers-list', metavar='RUN', help='apply the numbers-list check to a finished run (local, free) and print what it finds'); ap.add_argument('--mark-reviewed', nargs='+', metavar='RUN', help='record that JP has reviewed these batches (spot checks A and B, drafts, rework and question groups). Run this only when JP says so'); ap.add_argument('--review-status', choices=['done', 'superseded'], default='done'); ap.add_argument('--waive-review', metavar='REASON', help='start a new batch although an earlier one is not reviewed; only when JP says so, and the reason is recorded in the manifest'); ap.add_argument('--fast', action='store_true', help='standard mode for every stage, and drafting and quality signals at the same time: about 25 minutes for four papers, at about twice the cost'); ap.add_argument('--skip', nargs='*', default=[], choices=['checks', 'draft', 'qs', 'verify', 'qs_export'], help='leave out the later stages'); ap.add_argument('--allow-repeat', action='store_true'); ap.add_argument('--flag-medium', action='store_true', help='also send medium-confidence findings to the independent recheck (more cost, fewer misses)'); a = ap.parse_args()
    cl.load_env()
    if a.recheck_numbers_list: return recheck_numbers_list(a.recheck_numbers_list)
    if a.mark_reviewed: return mark_reviewed(a.mark_reviewed, a.review_status)
    if not a.dry_run and not os.environ.get('LIVES_REPLAY_FROM'):   # JP, 2026-12-18: every prompt a run can send must be on GitHub exactly as it is here, so each call can name the commit of its prompt
        bad = cl.uncommitted_prompts(); lst = '\n'.join(f'  {f}: {st}' for f, st in bad)
        if bad and not a.resume: sys.exit('Refused: these prompts are not on GitHub as they are in the vault. Commit and push them (branch and pull request), then start again:\n' + lst)
        if bad: print('WARNING: the run continues (a resume is not stopped, so a waiting batch job does not expire), but calls with these prompts will be logged without a commit:\n' + lst)
    if a.resume:
        M = Manifest(a.resume)
        if not M.m: sys.exit('no such run')
        mode = M.m['mode']
        M.m['status'] = 'running'; M.m.pop('stop_reason', None)
        for g_ in (a.approve or []):
            if g_ == 'link_review':
                import link_review as LRV; okl, leftl = LRV.all_decided(M)
                if not okl: sys.exit('Refused: these flagged links have no decision yet: ' + ', '.join(leftl[:10]) + '. Run: python3 link_review.py review ' + M.m['run_id'] + ' (or apply the sheet tab with link_review.py apply)')
            if g_ == 'content_verification':
                import content_verify as CV; okc, left_ = CV.all_verified(M)
                if not okc: sys.exit('Refused: these nodes are not verified by a person yet (no decision, or not accurate without a correction): ' + ', '.join(left_[:10]) + '. Run: python3 content_verify.py review ' + M.m['run_id'])
            if g_ == 'question_tiers':
                import que_tier as QT; okq, pend_ = QT.all_confirmed(M)
                if not okq: sys.exit('Refused: the tiers of these papers are not confirmed by a person yet: ' + ', '.join(pend_) + '. Run: python3 que_tier.py review ' + M.m['run_id'])
            if g_ == 'node_review':
                import node_review as NR
                if any((v['node'].get('jp_review') or {}).get('decision') == 'disapproved' for f_ in M.dir.glob('*/drafts.json') for v in json.loads(f_.read_text(encoding='utf-8'))['finals'].values()): sys.exit('Refused: some nodes are disapproved without a revision (node_review.py status).')
            approve_gate(M, g_)
        if a.new_batch:
            M.m.setdefault('spent_previous_batches', []).append({'spent_usd': M.m['spent_usd'], 'ended': now(), 'cap_usd': M.m['cap_usd']}); M.m['spent_usd'] = 0.0; M.m['cap_usd'] = min(a.cap, CAP) if a.cap else CAP; M.save()
    else:
        if not a.pdfs and a.screen:   # screening only: rank the candidates, then stop (download the PDFs of the papers JP includes and start the run)
            import screen_papers as SP; sd_ = RUNS / '_screening' / datetime.now().strftime('%Y-%m-%d_%H%M%S'); SP.run(a.screen, sd_, None, a.screen_seeds, a.vault_seeds); print('Read the result, mark the papers to include, get their PDFs, then start the run with the PDFs.'); return
        if not a.pdfs: ap.error('give 1 to %d PDFs' % MAX_PAPERS)
        if len(a.pdfs) > MAX_PAPERS: sys.exit(f'Refused: {len(a.pdfs)} PDFs. The limit is {MAX_PAPERS} papers per batch.')
        if a.cap > CAP: sys.exit(f'Refused: the cap per batch is ${CAP}; --cap can only lower it.')
        unreviewed = unreviewed_batches()
        if unreviewed and not a.waive_review and not a.dry_run: sys.exit('Refused: JP has not reviewed these earlier batches: ' + ', '.join(unreviewed) + '. Batches of up to ' + str(MAX_PAPERS) + ' papers need JP\'s review (spot checks A and B, the Drafts, EVD rework and Question groups tabs) before more papers are processed. When JP says the review is done, run: lives_run.py --mark-reviewed RUN [RUN ...]')
        if unreviewed and a.waive_review: print('NOTE: starting although these batches are not reviewed (waived by JP: %s): %s' % (a.waive_review, ', '.join(unreviewed)))
        pdfs = [Path(p).expanduser().resolve() for p in a.pdfs]
        for p in pdfs:
            if not p.exists() or p.suffix.lower() != '.pdf': sys.exit(f'Not a PDF: {p}')
        if len({str(p) for p in pdfs}) != len(pdfs): sys.exit('The same PDF is listed twice.')
        papers = {}; seen = seen_hashes(); day = datetime.now().strftime('%Y-%m-%d'); n = 1 + len(list(RUNS.glob(f'{day}_batch*'))); run_id = a.run_id or f'{day}_batch{n:02d}'; mode = 'standard' if a.fast else a.mode
        screening_info = None; ds_ = a.screen   # JP, 2026-11-30: screen the candidates and the given PDFs against seed papers before the first step
        if not ds_ and sys.stdin.isatty() and not a.no_screen and not a.dry_run: ds_ = input('\nScreen candidate papers against seed papers before the run? Give a spreadsheet path or link (.xlsx, .csv, .tsv or a Google Sheet shared by link; a tab named Seeds holds the example papers), or press Enter to skip: ').strip() or None
        if ds_ and not a.dry_run:
            import screen_papers as SP
            c_, res_, th_, seeds_ = SP.run(ds_, RUNS / run_id / 'screening', None, a.screen_seeds, a.vault_seeds); pd_ = SP.screen_pdfs(pdfs, seeds_, th_); screening_info = {'dataset': str(ds_), 'file': str(RUNS / run_id / 'screening' / 'screening.xlsx'), 'pdfs': {p.name: r['decision'] for p, r in zip(pdfs, pd_)}}
            for p, r in zip(pdfs, pd_): print(f"  {p.name}: {r['decision']} ({r['votes']} of 3 models similar to the seed papers)")
            if any(r['decision'] == 'exclude' for r in pd_) and sys.stdin.isatty() and input('Some of these PDFs look unlike the seed papers. Continue anyway? [y/N] ').strip().lower() not in ('y', 'yes'): sys.exit('Stopped after the screening; nothing was processed.')
        for p in pdfs:
            h = sha(p.read_bytes()); ck = slug(p)
            if h in seen and not a.allow_repeat: sys.exit(f'Refused: {p.name} was already processed in an earlier run (same SHA-256). Use --allow-repeat to run it again.')
            if ck in papers: ck = f'{ck}-{h[:6]}'
            entry = {'sha256': h, 'stages': {}}; src = p; supps = find_supplements(p)
            if supps:   # the paper and its supplementary files are read as one PDF
                comb = RUNS / run_id / ck / 'combined.pdf'; sp = combine_pdfs(p, supps, comb); src = comb
                entry['supplements'] = [{'file': n_, 'pages': k} for n_, k in sp[1:]]; entry['main_pages'] = sp[0][1]; entry['supplement_sha256'] = [sha(x.read_bytes())[:16] for x in supps]
                print(f"{p.name}: {len(supps)} supplementary file(s) combined after the paper ({sp[0][1]} + {sum(k for _, k in sp[1:])} pages)")
            entry['pdf'] = str(src).replace(str(Path.home()), '~'); entry['preflight'] = preflight(src); entry['source_pdf'] = p.name; papers[ck] = entry
        M = Manifest(run_id, {'run_id': run_id, 'created_utc': now(), 'status': 'planned', 'screening': screening_info, 'jp_review': 'pending', 'mode': mode, 'cap_usd': a.cap, 'max_papers': MAX_PAPERS, 'overrun_factor': OVERRUN, 'max_span_miss': MAX_SPAN_MISS, 'spent_usd': 0.0,
                              'question': a.question, 'flag_medium': a.flag_medium, 'extract_effort': a.extract_effort, 'models': STAGE_MODEL, 'prompts': STAGE_PROMPT, 'environment': environment(), 'papers': papers, 'stage_log': {}})
        if not a.dry_run: M.m['code'] = snapshot_code(M.dir)   # JP, 2026-12-18: the code of this day, for replay_run.py
        M.save()
    print(f"run {M.m['run_id']}: {len(M.m['papers'])} paper(s), mode {mode}, cap ${M.m['cap_usd']}")
    if a.dry_run:
        batch = mode == 'batch'; tot_w = tot_e = 0.0
        for st in ('picost', 'recheck', 'adjudicate'):
            reqs = []
            for ck, p in M.m['papers'].items():
                reqs.append(L.Req(f'{ck}__{st}', STAGE_MODEL[st], 'x' * 800, (VAULT / STAGE_PROMPT[st]).read_text(encoding='utf-8'), ex(p['pdf']), 'high', max_out('picost', p['preflight']['pages']) if st == 'picost' else STAGE_MAX_OUT[st]))
            w, e = stage_cost(reqs, batch); tot_w += w; tot_e += e; print(f'  {st:11s} {STAGE_MODEL[st]:18s} expected ${e:5.2f}  worst case ${w:5.2f}   (recheck and adjudicate run only for flagged findings; shown for all papers)')
        pg = sum(p['preflight']['pages'] for p in M.m['papers'].values()); n_p = len(M.m['papers']); d_ = 0.5 if batch else 1.0
        rough = {'checks': 0.15 * n_p * d_, 'draft': 1.9 * n_p * d_, 'qs': (0.25 * n_p + 0.015 * pg) * d_}   # rough, from the one-page smoke test and per-call prices; the pilot replaces these
        for k_, v_ in rough.items(): print(f'  {k_:11s} (several models) rough estimate ${v_:5.2f}   (not measured on a real paper yet)'); tot_e += v_; tot_w += v_ * 1.4
        for ck, p in M.m['papers'].items(): pf = p['preflight']; print(f"  {ck}: {pf['pages']} pages, text layer {pf['text_layer']}, {pf['size_mb']} MB, page numbers from {pf['printed_page_source']}")
        mb = sum(p['preflight']['size_mb'] for p in M.m['papers'].values())
        if mb * 4 / 3 > 18.5: print(f'  WARNING: the PDFs total {mb:.1f} MB ({mb * 4 / 3:.1f} MB encoded); the Gemini inline batch limit is 19 MB and extraction will be refused at submission. Split the batch (2026-12-05: E3 and M3 had to be split).')
        print(f'  total expected ${tot_e:.2f}, worst case ${tot_w:.2f}, cap ${M.m["cap_usd"]}'); M.m['status'] = 'dry-run'; M.save(); return
    import decision_models as _DMX; _mk = _DMX.missing_keys(C.ROLES['decision_models'])   # JP, 2026-11-27: all three decision models vote; a run does not start with one of them unavailable
    if _mk: sys.exit('Refused: no key set for a decision model (' + ', '.join(_mk) + ') in ~/.config/lives-ai-raters/.env.')
    M.m['status'] = 'running'; M.save()
    try:
        run_stage('picost', M, mode)
        if 'spans' not in M.m['stage_log'] or M.m['stage_log']['spans'].get('status') != 'done': stage_spans(M, M.dir); M.m['stage_log']['spans'] = {'status': 'done'}; M.save()
        if M.m['stage_log'].get('guard', {}).get('status') != 'done':   # JP, 2026-12-19: safeguards after six wrong PICOST cells (LOG.md); before the recheck so that flagged findings are re-extracted
            try: import lives_verify as LV; LV.stage_guard(M)
            except Exception as e_: M.m['stage_log']['guard'] = {'status': 'failed', 'reason': f'{type(e_).__name__}: {str(e_)[:200]}'}; M.save(); print(f'GUARD NOT RUN ({type(e_).__name__}: {str(e_)[:120]}). The run goes on; the findings were not checked against the other papers.')
        if M.m['stage_log'].get('tables_and_figures', {}).get('status') != 'done':   # JP, 2026-12-16: every captioned table and figure is saved as a picture in sysrev/tables-and-figures (free script, no model)
            try:
                import tables_and_figures as TF; rows_ = [r for _, rs in TF.add_papers([M.dir / 'manifest.json']) for r in rs]
                M.m['stage_log']['tables_and_figures'] = {'status': 'done', 'pictures': sum(1 for r in rows_ if r['file']), 'look_first': sum(1 for r in rows_ if r['look_first'])}; M.save()
                print(f"TABLES AND FIGURES: {M.m['stage_log']['tables_and_figures']['pictures']} pictures saved, {M.m['stage_log']['tables_and_figures']['look_first']} to look at first. Check them any time with: python3 {Path(__file__).parent}/tables_and_figures.py serve")
                if any(r['file'] and (r['look_first'] or r['checked_by_human_expert'] == 'no') for r in rows_) and not __import__('os').environ.get('LIVES_OFFLINE'):   # JP, 2026-12-16: the checking page opens by itself; the run does not wait for JP
                    try: TF.open_page()
                    except Exception as e_: print(f'The checking page did not open ({type(e_).__name__}: {str(e_)[:120]}). The pictures are saved.')
            except Exception as e_: M.m['stage_log']['tables_and_figures'] = {'status': 'failed', 'reason': f'{type(e_).__name__}: {str(e_)[:200]}'}; M.save(); print(f'TABLES AND FIGURES NOT SAVED ({type(e_).__name__}: {str(e_)[:120]}). The run goes on; repeat with: python3 {Path(__file__).parent}/tables_and_figures.py run {M.m["run_id"]}')
        if not gate_status(M, 'question_merges'):   # JP, 2026-11-28: question merging is decided early: proposals now, the run goes on with stages that do not need questions, and stops before draft until JP has decided
            try:
                import question_merges as QM; pend = QM.propose_for_run(M); open_gate(M, 'question_merges', f'{len(pend)} proposal(s) for JP')
                if not pend: approve_gate(M, 'question_merges', 'no proposals')
                else: print(f"\nQUESTION MERGES: {len(pend)} proposal(s) wait for JP ({M.dir}/question_merge_proposals.tsv). The run continues until the drafting stage.")
                try:   # JP, 2026-12-06: QUE titles that break the title rules are listed for JP before he decides the merges (que_stop_data.py check)
                    import que_stop_data as QD; bad = QD.check([M.m['run_id']]); (M.dir / 'que_title_check.txt').write_text('\n'.join(' | '.join(b) for b in bad) + '\n', encoding='utf-8')
                    print(f"QUE title check: {len(bad)} title(s) to look at, listed in {M.dir}/que_title_check.txt")
                except Exception as e2_: print(f'QUE title check skipped ({type(e2_).__name__}: {str(e2_)[:100]})')
            except Exception as e_:
                M.event(f'question merge proposals failed ({type(e_).__name__}: {str(e_)[:150]}); JP is asked to compare the questions by hand before drafting'); open_gate(M, 'question_merges', 'proposal step failed; decide by hand', manual=True)
        S.stage_quote_check(M, mode)   # roles.quote_check reads a screenshot of every quote; a quote whose differences change the meaning flags its finding for the Sol recheck
        run_stage('recheck', M, mode); run_stage('adjudicate', M, mode)
        if 'checks' not in a.skip: S.stage_checks(M, mode)
        if 'draft' not in a.skip:
            wait_for_gate(M, 'question_merges')   # before any node is drafted
            S.stage_draft(M, mode)
            import que_tier as QT; QT.propose_run(M); import link_reasons as LRS; LRS.run(M.m['run_id'], M=M); open_gate(M, 'question_tiers', 'the proposed question tiers wait for a human expert'); wait_for_gate(M, 'question_tiers')   # JP, 2026-11-30: only primary questions and what connects to them are shown; a person confirms the tiers
            open_gate(M, 'node_review', 'the drafted nodes wait for a human expert')
            if gate_status(M, 'node_review') != 'approved': import node_review as NR; NR.write_tsv(M)   # the names the human reads: first draft, name after restyling, automatic checks, empty JP columns
            if gate_status(M, 'node_review') != 'approved':   # JP, 2026-12-06: the Node names tab of the Run Monitor shows every name with the paper's quote and screenshot; screenshots of flagged names are planned for Drive (upload by subagent shards, Skill-controls.md)
                try:
                    import que_stop_data as QD, drive_upload_plan as DP, types; rid = M.m['run_id']; nm = QD.names([rid], links=rid + '-names')
                    (M.dir / 'names_data.json').write_text(json.dumps(nm, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
                    if (QD.RUNS / '_links' / (rid + '-names')).exists(): DP.plan(types.SimpleNamespace(run=rid + '-names', links=str(QD.RUNS / '_links' / (rid + '-names')), shards=4))
                    print(f'NODE NAMES: {len(nm["rows"])} rows in {M.dir}/names_data.json for the Run Monitor')
                except Exception as e3_: print(f'node names data skipped ({type(e3_).__name__}: {str(e3_)[:100]})')
            wait_for_gate(M, 'node_review')       # JP, 2026-11-28: a human expert reviews QUE, CLM, EVD and CVT before the downstream steps (decision models and judges have looked first)
            import link_auto as LAU; LAU.run(M)   # JP, 2026-12-05: Sonnet proposes Supports or Refutes, Opus 5.5 checks the flagged links independently and decides them; the human reviews in the Links tab
            import link_review as LRV; LRV.write(M); open_gate(M, 'link_review', 'a human expert reviews the links, flagged ones first'); wait_for_gate(M, 'link_review')   # JP, 2026-11-30: after the models, a human expert reviews the links
            import content_verify as CV; CV.write(M); open_gate(M, 'content_verification', 'JP checks the content of the kept nodes against the paper'); wait_for_gate(M, 'content_verification')   # JP, 2026-11-30: before quality signals and SRC pages
        if 'qs' not in a.skip: S.stage_qs(M, mode)
        if 'verify' not in a.skip: import lives_verify as V; V.stage_verify(M, mode); V.add_image_scores(M); import numbers_on_pages as NP; NP.run_numbers_check(M)   # roles.verify_judge and the three decision models (Perplexity, Liquid, bison-1; roles.decision_models) verify every extracted item; bison-1 votes in the first pass since 2026-11-27 evening, so the old shadow pass (V.add_bison_shadow) is not run
        if 'qs' not in a.skip and 'qs_export' not in a.skip:   # JP, 2026-11-26: quality signals after every batch: provenance, links and statistics (code only), then export for the sheet and the web app
            import qs_export as QX; qs_keys = QX.run(M)
            bad_ = QX.missing_script_checks(qs_keys.values())   # JP, 2026-12-07: stop before the sheet is built if a paper lacks the script-based quality signals (batch 03 had to be repaired by hand afterwards)
            if bad_: raise Halt('script-based quality signals are missing: ' + '; '.join(f'{k[:30]} lacks {", ".join(v)}' for k, v in list(bad_.items())[:4]) + (f' (and {len(bad_) - 4} more papers)' if len(bad_) > 4 else '') + f'. Fix the cause, then run: python3 qs_export.py {M.m["run_id"]} --checks-only')
            # JP, 2026-12-05: the Google Sheet of quality signals, with the four checker scores and screenshot links, is built after every export, and the screenshot upload is planned
            try:
                import subprocess as sp_, re as re_
                rid = M.m['run_id']; same = sorted(d.name for d in RUNS.iterdir() if d.is_dir() and d.name[:10] == rid[:10] and not d.name.startswith('_') and not d.name.endswith('-qs'))
                bn = (same.index(rid) + 1) if rid in same else 1
                r_ = sp_.run([sys.executable, str(Path(__file__).resolve().parent / 'signals_table_to_gsheet.py'), '--run', rid, '--batch', str(bn), '--label', rid[11:].replace('-', ' ')], capture_output=True, text=True)
                M.event('quality signals workbook: ' + ((r_.stdout.strip().splitlines() or ['no output'])[0] if r_.returncode == 0 else 'FAILED ' + r_.stderr.strip()[-300:]) + '. Next (Claude): create the Drive folders, upload the screenshot shards (drive_upload_plan.py, run id ' + rid + '-qs), rebuild with --link-map, upload the sheet to 03 - AI-assisted Appraisals/date/batch.')
            except Exception as e_: M.event(f'quality signals workbook not built: {e_}')
        cleanup_files(M); finish(M)
        import timing as TM; print(TM.report(M.m['run_id']))   # JP, 2026-11-28: always report the times
    except Halt as e: halt(M, str(e))
    except KeyboardInterrupt:
        M.m['status'] = 'interrupted'; M.event(f"interrupted; resume with: python3 lives_run.py --resume {M.m['run_id']}"); sys.exit(130)


def _record_crash(reason):
    """JP, 2026-12-06: a helper that exits with a message (cost cap) or a crash used to leave the manifest at 'running' with no process, so no monitor noticed for an hour. The run is now marked stopped with the reason."""
    try:
        a = sys.argv; rid = a[a.index('--resume') + 1] if '--resume' in a else (a[a.index('--run-id') + 1] if '--run-id' in a else None)
        f = RUNS / rid / 'manifest.json' if rid else None
        if f and f.exists():
            m = json.loads(f.read_text()); 
            if m.get('status') == 'running': m['status'] = 'stopped'; m['stop_reason'] = reason[:400]; f.write_text(json.dumps(m, indent=1, ensure_ascii=False))
    except Exception: pass


def _guarded_main():
    try: main()
    except SystemExit as e:
        if isinstance(e.code, str): _record_crash(e.code)
        raise
    except Exception as e:
        _record_crash(f'{type(e).__name__}: {e}'); raise


if __name__ == '__main__': _guarded_main()
