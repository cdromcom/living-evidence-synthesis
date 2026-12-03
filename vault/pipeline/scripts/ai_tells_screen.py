#!/usr/bin/env python3
"""Optional count of AI-writing tells in abstracts with Claude Haiku 5.5 (batch API); a pattern count, not evidence of authorship (JP, 2026-12-02).

  python3 ai_tells_screen.py build [--xlsx FILE [--sheet TITLE]]   records from the rows files in env LIVES_ABS_ROWS (comma-separated, in ~/.cache/lives-bench/screening/daily) or from a candidate tab (columns Title, Abstract, Source id);
                                                                   writes requests.json to env LIVES_TELLS_OUT or ~/.cache/lives-bench/screening/ai_tells; prints the count and the estimated batch cost; empty abstracts are not sent ('No abstract')
  python3 ai_tells_screen.py smoke     20 records through the standard (non-batch) mode: checks that the answers parse
  python3 ai_tells_screen.py submit    submits the batch and stores job.json
  python3 ai_tells_screen.py wait      polls until the batch ends, then writes answers.jsonl and prints the actual cost
  python3 ai_tells_screen.py tsv       writes tells.tsv (source_id, category, tells_text) for every record in the original order
System prompt: prompts/ai-tells-v1.md (the part above '## Notes'). Model: T.MODEL, or env LIVES_TELLS_MODEL."""
import json, os, sys, time
from pathlib import Path
import llm_batch as L
import llm_title_screen as T

MODEL = os.environ.get('LIVES_TELLS_MODEL') or T.MODEL
OUT = Path(os.environ.get('LIVES_TELLS_OUT') or Path.home() / '.cache/lives-bench/screening/ai_tells')
DAILY = Path.home() / '.cache/lives-bench/screening/daily'
PROMPT = Path(__file__).resolve().parents[1] / 'prompts/ai-tells-v1.md'


def load_system(path=PROMPT): return path.read_text(encoding='utf-8').split('## Notes')[0].split('\n', 1)[1].strip()


def parse(text):
    try:
        a = json.loads(text[text.index('{'):text.rindex('}') + 1]); t = a['tells']; int(a['count'])
        if not isinstance(t, list): return None
        t = [str(x) for x in t][:6]
        return {'count': len(t), 'tells': t}
    except Exception: return None


def category(count, has_abstract=True):
    if not has_abstract: return 'No abstract'
    return 'None (0)' if count <= 0 else 'Low (1-2)' if count <= 2 else 'Medium (3-4)' if count <= 4 else 'High (5+)'


def tells_text(count, tells): return '' if count == 0 else f'{count}: ' + '; '.join(tells)


def records(xlsx=None, sheet=None):
    S = {}
    if xlsx:
        import openpyxl
        wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True); ws = wb[sheet] if sheet else wb.active
        it = ws.iter_rows(values_only=True); H = [str(h or '').strip() for h in next(it)]
        for r in it:
            x = dict(zip(H, r)); t = str(x.get('Title') or '').strip(); sid = str(x.get('Source id') or '').strip() or t
            if not sid: continue
            assert sid not in S, sid
            S[sid] = (t, str(x.get('Abstract') or '').strip())
        return S
    for n in os.environ['LIVES_ABS_ROWS'].split(','):
        d = json.load(open(DAILY / n)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r)); sid = x['Source id']
            assert sid and sid not in S, sid
            S[sid] = (x['Title'].strip(), (x.get('Abstract') or '').strip())
    return S


def reqs(S): return [L.Req(i, MODEL, f'Abstract: {a}', system=load_system(), effort='none', max_tokens=150) for i, (t, a) in S.items() if a]


def load():
    S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); return {i: tuple(v) for i, v in S.items()}


if __name__ == '__main__':
    cmd = sys.argv[1]; OUT.mkdir(parents=True, exist_ok=True)
    if cmd == 'build':
        a = sys.argv[2:]; S = records(a[a.index('--xlsx') + 1] if '--xlsx' in a else None, a[a.index('--sheet') + 1] if '--sheet' in a else None)
        (OUT / 'requests.json').write_text(json.dumps(S, ensure_ascii=False), encoding='utf-8')
        send = [v for v in S.values() if v[1]]; sl = len(load_system()) / 4
        tin = sum(len(v[1]) / 4 + sl + 30 for v in send); tout = 40 * len(send)
        print(len(S), 'records;', len(send), 'with abstract,', len(S) - len(send), 'No abstract; estimated batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3))
    elif cmd == 'smoke':
        keep = dict([kv for kv in load().items() if kv[1][1]][:20])
        res = L.run_standard(reqs(keep), workers=4)
        for i, r in res.items(): print(keep[i][0][:70], '->', parse(r.text) if r.ok else r.err)
        print('tokens in/out', sum(r.tin for r in res.values()), sum(r.tout for r in res.values()))
    elif cmd == 'submit':
        job = L.submit_batch(reqs(load())); (OUT / 'job.json').write_text(json.dumps(job), encoding='utf-8'); print('submitted', job['id'], job['n'], 'requests')
    elif cmd == 'wait':
        job = json.loads((OUT / 'job.json').read_text(encoding='utf-8'))
        while L.poll_batch(job) == 'running': time.sleep(60)
        res = L.fetch_batch(job); ok = bad = tin = tout = 0
        with open(OUT / 'answers.jsonl', 'w', encoding='utf-8') as f:
            for i, r in res.items():
                a = parse(r.text) if r.ok else None
                if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
                else: bad += 1
        print('answers', ok, 'failed or unparsed', bad, 'tokens in/out', tin, tout, 'actual batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3))
    elif cmd == 'tsv':
        S = load(); A = {}
        for line in (OUT / 'answers.jsonl').read_text(encoding='utf-8').splitlines():
            if line.strip(): j = json.loads(line); A[j['id']] = j
        clean = lambda s: str(s).replace('\t', ' ').replace('\n', ' ')
        with open(OUT / 'tells.tsv', 'w', encoding='utf-8') as f:
            f.write('source_id\tcategory\ttells_text\n')
            for i, (t, ab) in S.items():
                if not ab: c, tx = category(0, False), ''
                elif i in A: c, tx = category(A[i]['count']), tells_text(A[i]['count'], A[i]['tells'])
                else: c, tx = 'Not answered', ''
                f.write(f'{clean(i)}\t{c}\t{clean(tx)}\n')
        print('wrote', OUT / 'tells.tsv', len(S), 'rows')
