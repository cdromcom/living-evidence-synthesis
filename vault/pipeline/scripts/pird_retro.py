#!/usr/bin/env python3
"""Retroactive PIRD-OT extraction for the candidate rows that have no Sonnet / PIRD-OT values yet (JP, 2026-12-09: the Decision must follow from PIRD on every tab).

  python3 pird_retro.py build            reads the sort backup of every 'Candidates by source: ...' tab, takes the rows that are not duplicates and have no 'Sonnet: study type' value, removes repeated titles, writes requests.json and chunk_NN.json (at most CHUNK records, so every Sonnet batch stays below the USD 10 guard of screen_core)
  python3 pird_retro.py run N            screens chunk N with screen_core.screen (Sonnet 5.5, batch API, the approved PIRD-OT prompt) and writes result_NN.json (keys: source_id -> keys, slots, relevance)
  python3 pird_retro.py status           chunks built, chunks finished, cost so far
Work directory: ~/.cache/lives-bench/screening/pird_retro/
"""
import glob, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
WD = Path.home() / '.cache/lives-bench/screening/pird_retro'; BK = sorted(glob.glob(str(Path.home() / '.cache/lives-bench/screening/daily/backups/sort_2026-12-09/Candidates-*.json')))
CHUNK = 2100
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def build():
    WD.mkdir(parents=True, exist_ok=True); reqs = {}; owners = {}; n_rows = 0
    for f in BK:
        v = json.load(open(f)); h = v[0]; ix = {x: i for i, x in enumerate(h)}; g = lambda r, k: (r[ix[k]] if k in ix and ix[k] < len(r) else '')
        tab = Path(f).stem
        for r in v[1:]:
            title = g(r, 'Title').strip()
            if not title or g(r, 'Decision') == 'duplicate' or g(r, 'Sonnet: study type') != '': continue
            n_rows += 1; k = norm(title) + '|' + norm(g(r, 'Abstract'))[:200]
            if k not in reqs: reqs[k] = {'title': title, 'abstract': g(r, 'Abstract').strip()}
            owners.setdefault(k, []).append(tab)
    items = []
    for n, (k, q) in enumerate(reqs.items()): items.append({'source_id': f'r{n:06d}', 'norm': k, **q})
    (WD / 'requests.json').write_text(json.dumps(items, ensure_ascii=False))
    chunks = [items[i:i + CHUNK] for i in range(0, len(items), CHUNK)]
    for i, c in enumerate(chunks): (WD / f'chunk_{i:02d}.json').write_text(json.dumps(c, ensure_ascii=False))
    print(json.dumps({'rows_needing_extraction': n_rows, 'unique_records': len(items), 'chunks': len(chunks), 'estimated_cost_usd_at_0.0039': round(len(items) * 0.0039, 2), 'at_0.0045': round(len(items) * 0.0045, 2)}))


def run(n):
    import screen_core as SC
    items = json.load(open(WD / f'chunk_{n:02d}.json')); out = WD / f'result_{n:02d}.json'
    if out.exists(): print('chunk', n, 'already done'); return
    res = SC.screen([{'source_id': i['source_id'], 'title': i['title'], 'abstract': i['abstract']} for i in items], str(WD / f'work_{n:02d}'), also_perplexity=False, decider='sonnet')   # Sonnet 5.5 explains with PIRD-OT (JP, 2026-12-17)
    json.dump({r['source_id']: {'relevance': r['relevance'], 'keys': r['sonnet'], 'slots': r['pird'], 'decider': r['decider']} for r in res}, open(out, 'w'), ensure_ascii=False)
    print('chunk', n, 'done', sum(1 for r in res if r['sonnet']), 'of', len(res), 'with Sonnet answers')


def status():
    import glob as G
    ch = len(G.glob(str(WD / 'chunk_*.json'))); done = len(G.glob(str(WD / 'result_*.json'))); cost = 0
    for u in G.glob(str(WD / 'work_*/sonnet_usage.json')):
        for v in json.load(open(u)).values(): cost += v.get('cost_usd') or 0
    print(json.dumps({'chunks': ch, 'finished': done, 'cost_usd_so_far': round(cost, 2)}))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['build']: build()
    elif a[:1] == ['run']: run(int(a[1]))
    elif a[:1] == ['status']: status()
    else: print(__doc__)
