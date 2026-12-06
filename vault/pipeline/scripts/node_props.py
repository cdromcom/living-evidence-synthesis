#!/usr/bin/env python3
"""Gives every node page of a paper the properties that the older node pages carried (JP, 2026-12-05): the quality tags of the paper's SRC page (appraisal/, rigor/, top/, trust/, integrity/, transparency/ and the like) in `tags`, the properties `appraisal_overall` (L<low>-M<medium>-H<high>) and `tripod_llm_pct` (for example 64pct) copied from the SRC page, and for a QUE page `summary`, `que_tier`, `que_tier_reason` and `answers_RQ` from config/que_tiers.json. A node whose first paper is another paper (a question merged from two papers) keeps the first paper's values. Runs after write_nodes.py and src_node_props.py (write_nodes.py calls it at the end); safe to run again.
Usage: python3 node_props.py CITEKEY [CITEKEY ...]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'; SRC = DG / 'source'; FOLDERS = ('questions', 'claims', 'evidence', 'caveats')
OWN = ('appraisal_overall', 'tripod_llm_pct', 'que_tier', 'que_tier_reason', 'answers_RQ', 'summary_added')


def _split(t):
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    return (m.group(1).split('\n'), t[m.end():]) if m else (None, t)


def src_values(ck):
    t = (SRC / f'{ck}.md').read_text(encoding='utf-8'); fm, _ = _split(t)
    tags = []; on = False
    for l in fm:
        if l.startswith('tags:'): on = True; continue
        if on and l.startswith('  - '): tags.append(l[4:].strip().strip('"'))
        elif on: break
    qa = re.search(r'Quality appraisal count\*\* \| (\d+) low, (\d+) medium, (\d+) high', t); tr = re.search(r'TRIPOD-LLM compliance\*\* \| (\d+)%', t)
    return [x for x in tags if x != 'dg/source'], (f'L{qa.group(1)}-M{qa.group(2)}-H{qa.group(3)}' if qa else ''), (f'{tr.group(1)}pct' if tr else '')


def _q(s): return json.dumps(s, ensure_ascii=False)


def apply(ck):
    tags, overall, tri = src_values(ck); T = json.load(open(C.VAULT / 'pipeline/config/que_tiers.json')).get(ck, {}).get('questions', {}); n = 0
    for fol in FOLDERS:
        for f in sorted((DG / fol).glob('*.md')):
            t = f.read_text(encoding='utf-8'); fm, body = _split(t)
            if fm is None or not any(l.strip() == f'citekey: {ck}' for l in fm): continue   # the node's first paper is this paper
            did = next((l.split(':', 1)[1].strip() for l in fm if l.startswith('draftID:')), '')
            out = []; i = 0; have = set(); is_que = fol == 'questions'
            while i < len(fm):
                l = fm[i]
                if re.match(r'^(appraisal_overall|tripod_llm_pct|que_tier|que_tier_reason|answers_RQ):', l): i += 1; continue
                if is_que and l.startswith('summary:'): have.add('summary')
                out.append(l); i += 1
                if l.startswith('aliases:'):   # a question merged from two papers can list the same wording twice
                    seen = set()
                    while i < len(fm) and fm[i].startswith('  - '):
                        if fm[i] not in seen: seen.add(fm[i]); out.append(fm[i])
                        i += 1
                if l.startswith('tags:'):
                    cur = []
                    while i < len(fm) and fm[i].startswith('  - '): cur.append(fm[i]); out.append(fm[i]); i += 1
                    present = {x[4:].strip().strip('"') for x in cur}; out += [f'  - {_q(x)}' for x in tags if x not in present]
            if not any(x.startswith('cssclasses:') for x in out): out += ['cssclasses:', '  - dg-node']   # enables dg-bullet-spacing.css
            if overall: out.append(f'appraisal_overall: {overall}')
            if tri: out.append(f'tripod_llm_pct: {tri}')
            if is_que:
                q = T.get(did.replace('"', ''), {}); title = next((l.split(':', 1)[1].strip() for l in fm if l.startswith('title:')), '""')
                if 'summary' not in have: out.append(f'summary: {title}')
                if q: out += [f'que_tier: {q["tier"]}', f'que_tier_reason: {_q(q.get("reason", ""))}'] + ([f'answers_RQ: {_q(q["answers_RQ"])}'] if q.get('answers_RQ') else [])
            f.write_text('---\n' + '\n'.join(out) + '\n---\n' + body, encoding='utf-8'); n += 1
    return {'pages': n, 'tags_added_per_page': len(tags), 'appraisal_overall': overall, 'tripod_llm_pct': tri}


if __name__ == '__main__':
    for ck in sys.argv[1:]: print(ck, apply(ck))
