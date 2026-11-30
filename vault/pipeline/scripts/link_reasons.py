#!/usr/bin/env python3
"""One-line reasons for the links between nodes, for runs drafted before draft-nodes-v6 (JP, 2026-11-30). New drafts get their link reasons from the drafter itself (prompt draft-nodes-v6, field link_reasons).

  python3 link_reasons.py RUN_ID [--cap-usd 0.5]     Sonnet 5.5 (roles.link_reasons, high effort, batch API): one request per paper; writes link_reasons and link_doubts into every node of drafts.json that has links

A link_doubt says why a link looks wrong (the linked node is about something else, or the match is broader or narrower). The reasons appear on the node pages and in the content verification page; the doubts appear there too, so JP checks those links first.
drafts.before-link-reasons.json keeps the file as it was. A node that already has link_reasons is left as it is."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, call_logger as cl, llm_batch as L, write_src as WS, lives_stages as LS

STAGE = 'link_reasons'; PROMPT_FILE = 'pipeline/prompts/link-reasons-v1.md'; ROLE = C.ROLES['link_reasons']; MODEL = C.role_model(ROLE); EFFORT = C.role_effort(ROLE, 'high'); MAX_TOKENS = 20000
FIELDS = {'EVD': 'statement', 'CLM': 'statement', 'QUE': 'title', 'CVT': 'limitation'}


def run(run_id, cap=0.5):
    import lives_run as LR
    M = LR.Manifest(run_id); reqs = {}; dirs = {}; want = {}
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        d = json.loads(f.read_text(encoding='utf-8')); nodes = {i: v['node'] for i, v in d['finals'].items()}
        todo = {i: n for i, n in nodes.items() if LS.links_of(n) and not n.get('link_reasons')}
        if not todo: continue
        blob = [{'id': i, 'type': n['type'], 'text': n.get(FIELDS[n['type']], ''), 'quote': n.get('quote', ''), **{k: n[k] for k in LS.LINK_KEYS if n.get(k)}} for i, n in nodes.items()]
        reqs[ck] = L.Req(f'{ck}__{STAGE}', MODEL, 'NODES\n' + json.dumps(blob, ensure_ascii=False), system=WS.system_prompt(PROMPT_FILE), effort=EFFORT, max_tokens=MAX_TOKENS); dirs[ck] = M.dir / ck; want[ck] = todo
    if not reqs: print('link reasons: every node of this run already has them'); return
    res, _, secs = WS.run_stage(run_id, STAGE, MODEL, EFFORT, PROMPT_FILE, reqs, dirs, MAX_TOKENS, cap)
    for ck, todo in want.items():
        try: ans = json.loads(re.search(r'\{.*\}', res[ck].text, re.S).group(0))['nodes']
        except Exception: print(f'link reasons: no usable answer for {ck}'); continue
        f = M.dir / ck / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); bk = M.dir / ck / 'drafts.before-link-reasons.json'
        if not bk.exists(): bk.write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
        n_r = n_d = 0
        for i, n in todo.items():
            a = ans.get(i) or {}; node = d['finals'][i]['node']
            lr = {k: str(v).strip() for k, v in (a.get('link_reasons') or {}).items() if k in LS.links_of(node) and str(v).strip()}
            if lr: node['link_reasons'] = lr; n_r += len(lr)
            ds = {k: str(v).strip() for k, v in (a.get('doubts') or {}).items() if k in LS.links_of(node) and str(v).strip()}
            if ds: node['link_doubts'] = ds; n_d += len(ds)
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); print(f'{ck[:30]}: {n_r} link reason(s), {n_d} doubt(s) written')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__)
    else: cl.load_env(); run(a[0], float(a[a.index('--cap-usd') + 1]) if '--cap-usd' in a else 0.5)
