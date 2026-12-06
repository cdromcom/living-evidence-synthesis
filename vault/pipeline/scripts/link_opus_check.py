#!/usr/bin/env python3
"""Independent check of the links the models flagged (JP, 2026-12-05). Claude Opus 5.5 (batch, prompt link-check-v1) sees only the two texts of each flagged link, not Sonnet's reason or doubt.
  python3 link_opus_check.py RUN_ID [--cap-usd 0.5]   writes runs/RUN/link_check_opus.json: {paper: {"FROM|TO": {verdict, stance, why}}}"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, call_logger as cl, llm_batch as L, write_src as WS, link_stance as LSK
STAGE = 'link_check_opus'; PROMPT_FILE = 'pipeline/prompts/link-check-v1.md'; MODEL = 'claude-opus-5-5'; EFFORT = 'high'; MAX_TOKENS = 12000
FIELDS = {'EVD': 'statement', 'CLM': 'statement', 'QUE': 'title', 'CVT': 'limitation'}


def run(run_id, cap=1.0):   # JP, 2026-12-06: $1.00, as link_stance and link_reasons
    import lives_run as LR
    M = LR.Manifest(run_id); reqs = {}; dirs = {}; want = {}
    for ck in M.m['papers']:
        nodes = {i: v['node'] for i, v in json.loads((M.dir / ck / 'drafts.json').read_text(encoding='utf-8'))['finals'].items()}; items = []
        for c, n in nodes.items():
            if n['type'] != 'CLM': continue
            for t in list(n.get('answers_QUE') or []) + list(n.get('supports') or []):
                if (n.get('link_doubts') or {}).get(t):
                    a, b = (c, t) if t.startswith('Q-') else (t, c)   # an evidence to claim link reads EVD -> CLM
                    items.append((a, b))
        if not items: continue
        node = lambda i: {'id': i, 'type': nodes[i]['type'], 'text': nodes[i].get(FIELDS[nodes[i]['type']], ''), 'quote': nodes[i].get('quote', '')}
        blob = [{'i': k, 'from': node(a), 'to': node(b)} for k, (a, b) in enumerate(items)]
        reqs[ck] = L.Req(f'{ck}__{STAGE}', MODEL, 'LINKS\n' + json.dumps(blob, ensure_ascii=False), system=WS.system_prompt(PROMPT_FILE), effort=EFFORT, max_tokens=MAX_TOKENS); dirs[ck] = M.dir / ck; want[ck] = items
    res, _, _ = WS.run_stage(run_id, STAGE, MODEL, EFFORT, PROMPT_FILE, reqs, dirs, MAX_TOKENS, cap)
    out = {}
    for ck, items in want.items():
        ans = LSK.loads_lenient(res[ck].text)['links']; out[ck] = {}
        for x in ans: a, b = items[x['i']]; out[ck][f'{a}|{b}'] = {'verdict': x['verdict'], 'stance': x['stance'], 'why': x['why']}
    (M.dir / 'link_check_opus.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8'); print({ck[:8]: len(v) for ck, v in out.items()})


def run_new(run_id, cap=1.0):
    """Opus 5.5 checks the links Sonnet proposed for EVDs that had no claim (proposed_clm with a claim) and the EVDs for which Sonnet found no claim. Writes link_check_opus_new.json; applies nothing."""
    import lives_run as LR, time
    from datetime import datetime
    KEY = 'link_check_opus_new'; PF = 'pipeline/prompts/link-check-new-v1.md'; M = LR.Manifest(run_id); reqs = {}; dirs = {}; want = {}
    for ck in M.m['papers']:
        nodes = {i: v['node'] for i, v in json.loads((M.dir / ck / 'drafts.json').read_text(encoding='utf-8'))['finals'].items()}
        node = lambda i: {'id': i, 'type': nodes[i]['type'], 'text': nodes[i].get(FIELDS[nodes[i]['type']], ''), 'quote': nodes[i].get('quote', '')}
        cands = [(e, n['proposed_clm']['clm']) for e, n in nodes.items() if n['type'] == 'EVD' and (n.get('proposed_clm') or {}).get('clm')]
        none = [e for e, n in nodes.items() if n['type'] == 'EVD' and n.get('proposed_clm') and not n['proposed_clm'].get('clm')]
        if not cands and not none: continue
        blob = {'candidates': [{'i': k, 'from': node(a), 'to': node(b)} for k, (a, b) in enumerate(cands)], 'unlinked': [node(e) for e in none], 'claims': [{'id': i, 'text': n['statement']} for i, n in nodes.items() if n['type'] == 'CLM']}
        reqs[ck] = L.Req(f'{ck}__{KEY}', MODEL, 'INPUT\n' + json.dumps(blob, ensure_ascii=False), system=WS.system_prompt(PF), effort=EFFORT, max_tokens=MAX_TOKENS); dirs[ck] = M.dir / ck; want[ck] = cands
    t0 = datetime.now().astimezone(); w0 = time.time()
    res, _, _ = WS.run_stage(run_id, KEY, MODEL, EFFORT, PF, reqs, dirs, MAX_TOKENS, cap)
    out = {}
    for ck, cands in want.items():
        ans = LSK.loads_lenient(res[ck].text); out[ck] = {'links': {f'{cands[x["i"]][0]}|{cands[x["i"]][1]}': {k: x[k] for k in ('verdict', 'stance', 'why')} for x in ans.get('candidates', [])}, 'unlinked': ans.get('unlinked', {})}
    (M.dir / 'link_check_opus_new.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'link_check_new: started {t0:%H:%M:%S}, ended {datetime.now().astimezone():%H:%M:%S}, {time.time() - w0:.0f} s;', {ck[:8]: (len(v['links']), len(v['unlinked'])) for ck, v in out.items()})


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__)
    else:
        cl.load_env(); cap = float(a[a.index('--cap-usd') + 1]) if '--cap-usd' in a else 1.0
        run_new(a[0], cap) if '--new' in a else run(a[0], cap)
