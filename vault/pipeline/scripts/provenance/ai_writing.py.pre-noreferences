#!/usr/bin/env python3
"""AI-writing check with Pangram (JP, 2026-11-28): part of every Quality Signals run, but at most once per paper. The paper's PDF text is sent to Pangram's API (model pangram-4);
the stored item keeps the fractions, counts, headline and up to five flagged segments (text up to 400 characters, as grounding quotes), not the whole text. A paper whose PDF hash already has an 'ai-writing' item in the store is not sent again.
Rule for the row value: fraction_ai under 0.10 = mostly human, 0.10 to 0.50 = some AI-like text, 0.50 or more = mostly AI. Pangram flags text, not intent; a flag is a clue for a person.
  python3 ai_writing.py CITEKEY PDF [--write]"""
import hashlib, json, os, sys
from pathlib import Path
import store

MODEL = 'pangram-4'


def label(frac):
    return 'mostly human' if frac < 0.10 else 'some AI-like text' if frac < 0.50 else 'mostly AI'


def pdf_text(pdf):
    import fitz
    with fitz.open(pdf) as d: return '\n'.join(p.get_text() for p in d)


def item(pdf, existing_items=()):
    """The 'ai-writing' provenance item. Reuses the stored one when the PDF is unchanged (no second Pangram call)."""
    sha = hashlib.sha256(Path(pdf).read_bytes()).hexdigest()
    old = next((i for i in existing_items if i.get('id') == 'ai-writing' and (i.get('data') or {}).get('pdf_sha256') == sha and i.get('status') != 'unavailable'), None)
    if old: return old
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import decision_models; decision_models.load_env()
    if not os.environ.get('PANGRAM_API_KEY'): return store.make_item('ai-writing', 'AI-writing check', 'Pangram', 'unavailable', 'PANGRAM_API_KEY is not set, so the check did not run.')
    from pangram import Pangram
    r = Pangram().predict(pdf_text(pdf), model=MODEL); r = r.model_dump() if hasattr(r, 'model_dump') else dict(r)
    frac = float(r.get('fraction_ai') or 0); data = {k: r.get(k) for k in ('version', 'prediction_short', 'headline', 'fraction_ai', 'fraction_ai_assisted', 'fraction_human', 'num_ai_segments', 'num_ai_assisted_segments', 'num_human_segments')}
    flagged = sorted([x for x in r.get('windows') or [] if str(x.get('label', '')).lower() not in ('human', 'human written', 'human-written')], key=lambda x: -float(x.get('ai_assistance_score') or 0))[:5]   # the segments behind the percentages, kept as grounding quotes (JP, 2026-11-28)
    ws = r.get('windows') or []; sent = pdf_text(pdf); covered = sum(max(0, int(w.get('end_index', 0)) - int(w.get('start_index', 0))) for w in ws); got = len(r.get('text') or '')
    coverage = dict(pdf_chars_sent=len(sent), chars_returned=got, window_chars=covered, share_of_text_in_windows=round(covered / got, 3) if got else None, windows=len(ws))   # does Pangram's classification cover the whole PDF text? (JP, 2026-11-28)
    data.update(coverage=coverage, pdf_sha256=sha, model=MODEL, label=label(frac), flagged_windows=[{'text': (x.get('text') or '')[:400], 'label': x.get('label'), 'ai_assistance_score': x.get('ai_assistance_score'), 'start_index': x.get('start_index')} for x in flagged])
    res = f"Pangram ({MODEL}) rates the text {label(frac)}: {frac * 100:.0f}% AI, {float(r.get('fraction_ai_assisted') or 0) * 100:.0f}% AI-assisted, {float(r.get('fraction_human') or 0) * 100:.0f}% human."
    return store.make_item('ai-writing', 'AI-writing check', f'Pangram {MODEL}', 'ok' if frac < 0.10 else 'flag', res, 'The whole PDF text (every page, including references) was sent in one request; the stored coverage figure gives the share of the returned text that the classified windows span. A flag is a clue for a person, not proof.', 'https://www.pangram.com', None, None, data)


if __name__ == '__main__':
    ck, pdf = sys.argv[1], sys.argv[2]; st = store.load(); items = st['papers'][ck]['provenance']; it = item(pdf, items); print(it['status'], it['result'])
    if '--write' in sys.argv:
        st['papers'][ck]['provenance'] = [i for i in items if i['id'] != 'ai-writing'] + [it]; store.STORE.write_text(json.dumps(st, indent=1, ensure_ascii=False)); print('written')
