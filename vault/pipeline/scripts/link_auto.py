#!/usr/bin/env python3
"""Automatic link work before the human link review (JP, 2026-12-05).
  run(M)    1. link_stance.run: Sonnet 5.5 proposes Supports or Refutes for every CLM to QUE and EVD to CLM link, proposes a claim for EVDs that have none.
            2. link_opus_check.run: Claude Opus 5.5, independent of Sonnet, judges every link the models flagged (it sees only the two texts).
            3. apply_opus: for each flagged link that has no decision yet, Opus's verdict decides it (remove stays removed; keep and weak are kept, weak with a note) and Opus's stance replaces Sonnet's.
  4. link_opus_check.run_new: Opus 5.5 also checks the new EVD to CLM links Sonnet proposed and the EVDs for which Sonnet found no claim (link_check_opus_new.json; shown in the Links tab, not applied).
  The human still reviews in the Links tab of LIVES - Monitor (apply_links.py); a human decision is applied after this and overrides it.
  python3 link_auto.py RUN_ID [--apply-only]"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import link_review as LR, lives_stages as LS
BY = 'Opus 5.5'


def apply_opus(M):
    f = M.dir / 'link_check_opus.json'
    if not f.exists(): print('link_auto: no Opus check to apply'); return
    O = json.loads(f.read_text(encoding='utf-8')); n_rm = n_keep = n_weak = n_st = 0
    for ck, v in O.items():
        for key, x in v.items():
            a, b = key.split('|'); clm, tgt = (b, a) if a.startswith('E-') else (a, b)
            d = json.loads((M.dir / ck / 'drafts.json').read_text(encoding='utf-8'))['finals']
            n = (d.get(clm) or {}).get('node') or {}
            if tgt not in LS.links_of(n): continue                                  # already removed
            if ((n.get('jp_link_review') or {}).get(tgt) or {}).get('decision') in LR.OK: continue   # a decision exists (a human one wins)
            dec = 'remove' if x['verdict'] == 'remove' else 'keep'
            LR.decide(M, ck, clm, tgt, dec, note=f"{BY} {x['verdict']}: {x['why']}", by=BY)
            n_rm += dec == 'remove'; n_keep += x['verdict'] == 'keep'; n_weak += x['verdict'] == 'weak'
            if dec == 'keep':
                dd = json.loads((M.dir / ck / 'drafts.json').read_text(encoding='utf-8')); e = dd['finals'][clm]['node'].setdefault('link_stance', {}).setdefault(tgt, {})
                if e.get('stance') != x['stance']: e['sonnet_stance'] = e.get('stance'); n_st += 1
                e.update(stance=x['stance'], why=x['why'], by=BY)
                (M.dir / ck / 'drafts.json').write_text(json.dumps(dd, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'link_auto: {BY} removed {n_rm}, kept {n_keep}, kept as weak {n_weak}; stance changed on {n_st}')


def apply_new(M, by=BY):
    """Adds the proposed EVD to CLM links that Opus 5.5 kept or marked weak (link_check_opus_new.json). Used after a human says to link them (JP, 2026-12-05); not part of run()."""
    f = M.dir / 'link_check_opus_new.json'; O = json.loads(f.read_text(encoding='utf-8')); n_add = 0
    for ck, v in O.items():
        d = json.loads((M.dir / ck / 'drafts.json').read_text(encoding='utf-8')); fin = d['finals']
        for key, x in v['links'].items():
            e, c = key.split('|')
            if x['verdict'] == 'remove' or e in (fin[c]['node'].get('supports') or []): continue
            n = fin[c]['node']; n.setdefault('supports', []).append(e)
            n.setdefault('link_reasons', {})[e] = f"added after a person approved Opus 5.5's check ({x['verdict']}): {x['why']}"
            n.setdefault('link_stance', {})[e] = {'stance': x['stance'], 'why': x['why'], 'by': by, 'added_by_proposal': True}; n_add += 1
            fin[e]['node']['proposed_clm_applied'] = c
        (M.dir / ck / 'drafts.json').write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'link_auto: {n_add} proposed EVD to CLM link(s) added')


def prune_dangling(M):
    """Remove links to nodes that no longer exist (removed at node review); backup drafts.before-prune-links.json."""
    import json, shutil
    for ck in M.m['papers']:
        f = M.dir / ck / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); fin = d['finals']; n = 0
        for v in fin.values():
            nd = v['node']
            for k in ('answers_QUE', 'supports', 'refutes'):
                if isinstance(nd.get(k), list):
                    keep = [t for t in nd[k] if t in fin]; n += len(nd[k]) - len(keep); nd[k] = keep
            for k in ('link_doubts', 'link_stance'):
                if isinstance(nd.get(k), dict):
                    for t in [t for t in nd[k] if t not in fin]: del nd[k][t]
        if n:
            b = M.dir / ck / 'drafts.before-prune-links.json'
            if not b.exists(): shutil.copy(f, b)
            f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); print(f'pruned {n} dangling links in {ck[:30]}')


def run(M):
    import link_stance as LST, link_opus_check as LCK
    prune_dangling(M)
    LST.run(M.m['run_id']); LCK.run(M.m['run_id']); apply_opus(M); LCK.run_new(M.m['run_id'])   # run_new only checks the proposed new links and the EVDs with no claim; it applies nothing


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__)
    else:
        import lives_run as LRN, call_logger as cl; cl.load_env(); M = LRN.Manifest(a[0])
        apply_new(M) if '--apply-new' in a else apply_opus(M) if '--apply-only' in a else run(M)
