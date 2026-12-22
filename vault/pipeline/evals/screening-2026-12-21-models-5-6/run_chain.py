#!/usr/bin/env python3
"""Two-step screening test: Sonnet 5.6 first pass, then Opus 5.6 second opinion (Claude Opus 5.5 for JP, 2026-12-21).
Opus 5.6 (effort medium, batch API, prompt caching on the shared system prompt via llm_batch.plan_caching) rates every record that
Sonnet 5.6 rated 1 to 3 in answers_sonnet56.json, with the approved prompt (sha8 5c92a023). A fresh run, so it does not reuse the
Opus 5.6 answers on Haiku's records. Then scores five setups against JP's 447 labels and builds a blinded sheet.
  python3 run_chain.py            answers_opus56_after_sonnet56.json, chain_usage.json, chain_scores.json, blinded_review_chain.xlsx, blinded_key_chain.json
  python3 run_chain.py unblind <filled .xlsx>"""
import json, random, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts')); sys.path.insert(0, str(HERE))
import llm_batch as L, screen_core as S
import score_and_blind as SB
K, ids, split, rel, table = SB.K, SB.ids, SB.split, SB.rel, SB.table
S56 = SB.A['Claude Sonnet 5.6']; H = SB.A['Claude Haiku 5.5']; O55 = SB.O['Claude Opus 5.5']; O56h = SB.O['Claude Opus 5.6']
sent56 = [i for i in ids if S56[i]['relevance'] >= 1]
TAG = 'opus56_after_sonnet56'; OUT = HERE / f'answers_{TAG}.json'
RETRY = '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'


def run():
    S.check_prompt_approved(); prompt = S.prompt_text(); assert S.prompt_sha8() == '5c92a023'
    jf = HERE / 'jobs_chain.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}; usage = {}
    mk = lambda xs, extra='': [L.Req(i, 'claude-opus-5-6', f"Title: {K[i]['title']}\nAbstract: {K[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='medium', max_tokens=4000) for i in xs]
    def go(tag, xs, extra=''):
        if tag not in jobs: jobs[tag] = L.submit_batch(mk(xs, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'submitted', len(xs), time.strftime('%Y-%m-%d %H:%M:%S'), flush=True)
        while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
        res = L.fetch_batch(jobs[tag]); tin = sum(r.tin for r in res.values()); tout = sum(r.tout for r in res.values())
        cr = sum(getattr(r, 'cache_read', 0) or 0 for r in res.values()); cw = sum(getattr(r, 'cache_write', 0) or 0 for r in res.values())
        usage[tag] = {'records': len(res), 'ok': sum(r.ok for r in res.values()), 'input_tokens': tin, 'cache_read_tokens': cr, 'cache_write_tokens': cw, 'output_tokens': tout,
                      'requests_reading_cache': sum((getattr(r, 'cache_read', 0) or 0) > 0 for r in res.values()),
                      'cost_usd_at_full_input_price': round(L.cost('claude-opus-5-6', tin, tout, batch=True), 4),
                      'model_versions': sorted({getattr(r, 'model_version', '') or '' for r in res.values()}),
                      'failures_examples': [(i, r.err) for i, r in res.items() if not r.ok][:4]}
        print(tag, 'done', time.strftime('%Y-%m-%d %H:%M:%S'), json.dumps(usage[tag]), flush=True)
        return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
    print('start', time.strftime('%Y-%m-%d %H:%M:%S'), 'records', len(sent56), flush=True)
    out = go(TAG, sent56); miss = [i for i in sent56 if i not in out]
    if miss: out.update(go(TAG + '_retry', miss, RETRY))
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False)); (HERE / 'chain_usage.json').write_text(json.dumps(usage, indent=1))
    print('end', time.strftime('%Y-%m-%d %H:%M:%S'), 'answers', len(out), 'of', len(sent56), flush=True)


def scores():
    O = json.loads(OUT.read_text())
    setups = {'Haiku 5.5 alone': lambda i: H[i]['relevance'] >= 1,
              'Haiku 5.5, then Opus 5.5 (in use)': lambda i: H[i]['relevance'] >= 1 and rel(O55, i) != 0,
              'Haiku 5.5, then Opus 5.6': lambda i: H[i]['relevance'] >= 1 and rel(O56h, i) != 0,
              'Sonnet 5.6 alone': lambda i: S56[i]['relevance'] >= 1,
              'Sonnet 5.6, then Opus 5.6': lambda i: S56[i]['relevance'] >= 1 and rel(O, i) != 0}
    out = {}
    for name, f in setups.items():
        out[name] = {'all 447': table(f, ids), 'locked test split': table(f, split['test']),
                     'relevant_missed': [K[i]['title'][:100] for i in ids if K[i]['relevant'] and not f(i)]}
    out['Sonnet 5.6, then Opus 5.6']['set_aside_by_second_opinion'] = sum(rel(O, i) == 0 for i in sent56)
    (HERE / 'chain_scores.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out, O


def blinded(O):
    import openpyxl, sheet_style as SS
    rng = random.Random(13); wb = openpyxl.Workbook(); about = wb.active; about.title = 'ABOUT'; keymap = {}
    rows = [i for i in sent56 if rel(O, i) == 0]   # the first step sent it, the second step rated it 0 (likely no)
    ws = wb.create_sheet('Two-step disagreements')
    head = ['Record', 'Title', 'Abstract', 'Answer A: relevance', 'Answer A: reason', 'Answer B: relevance', 'Answer B: reason', 'Your decision (include / maybe / exclude)', 'Answers you agree with', 'Note']
    ws.append(head)
    for i in rows:
        order = [('first step', S56), ('second step', O)]; rng.shuffle(order); keymap[i] = {L: n for L, (n, _) in zip('AB', order)} | {'jp_label_relevant': K[i]['relevant']}
        r = [i, K[i]['title'], K[i]['abstract'] or '(no abstract)']
        for _, D in order: r += [rel(D, i), D[i].get('reason') or '']
        ws.append(r + ['', '', ''])
    ws.freeze_panes = 'C2'; SS.polish(ws, jp_from=len(head) - 2, notes=SB.NOTES, max_lines=8); ws.column_dimensions['C'].width = 75
    for k, v in [('What this is', 'A blinded check of a two-step screen made on 2026-12-21: a first model rates every record, and a second model gives a second opinion on each record the first one sends to you. Your earlier labels and the model names are not in this workbook.'),
                 ('Two-step disagreements tab', f'{len(rows)} records the first step sent to you (relevance 1 to 3) that the second step rated 0 (likely no). Each row shows both answers as A and B.'),
                 ('Blinding', 'The letters are shuffled for every row (seed 13), so A is the first step on some rows and the second step on others. The key stays on JP\'s computer (blinded_key_chain.json).'),
                 ('Relevance scale', '3 and 2 = include, 1 = maybe, 0 = exclude. Both steps used the same approved screening prompt (version 4, sha8 5c92a023).'),
                 ('What to fill in', 'In the yellow columns: your own decision for the record, the letters of the answers you agree with, and an optional note.'),
                 ('Made by', 'evals/screening-2026-12-21-models-5-6/run_chain.py (Claude Opus 5.5 in Claude Code, 2026-12-21).')]:
        about.append([k, v])
    SS.polish_about(about); wb.save(HERE / 'blinded_review_chain.xlsx'); (HERE / 'blinded_key_chain.json').write_text(json.dumps(keymap, indent=1))
    return len(rows)


if __name__ == '__main__':
    if sys.argv[1:2] == ['unblind']:
        import openpyxl, collections
        kk = json.loads((HERE / 'blinded_key_chain.json').read_text()); ws = openpyxl.load_workbook(sys.argv[2])['Two-step disagreements']; c = collections.Counter(); n = 0
        for r in ws.iter_rows(min_row=2, values_only=True):
            a = str(r[8] or '').upper()
            if a.strip(): n += 1; [c.update([kk[r[0]][L]]) for L in 'AB' if L in a]
        print(n, 'rows reviewed; answers judged right:', dict(c)); sys.exit()
    if not OUT.exists(): run()
    s, O = scores()
    for name, d in s.items():
        for st in ('all 447', 'locked test split'):
            t = d[st]; print(f"{name:36} {st:18} sent {t['sent_to_JP']:3}  TP {t['TP']:2} FN {t['FN']} FP {t['FP']:3}  recall {t['recall']} {t['recall_95ci']}  precision {t['precision']} {t['precision_95ci']}  spec {t['specificity']}  F1 {t['F1']}")
        print('   missed:', d['relevant_missed'])
    print('blinded rows:', blinded(O))
