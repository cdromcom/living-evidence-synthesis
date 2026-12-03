#!/usr/bin/env python3
"""Fill missing abstracts through the Semantic Scholar batch endpoint (JP, 2026-12-01).
  python3 s2_hydrate.py smoke [N]   N records (default 100) with a DOI and no abstract; prints how many get an abstract
  python3 s2_hydrate.py run         all such records -> ~/.cache/lives-bench/screening/s2_abstracts.json (Source id -> abstract)
Key: SEMANTIC_SCHOLAR_API_KEY in ~/.config/lives-ai-raters/.env (sent as x-api-key; never printed)."""
import glob, json, os, re, sys, time, urllib.request, urllib.error
from pathlib import Path
import call_logger as cl
cl.load_env()
DAILY = Path.home() / '.cache/lives-bench/screening/daily'; OUT = Path.home() / '.cache/lives-bench/screening/s2_abstracts.json'
URL = 'https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract,externalIds'


def missing():
    S = {}
    for f in sorted(glob.glob(str(DAILY / 'rows_2026*.json'))):
        d = json.load(open(f)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r)); doi = (x['DOI'] or '').strip(); doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', doi)
            if x['Source id'] and doi and not (x['Abstract'] or '').strip(): S[x['Source id']] = doi
    return S


def batch(dois):
    body = json.dumps({'ids': ['DOI:' + d for d in dois]}).encode()
    for t in range(8):
        req = urllib.request.Request(URL, body, {'Content-Type': 'application/json', 'x-api-key': os.environ['SEMANTIC_SCHOLAR_API_KEY']})
        try: return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503): print('retry', e.code, t, flush=True); time.sleep(10 * (t + 1)); continue
            raise
    raise RuntimeError('too many retries')


def hydrate(S):
    got = json.loads(OUT.read_text()) if OUT.exists() and len(S) > 300 else {}; done = Path(str(OUT) + '.done'); seen = set(done.read_text().split('\n')) if done.exists() and len(S) > 300 else set()
    ids = [k for k in S if k not in seen]
    for i in range(0, len(ids), 100):
        ch = ids[i:i + 100]; res = batch([S[k] for k in ch])
        for k, r in zip(ch, res):
            if r and r.get('abstract'): got[k] = r['abstract']
        seen.update(ch); OUT.write_text(json.dumps(got, ensure_ascii=False)); done.write_text('\n'.join(seen)); print(i + len(ch), 'done,', len(got), 'abstracts', flush=True); time.sleep(2)
    return got


if __name__ == '__main__':
    S = missing(); print(len(S), 'records with a DOI and no abstract')
    if sys.argv[1] == 'smoke':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 100; sub = dict(list(S.items())[:n]); t = time.time(); got = hydrate(sub)
        print(f'smoke: {len(got)} of {len(sub)} got an abstract in {time.time()-t:.0f}s'); [print(' ', sub[k], '|', v[:90]) for k, v in list(got.items())[:3]]
        print('missing examples:', list(sub.values())[:0] or [sub[k] for k in sub if k not in got][:3])
    else:
        got = hydrate(S); OUT.write_text(json.dumps(got, ensure_ascii=False)); print('run:', len(got), 'of', len(S), '->', OUT)
