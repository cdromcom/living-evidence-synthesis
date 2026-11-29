#!/usr/bin/env python3
"""Apply human-approved claim rewrites (JP, 2026-11-28): a claim split into several, or several merged and rewritten, with no model call. The evidence and quotes are the ones already extracted; only the claim
nodes and their links change. For each paper in the spec file:
  1. drafts.json is copied to drafts.before-claim-rewrite.json (once)
  2. the replaced CLM nodes are removed and the new ones written (statement, supports, answers_QUE, quote of the claim they come from), with the writing-rules check, status 'rewritten, approved by JP', and
     author 'sol (rewritten by Claude Sonnet 5.5 at JP's request)'. They have not been through the node-detail check or the decision models.
  3. the Claim bullets of the saved SRC answer are replaced (a new text file next to src_write_response.json; the original is kept)
  4. the old CLM pages are removed from sysrev/dgraph/claims so that write_nodes.py writes the new ones
Then run write_src.py with --saved-answer <that text file> and write_nodes.py.
  python3 apply_claim_rewrites.py SPEC.json [--dry]
Spec: {"papers": [{"run": "...", "paper": "folder", "citekey": "...", "rewrites": [{"replaces": ["C-C1"], "quote_from": "C-C1", "new": [{"id": "C-C1a", "statement": "...", "supports": ["E-F1"], "answers_QUE": ["Q-Q1"]}]}]}]}"""
import json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, config as C, lives_stages as LS, node_names as N

DG = C.VAULT / 'sysrev' / 'dgraph'


def apply(spec, dry=False):
    for p in spec['papers']:
        pdir = cl.RUNS / p['run'] / p['paper']; f = pdir / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); fin = d['finals']; old_nodes = {k: v['node'] for k, v in fin.items()}
        if not dry and not (pdir / 'drafts.before-claim-rewrite.json').exists(): shutil.copy2(f, pdir / 'drafts.before-claim-rewrite.json')
        prev = pdir / 'src_write_answer.claims-rewritten.txt'   # earlier rewrites of this paper are kept
        text = prev.read_text(encoding='utf-8') if prev.exists() else json.loads((pdir / 'src_write_response.json').read_text(encoding='utf-8'))['res']['text']; removed_stems = []
        for rw in p['rewrites']:
            new_ids = [n['id'] for n in rw['new']]
            for rid in rw['replaces']:
                if rid in fin: removed_stems.append(N.node_stem(fin[rid]['node'])); del fin[rid]
            for n in rw['new']:
                src = old_nodes[n.get('quote_from') or rw.get('quote_from') or rw['replaces'][0]]
                node = {'id': n['id'], 'type': 'CLM', 'source_id': re.sub(r'^C-C(\d+)[a-z]?$', r'C\1', n['id']), 'answers_QUE': n.get('answers_QUE') or src.get('answers_QUE', []), 'statement': n['statement'], 'quote': n.get('quote') or src['quote'], 'supports': n['supports'], '_paper': p['paper']}
                fin[n['id']] = {'node': {k: v for k, v in node.items() if k != '_paper'}, 'author': "sol (rewritten by Claude Sonnet 5.5 at JP's request)", 'how': 'claim rewrite 2026-11-28, approved by JP; not rechecked by the decision models', 'writing_rules': LS.writing_rules(node, set()), 'status': 'rewritten, approved by JP'}
            # saved SRC answer: bullets of the replaced claims become bullets of the new ones, at the place of the first replaced claim
            bullets = [f'- [[{i}]] {next(n["statement"] for n in rw["new"] if n["id"] == i)}' for i in new_ids]; first = True
            for rid in rw['replaces']:
                pat = re.compile(rf'^- \[\[{re.escape(rid)}\]\].*\n?', re.M)
                text = pat.sub(('\n'.join(bullets) + '\n') if (first and bullets) else '', text, count=1); first = False
        if dry: print(p['paper'], 'dry run; would remove', removed_stems); continue
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); (pdir / 'src_write_answer.claims-rewritten.txt').write_text(text, encoding='utf-8')
        for st in set(removed_stems):   # old pages (a page of the same name that a new claim reuses is rewritten by write_nodes.py anyway)
            fp = DG / 'claims' / f'{st}.md'
            if fp.exists() and 'status: "test, not validated"' in fp.read_text(encoding='utf-8')[:3000]: fp.unlink()
        print(f"{p['paper']}: {sum(len(r['new']) for r in p['rewrites'])} claim(s) written, replacing {sum(len(r['replaces']) for r in p['rewrites'])}")


if __name__ == '__main__':
    apply(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')), '--dry' in sys.argv)
