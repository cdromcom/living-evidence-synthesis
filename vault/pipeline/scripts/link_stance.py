#!/usr/bin/env python3
"""Label every link of a run Supports or Refutes (JP, 2026-12-05). Sonnet 5.5 (role link_reasons), batch API, prompt link-stance-v1.
  python3 link_stance.py RUN_ID [--cap-usd 0.5]
CLM->QUE and EVD->CLM only. node['link_stance'] on the CLM = {QUE or EVD id: {stance, why}}; node['proposed_clm'] on an EVD with no claim. Backup drafts.before-link-stance.json (first version)."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, call_logger as cl, llm_batch as L, write_src as WS, lives_stages as LS
STAGE = 'link_stance2'; PROMPT_FILE = 'pipeline/prompts/link-stance-v2.md'; ROLE = C.ROLES['link_reasons']; MODEL = C.role_model(ROLE); EFFORT = C.role_effort(ROLE, 'high'); MAX_TOKENS = 20000
FIELDS = {'EVD': 'statement', 'CLM': 'statement', 'QUE': 'title', 'CVT': 'limitation'}


def loads_lenient(text):
    """Parse the model's JSON; if it is only missing closing brackets at the end (seen 2026-12-06, Ko, one brace short), add them."""
    s = re.search(r'\{.*\}', text, re.S).group(0)
    try: return json.loads(s)
    except json.JSONDecodeError:
        add = '}' * max(0, s.count('{') - s.count('}')) + ']' * max(0, s.count('[') - s.count(']'))
        return json.loads(s + add)


def run(run_id, cap=1.0):   # JP, 2026-12-06: $1.00 (was $0.50; a 5-paper run has a worst case of $0.52 and the helper refused to submit)
    import lives_run as LR
    M = LR.Manifest(run_id); reqs = {}; dirs = {}
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        nodes = {i: v['node'] for i, v in json.loads(f.read_text(encoding='utf-8'))['finals'].items()}
        clm = {i: n for i, n in nodes.items() if n['type'] == 'CLM'}
        blob = {'nodes': [{'id': i, 'type': n['type'], 'text': n.get(FIELDS[n['type']], ''), 'quote': n.get('quote', '')} for i, n in nodes.items() if n['type'] in ('CLM', 'QUE', 'EVD')],
                'clm_to_que': {i: n.get('answers_QUE') or [] for i, n in clm.items()},
                'evd_to_clm': {i: [c for c, cn in clm.items() if i in (cn.get('supports') or [])] for i, n in nodes.items() if n['type'] == 'EVD'}}
        reqs[ck] = L.Req(f'{ck}__{STAGE}', MODEL, 'NODES\n' + json.dumps(blob, ensure_ascii=False), system=WS.system_prompt(PROMPT_FILE), effort=EFFORT, max_tokens=MAX_TOKENS); dirs[ck] = M.dir / ck
    res, _, _ = WS.run_stage(run_id, STAGE, MODEL, EFFORT, PROMPT_FILE, reqs, dirs, MAX_TOKENS, cap)
    for ck in reqs:
        ans = loads_lenient(res[ck].text)
        f = M.dir / ck / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); bk = M.dir / ck / 'drafts.before-link-stance.json'
        if not bk.exists(): bk.write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
        n_s = n_r = miss = 0; fin = d['finals']
        for v in fin.values(): v['node'].pop('link_stance', None); v['node'].pop('proposed_clm', None)
        for c, qs in (ans.get('clm_to_que') or {}).items():
            for q, x in qs.items():
                if c in fin and str(x.get('stance')).lower() in ('supports', 'refutes'): fin[c]['node'].setdefault('link_stance', {})[q] = {'stance': x['stance'].lower(), 'why': str(x.get('why', '')).strip()}
        for e, cs in (ans.get('evd_to_clm') or {}).items():
            for c, x in cs.items():
                if c in fin and str(x.get('stance')).lower() in ('supports', 'refutes'): fin[c]['node'].setdefault('link_stance', {})[e] = {'stance': x['stance'].lower(), 'why': str(x.get('why', '')).strip()}
        for e, x in (ans.get('unlinked_evd') or {}).items():
            if e in fin: fin[e]['node']['proposed_clm'] = {'clm': x.get('clm'), 'stance': str(x.get('stance', '')).lower(), 'why': str(x.get('why', '')).strip()}
        for v in fin.values():
            for x in (v['node'].get('link_stance') or {}).values(): n_s += x['stance'] == 'supports'; n_r += x['stance'] == 'refutes'
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); print(f'{ck[:30]}: {n_s} supports, {n_r} refutes; unlinked EVDs proposed:', {i: v['node'].get('proposed_clm') for i, v in fin.items() if v['node'].get('proposed_clm')})


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__)
    else: cl.load_env(); run(a[0], float(a[a.index('--cap-usd') + 1]) if '--cap-usd' in a else 1.0)
