#!/usr/bin/env python3
"""Proposes the tier of every question of one paper (Sonnet 5.5, batch API, prompt que-tier-v1) and stores the proposal in config/que_tiers.json for a human to confirm (JP, 2026-11-30).

  python3 que_tier.py RUN_ID PAPER_FOLDER CITEKEY [--cap-usd 0.5]
  python3 que_tier.py confirm CITEKEY NAME      set confirmed_by after a person has read and, where needed, edited the tiers in the file

The proposal has confirmed_by null; que_scope.tiers() ignores an unconfirmed entry, so write_src.py and write_nodes.py stop (before any paid call) until a person confirms. Only primary questions, and the evidence, claims and caveats that connect to them, are shown (que_scope.py)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, call_logger as cl, llm_batch as L, que_scope as QS, write_src as WS

STAGE = 'question_tier'; PROMPT_FILE = 'pipeline/prompts/que-tier-v1.md'; ROLE = C.ROLES['question_tier']; MODEL = C.role_model(ROLE); EFFORT = C.role_effort(ROLE, 'medium'); MAX_TOKENS = 4000


def main(run, paper, ck, cap):
    inp = WS.load_inputs(run, paper); nodes = inp['nodes']; rq = json.loads((C.VAULT / 'pipeline' / 'provenance' / 'overarching-rq.json').read_text(encoding='utf-8'))
    ques = [{'id': i, 'wording': n.get('title') or n.get('original_wording'), 'evidence_answering_it': sum(1 for e in nodes.values() if e['type'] == 'EVD' and i in (e.get('answers_QUE') or []))} for i, n in nodes.items() if n['type'] == 'QUE']
    text = 'OVERARCHING_RQ\n' + json.dumps({'long': rq['long'], 'picost': rq['picost']}, ensure_ascii=False) + '\n\nQUESTIONS\n' + json.dumps(ques, ensure_ascii=False)
    req = {paper: L.Req(f'{paper}__{STAGE}', MODEL, text, system=WS.system_prompt(PROMPT_FILE), effort=EFFORT, max_tokens=MAX_TOKENS)}
    res, _, secs = WS.run_stage(run, STAGE, MODEL, EFFORT, PROMPT_FILE, req, {paper: inp['paper_dir']}, MAX_TOKENS, cap)
    ans = json.loads(__import__('re').search(r'\{.*\}', res[paper].text, __import__('re').S).group(0))['questions']
    missing = [q['id'] for q in ques if q['id'] not in ans]
    if missing: raise SystemExit(f'the model gave no tier for {missing}; nothing stored')
    d = QS.load(); d[ck] = {'run': run, 'paper_folder': paper, 'confirmed_by': None, 'proposed_by': f'{MODEL}, que-tier-v1', 'questions': {i: ans[i] for i in (q['id'] for q in ques)}}
    QS.FILE.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    for i, v in d[ck]['questions'].items(): print(f"{i}: {v['tier']} - {v.get('reason', '')}")
    print(f'stored in {QS.FILE} with confirmed_by null; a person confirms with: python3 que_tier.py confirm {ck} "<name, date>"')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['confirm']:
        d = QS.load(); d[a[1]]['confirmed_by'] = a[2]; QS.FILE.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); print('confirmed', a[1])
    else: main(a[0], a[1], a[2], float(a[a.index('--cap-usd') + 1]) if '--cap-usd' in a else 0.5)
