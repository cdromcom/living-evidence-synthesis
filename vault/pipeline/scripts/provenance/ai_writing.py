#!/usr/bin/env python3
"""AI-writing check with Pangram (JP, 2026-11-28): part of every Quality Signals run, but at most once per paper. The paper's PDF text is sent to Pangram's API (model pangram-4);
the stored item keeps the fractions, counts, headline and up to five flagged segments (text up to 400 characters, as grounding quotes), not the whole text. A paper whose PDF hash already has an 'ai-writing' item in the store is not sent again.
Rule for the row value: fraction_ai under 0.10 = mostly human, 0.10 to 0.50 = some AI-like text, 0.50 or more = mostly AI. Pangram flags text, not intent; a flag is a clue for a person.
  python3 ai_writing.py CITEKEY PDF [--write]"""
import hashlib, json, os, re, sys, time
from pathlib import Path
import store

MODEL = 'pangram-4'


def label(frac):
    return 'mostly human' if frac < 0.10 else 'some AI-like text' if frac < 0.50 else 'mostly AI'


REF_HEAD = re.compile(r'^\s*(?:\d+\.?\s*)?(?:references|reference list|bibliography|works cited|literature cited)\s*:?\s*$', re.I)
APP_HEAD = re.compile(r'^\s*(?:appendix|appendices|supplementary|supplemental|online supplement)\b[^.,;]{0,50}$', re.I)   # a heading line: short, no comma or full stop (a sentence that starts with the word 'appendices,' is not one)


REF_ONE = re.compile(r'^\s*(?:\d+\.?\s*)?reference\s*:?\s*$', re.I)
YEAR = re.compile(r'\b(?:19|20)\d\d[a-z]?\b')


def looks_like_references(text, pos, span=2500, need=6):
    """True when the text after a References heading carries reference entries: at least `need` publication years in the next `span` characters (a figure label or a table cell that says 'References' has none)."""
    return len(YEAR.findall(text[pos:pos + span])) >= need


def strip_references(text):
    """The text without its reference list (JP, 2026-12-06: Pangram runs ignore References; rule widened the same day after Tu 2026, whose heading sits at 29% of the text before a long appendix, was sent with its list).
    Start: the last line that is only a References heading (or Bibliography and similar) and is followed by reference-like text (publication years), anywhere in the text. End: the next Appendix or Supplementary heading, else the end of the reference-dense text (the first 800-character block with fewer than two years), so an appendix after the list is kept. Returns (text, characters removed)."""
    lines = text.split('\n'); pos = 0; start = None; offs = []
    for ln in lines: offs.append(pos); pos += len(ln) + 1
    for i, ln in enumerate(lines):
        if REF_HEAD.match(ln) and looks_like_references(text, offs[i] + len(ln)): start = i
    if start is None:   # a singular 'Reference' heading (Zhang 2025) counts only in the second part of the text, where a table column of that name is rare
        for i, ln in enumerate(lines):
            if REF_ONE.match(ln) and offs[i] > len(text) * 0.4 and looks_like_references(text, offs[i] + len(ln)): start = i
    if start is None: return text, 0
    app = next((j for j in range(start + 1, len(lines)) if APP_HEAD.match(lines[j])), len(lines))
    p = offs[start] + len(lines[start]) + 1; stop = len(text)
    while p < len(text):
        if len(YEAR.findall(text[p:p + 800])) < 2: stop = p; break
        p += 800
    dens = next((j for j in range(start + 1, len(lines)) if offs[j] >= stop), len(lines))
    end = min(app, dens)
    kept = '\n'.join(lines[:start] + lines[end:]); return kept, len(text) - len(kept)


def pdf_text(pdf, keep_references=False):
    import fitz
    with fitz.open(pdf) as d: t = '\n'.join(p.get_text() for p in d)
    return t if keep_references else strip_references(t)[0]


def predict_bulk(text, ident):
    """One Pangram request over the Bulk API (JP, 2026-12-06: ALWAYS the bulk route, it is 20% cheaper than the standard one; never call Pangram().predict here). Submits a one-item bulk job, waits, returns (result, bulk_id).
    The job id is printed so a crash after submitting can be recovered by polling that id instead of paying again (python3 -c 'from pangram import Pangram; print(Pangram().get_bulk_results(ID))')."""
    from pangram import Pangram
    c = Pangram(); job = c.submit_bulk(items=[{'id': ident, 'text': text}], model=MODEL); bid = job['bulk_id']
    print(f'Pangram bulk job {bid} submitted for {ident}', file=sys.stderr)
    if job.get('failed_items'): raise ValueError(f'Pangram bulk job {bid} rejected the text: {job.get("failed_items")}')
    last = None
    for attempt in range(6):
        try: c.wait_for_bulk(bid); last = None; break
        except ValueError as e: last = e; time.sleep(min(2 ** attempt, 30))
    if last: raise last
    for attempt in range(6):
        try: res = c.get_bulk_results(bid); break
        except ValueError as e:
            last = e; time.sleep(min(2 ** attempt, 30))
            if attempt == 5: raise
    if not res['items']: raise ValueError(f'Pangram bulk job {bid} returned no result: {res.get("failed_items")}')
    return res['items'][0]['result'], bid


def item(pdf, existing_items=()):
    """The 'ai-writing' provenance item. Reuses the stored one when the PDF is unchanged (no second Pangram call)."""
    sha = hashlib.sha256(Path(pdf).read_bytes()).hexdigest()
    old = next((i for i in existing_items if i.get('id') == 'ai-writing' and (i.get('data') or {}).get('pdf_sha256') == sha and i.get('status') != 'unavailable'), None)
    if old: return old
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import decision_models; decision_models.load_env()
    if not os.environ.get('PANGRAM_API_KEY'): return store.make_item('ai-writing', 'AI-writing check', 'Pangram', 'unavailable', 'PANGRAM_API_KEY is not set, so the check did not run.')
    bud = Path(__file__).resolve().parents[2] / 'config' / 'pangram_budget.json'   # JP, 2026-12-06: pangram_plan.py --write saves the papers a balance can pay for, in priority order; any other paper is not sent
    if not bud.exists():   # no plan, no spending: the user must see the price, the papers a balance covers and the predicted time first
        print('Pangram not called: run  python3 pangram_plan.py --balance USD --runs RUN... --write  first (it shows the price, the papers your balance covers in priority order, and the predicted time).', file=sys.stderr)
        return store.make_item('ai-writing', 'AI-writing check', 'Pangram', 'unavailable', 'The AI-writing check was not run: no Pangram budget plan exists (pangram_plan.py).')
    if bud.exists():
        b = json.loads(bud.read_text())
        if Path(pdf).name not in b.get('selected_pdfs', []): return store.make_item('ai-writing', 'AI-writing check', 'Pangram', 'unavailable', f"The AI-writing check was not run: this paper is outside the Pangram balance planned on {b.get('planned_utc', '')[:10]} (pangram_plan.py).")
    from pangram import Pangram
    _txt = pdf_text(pdf); _t0 = time.time()
    r, _bulk_id = predict_bulk(_txt, Path(pdf).name); r = r.model_dump() if hasattr(r, 'model_dump') else dict(r)
    _sec = time.time() - _t0
    with open(Path(__file__).resolve().parents[2] / 'config' / 'pangram_timing.jsonl', 'a') as _f: _f.write(json.dumps(dict(pdf=Path(pdf).name, words=len(_txt.split()), seconds=round(_sec, 1), utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))) + '\n')   # per-request timing, used by pangram_plan.py for its time prediction
    frac = float(r.get('fraction_ai') or 0); data = {k: r.get(k) for k in ('version', 'prediction_short', 'headline', 'fraction_ai', 'fraction_ai_assisted', 'fraction_human', 'num_ai_segments', 'num_ai_assisted_segments', 'num_human_segments')}
    flagged = sorted([x for x in r.get('windows') or [] if str(x.get('label', '')).lower() not in ('human', 'human written', 'human-written')], key=lambda x: -float(x.get('ai_assistance_score') or 0))[:5]   # the segments behind the percentages, kept as grounding quotes (JP, 2026-11-28)
    ws = r.get('windows') or []; sent = pdf_text(pdf); covered = sum(max(0, int(w.get('end_index', 0)) - int(w.get('start_index', 0))) for w in ws); got = len(r.get('text') or '')
    coverage = dict(references_removed_chars=strip_references(pdf_text(pdf, keep_references=True))[1], pdf_chars_sent=len(sent), chars_returned=got, window_chars=covered, share_of_text_in_windows=round(covered / got, 3) if got else None, windows=len(ws))   # does Pangram's classification cover the whole PDF text? (JP, 2026-11-28)
    data.update(coverage=coverage, pdf_sha256=sha, model=MODEL, route='bulk', bulk_id=_bulk_id, label=label(frac), flagged_windows=[{'text': (x.get('text') or '')[:400], 'label': x.get('label'), 'ai_assistance_score': x.get('ai_assistance_score'), 'start_index': x.get('start_index')} for x in flagged])
    res = f"Pangram ({MODEL}) rates the text {label(frac)}: {frac * 100:.0f}% AI, {float(r.get('fraction_ai_assisted') or 0) * 100:.0f}% AI-assisted, {float(r.get('fraction_human') or 0) * 100:.0f}% human."
    return store.make_item('ai-writing', 'AI-writing check', f'Pangram {MODEL}', 'ok' if frac < 0.10 else 'flag', res, 'The PDF text of every page except the reference list (cut at the References heading, since 2026-12-06) was sent in one request; the stored coverage figure gives the share of the returned text that the classified windows span. A flag is a clue for a person, not proof.', 'https://www.pangram.com', None, None, data)


if __name__ == '__main__':
    ck, pdf = sys.argv[1], sys.argv[2]; st = store.load(); items = st['papers'][ck]['provenance']; it = item(pdf, items); print(it['status'], it['result'])
    if '--write' in sys.argv:
        st['papers'][ck]['provenance'] = [i for i in items if i['id'] != 'ai-writing'] + [it]; store.STORE.write_text(json.dumps(st, indent=1, ensure_ascii=False)); print('written')
