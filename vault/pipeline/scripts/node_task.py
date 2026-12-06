#!/usr/bin/env python3
"""Gives every QUE and EVD page a task type (JP, 2026-12-05): the front-matter property `taskType` (one of the 10 task labels of prompts/pird-ot-v1.md, or Other) and a tag `task/<slug>`, so people can find content by task type. Sonnet 5.5 labels each node from its own text in one batch per run (prompts/node-task-v1.md); answers are cached in pipeline/provenance/node-task-types.json keyed by nodeID, so only new nodes are sent. Run by write_nodes.py after node_props.py.
Usage: python3 node_task.py [CITEKEY ...]   (no argument: every QUE and EVD page)  [--dry]"""
import json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'; CACHE = C.VAULT / 'pipeline/provenance/node-task-types.json'; PROMPT = 'pipeline/prompts/node-task-v1.md'
LABELS = ['Risk-of-bias and critical appraisal', 'Reporting-guideline adherence and misreporting', 'Review generation and recommendation', 'Score and decision prediction', 'Plagiarism and AI-generated text detection',
          'Replication and reproducibility', 'Error detection', 'Claim verification and conclusion judging', 'Novelty assessment', 'Ethics and compliance review', 'Other']
STAGE = 'node_task'; EFFORT = 'low'; MAX_TOKENS = 6000


def slug(l): return re.sub(r'[^a-z0-9]+', '-', l.lower()).strip('-')


def _fm(t):
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    return (m.group(1).split('\n'), t[m.end():]) if m else (None, t)


def val(fm, k):
    for l in fm:
        if l.startswith(k + ':'): return l.split(':', 1)[1].strip().strip('"')
    return ''


def nodes(only=None):
    out = []
    for fol, typ in (('questions', 'QUE'), ('evidence', 'EVD')):
        for f in sorted((DG / fol).glob('*.md')):
            t = f.read_text(encoding='utf-8'); fm, body = _fm(t)
            if fm is None or (only and val(fm, 'citekey') not in only): continue
            text = val(fm, 'title') or f.stem
            if typ == 'EVD':
                m = re.search(r'^## Evidence\s*\n\s*\n(.+)', body, re.M); text = (m.group(1).strip() if m else text)[:600]
            out.append({'file': f, 'type': typ, 'nodeID': val(fm, 'nodeID'), 'draftID': val(fm, 'draftID'), 'citekey': val(fm, 'citekey'), 'run': val(fm, 'run_id'), 'text': text})
    return out


def classify(items, cap=2.0):
    import write_src as W
    cache = json.loads(CACHE.read_text(encoding='utf-8')) if CACHE.exists() else {}
    todo = [n for n in items if n['nodeID'] and n['nodeID'] not in cache]
    byrun = {}
    for n in todo: byrun.setdefault(n['run'], {}).setdefault(n['citekey'], []).append(n)
    sysm = W.system_prompt(PROMPT)
    for run, papers in byrun.items():
        dirs = {ck: C.VAULT / 'pipeline/provenance/node-task' / ck for ck in papers}
        for d in dirs.values(): d.mkdir(parents=True, exist_ok=True)
        reqs = {ck: W.L.Req(f'{ck}__{STAGE}', W.TOOLS_MODEL, 'NODES:\n' + '\n'.join(f'{n["draftID"]} [{n["type"]}] {n["text"]}' for n in ns), system=sysm, effort=EFFORT, max_tokens=MAX_TOKENS) for ck, ns in papers.items()}
        res, _, _ = W.run_stage(run, STAGE, W.TOOLS_MODEL, EFFORT, PROMPT, reqs, dirs, MAX_TOKENS, cap)
        for ck, ns in papers.items():
            try: a = json.loads(re.search(r'\{.*\}', res[ck].text, re.S).group(0))['nodes']
            except Exception: print(f'{ck}: answer was not the expected JSON; its nodes keep no task type'); continue
            by = {x.get('id'): x for x in a}
            for n in ns:
                x = by.get(n['draftID'])
                if x and x.get('task') in LABELS: cache[n['nodeID']] = {'task': x['task'], 'why': x.get('why', ''), 'model': W.TOOLS_MODEL, 'date': time.strftime('%Y-%m-%d')}
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding='utf-8')
    return cache


def apply(only=None, dry=False):
    items = nodes(only); cache = classify(items) if not dry else json.loads(CACHE.read_text(encoding='utf-8') if CACHE.exists() else '{}'); n = 0
    for it in items:
        c = cache.get(it['nodeID'])
        if not c: continue
        f = it['file']; t = f.read_text(encoding='utf-8'); fm, body = _fm(t)
        out = []; i = 0
        while i < len(fm):
            l = fm[i]
            if l.startswith('taskType:'): i += 1; continue
            out.append(l); i += 1
            if l.startswith('tags:'):
                while i < len(fm) and fm[i].startswith('  - '):
                    if not fm[i].strip().strip('-').strip().strip('"').startswith('task/'): out.append(fm[i])
                    i += 1
                out.append(f'  - "task/{slug(c["task"])}"')
        out.append(f'taskType: {json.dumps(c["task"])}')
        new = '---\n' + '\n'.join(out) + '\n---\n' + body
        if new != t:
            n += 1
            if not dry: f.write_text(new, encoding='utf-8')
    return n


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if x != '--dry']; print('pages with a task type written:', apply(args or None, '--dry' in sys.argv))
