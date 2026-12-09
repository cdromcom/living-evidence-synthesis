#!/usr/bin/env python3
"""README.md for the Drive folder of one batch (JP, 2026-12-07): aims, methods, costs (time and money) and validation status, written from the run files.
  python3 batch_readme.py --label "Main Batch 02" --runs RUN1 RUN2 ... [--pangram-usd 33.01] [--not-checked "text" ...] [--aim "text"] [--out FILE]
Reads runs/RUN/manifest.json, calls.jsonl and timing_report.md. Writes runs/_readme/<label>.md unless --out is given. Upload to the Drive batch folder (both the 02 and the 03 folder) is done by Claude with the Drive connector.
Money: extraction through verification is the manifest spent_usd; SRC and node pages are the per-call cost in the notes of calls.jsonl (batch calls cost half of cost_usd_est, which is the standard price); Pangram is given with --pangram-usd because it is not in calls.jsonl."""
import argparse, collections, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

RUNS = Path(__file__).resolve().parent.parent / 'runs'
NY = ZoneInfo('America/New_York')
LATE = ('src_', 'node_task')


def iso(s): return datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(timezone.utc) if s.endswith(('Z',)) or '+' in s[10:] else datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
def ny(d): return d.astimezone(NY).strftime('%Y-%m-%d %H:%M')
def hm(sec): return f'{int(sec // 3600)} h {int(sec % 3600 // 60)} min'


def load(run):
    d = RUNS / run; m = json.load(open(d / 'manifest.json')); calls = []
    for l in open(d / 'calls.jsonl'):
        try: calls.append(json.loads(l))
        except Exception: pass
    tr = d / 'timing_report.md'; mins = None
    if tr.exists():
        r = re.search(r'Total of stage times\*\*? \|[^|]*\|\s*\*{0,2}([\d.]+)', tr.read_text(encoding='utf-8'))
        mins = float(r.group(1)) if r else None
    ver = d / 'content_verification.jp-approved.tsv'; nver = (sum(1 for _ in open(ver, encoding='utf-8')) - 1) if ver.exists() else None
    return m, calls, mins, nver


def call_cost(c):
    r = re.search(r'cost_usd=([\d.]+)', c.get('notes') or ''); return float(r.group(1)) if r else (c.get('cost_usd_est') or 0.0)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--label', required=True); ap.add_argument('--runs', nargs='+', required=True); ap.add_argument('--pangram-usd', type=float); ap.add_argument('--not-checked', action='append', default=[]); ap.add_argument('--aim', default=''); ap.add_argument('--out'); a = ap.parse_args()
    data = {r: load(r) for r in a.runs}; allcalls = [c for _, cs, _, _ in data.values() for c in cs]
    npapers = sum(len([1 for p in m['papers'].values() if not p.get('failed')]) for m, _, _, _ in data.values())
    questions = {m['question'] for m, *_ in data.values()}
    L = [f'# {a.label}: README', '', f'Written {datetime.now(NY).strftime("%Y-%m-%d %H:%M")} (New York time) by `batch_readme.py` from the run files (manifest.json, calls.jsonl, timing_report.md). Money and time are estimates from those logs, not invoices. A person has checked only what the Validation section says.', '']
    L += ['## Aims', '']
    if a.aim: L += [a.aim, '']
    for q in sorted(questions): L += ['Research question put to every paper:', '', f'> {q}', '']
    L += [f'{npapers} papers in {len(a.runs)} runs: ' + ', '.join(f'{r} ({len([1 for p in m["papers"].values() if not p.get("failed")])})' for r, (m, *_) in data.items()) + '.', '']
    L += ['## Methods', '', 'Stages that every run records, with the models and prompts of the manifests:', '', '| Stage | Model | Mode | Calls |', '| --- | --- | --- | --- |']
    g = collections.OrderedDict()
    for c in sorted(allcalls, key=lambda c: c.get('ts_utc') or ''):
        mode = (re.search(r'mode=(\w+)', c.get('notes') or '') or [None, '?'])[1]; k = (c['step'], c.get('model') or '?', mode); g[k] = g.get(k, 0) + 1
    for (s, mo, md), n in g.items(): L.append(f'| {s} | {mo} | {md} | {n:,} |')
    pr = {}
    for m, *_ in data.values(): pr.update(m.get('prompts', {}))
    L += ['', 'Prompt files: ' + ', '.join(f'`{v}`' for v in sorted(set(pr.values()))) + '.', '', 'Script-based quality signals (no model): provenance (OpenAlex, DOAJ, OpenCitations, PubPeer), live links, code and data repository checks, FAIR checks, 18 statistical checks, grounding quotes. Pangram AI-writing check on the papers it was run for, bulk route, references removed. After the export, `lives_run.py` stops the run if a paper lacks these script-based rows.', '',
          'Human check stops in each run: question merges, question tiers, node review (QUE, CLM, EVD, CVT), link review, content verification.', '']
    L += ['## Costs', '', '### Money (US dollars)', '', '| Run | Extraction through verification (manifest `spent_usd`) | SRC and node pages (per-call cost) | Papers |', '| --- | --- | --- | --- |']
    te = ts = 0.0
    for r, (m, cs, _, _) in data.items():
        e = float(m.get('spent_usd') or 0); s = sum(call_cost(c) for c in cs if c['step'].startswith(LATE)); te += e; ts += s
        L.append(f'| {r} | {e:.2f} | {s:.2f} | {len([1 for p in m["papers"].values() if not p.get("failed")])} |')
    tot = te + ts + (a.pangram_usd or 0)
    L += [f'| **Total** | **{te:.2f}** | **{ts:.2f}** | **{npapers}** |', '']
    L += [f'Pangram: ' + (f'${a.pangram_usd:.2f}' if a.pangram_usd is not None else 'not given (not recorded in calls.jsonl)') + '.', f'Total{"" if a.pangram_usd is not None else " without Pangram"}: **${tot:.2f}**, or ${tot / max(npapers, 1):.2f} per paper.', '']
    L += ['### Time', '', '| Run | Started (New York) | Last model call (New York) | Extract and rate, summed stage minutes |', '| --- | --- | --- | --- |']
    starts = []; ends = []; tm = 0.0
    for r, (m, cs, mins, _) in data.items():
        st = iso(m['created_utc']); en = max((iso(c['ts_utc']) for c in cs if c.get('ts_utc')), default=st); starts.append(st); ends.append(en); tm += mins or 0
        L.append(f'| {r} | {ny(st)} | {ny(en)} | {mins if mins is not None else "n/a"} |')
    L += ['', f'Clock time from the first start to the last model call: **{hm((max(ends) - min(starts)).total_seconds())}** ({ny(min(starts))} to {ny(max(ends))}), including the waits at the human check stops. Summed extract-and-rate stage minutes: {tm:.0f} (runs overlapped, so this is not clock time). Time spent by people at the check stops is not logged.', '']
    L += ['## Validation status', '', '| Run | Run status | `jp_review` | ' + ' | '.join(['question_merges', 'question_tiers', 'node_review', 'link_review', 'content_verification']) + ' | JP-approved content rows |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for r, (m, _, _, nver) in data.items():
        gt = m.get('gates', {}); cells = [(gt.get(k, {}).get('status', 'not run') + (f' ({gt[k]["by"]})' if gt.get(k, {}).get('by') else '')) for k in ('question_merges', 'question_tiers', 'node_review', 'link_review', 'content_verification')]
        L.append(f'| {r} | {m["status"]} | {m.get("jp_review")} | ' + ' | '.join(cells) + f' | {nver if nver is not None else "n/a"} |')
    L += ['', '`jp_review` is the run-level record that JP has reviewed the spot-check sheets; "pending" means it has not been recorded.', '', '**Not checked or not finished:**', '']
    L += [f'- {x}' for x in a.not_checked] or ['- Nothing listed for this batch; add items with --not-checked.']
    L += ['', 'All pages and ratings in this batch were written by models. Quality signal rows carry the checker scores so a person can see where a quote is doubted.', '']
    out = Path(a.out) if a.out else RUNS / '_readme' / (re.sub(r'[^A-Za-z0-9]+', '-', a.label).strip('-').lower() + '-README.md'); out.parent.mkdir(parents=True, exist_ok=True); out.write_text('\n'.join(L), encoding='utf-8'); print(out)


if __name__ == '__main__': main()
