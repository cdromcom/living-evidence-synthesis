#!/usr/bin/env python3
"""Plans the Pangram AI-writing checks for a balance (JP, 2026-12-06). Run this BEFORE any Quality Signals run that would call Pangram.

  python3 pangram_plan.py --balance 26.12            show the plan only
  python3 pangram_plan.py --balance 26.12 --runs RUN1 RUN2 --write    also save config/pangram_budget.json, which ai_writing.item reads

What it does: takes the open-data papers of config/pangram_priority.csv in their order (1 = first), leaves out papers that already have a Pangram result for the same PDF (matched by SHA-256),
counts the words Pangram would receive (PDF text without the References section), prices them, and selects papers in priority order until the next paper no longer fits the balance.
A paper outside the selection is not sent: ai_writing.item records it as 'unavailable' with the reason, so a run never spends credits out of order and never fails with a 402.
Users: report the plan (balance, papers selected, predicted cost and time) with every batch.

Price notice (read before running): Pangram's API bills per word, rounded up to the next 100 words for each request (so short papers cost slightly more per word). The standard route is $0.05 per 100 words (confirmed on Pangram's website by JP, 2026-12-06).
The Bulk API is 20% cheaper, $0.04 per 100 words (first from a secondary summary of Pangram's pricing, https://www.eesel.ai/blog/pangram-4-pricing; confirmed 2026-12-06 when Tu 2026, 19,387 words, took the balance from $10.52 to $2.76, exactly the predicted $7.76), and this pipeline ALWAYS uses it, one one-item bulk job per paper (ai_writing.predict_bulk).
The 2026-12-06 run on the standard route cost $25.25 against a predicted $25.65. Pangram's Python library has no balance call, so the balance is whatever the user reports."""
import argparse, csv, glob, hashlib, json, statistics, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'provenance')); sys.path.insert(0, str(Path(__file__).resolve().parent))
import store, ai_writing as AW

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT.parent
PRIORITY = ROOT / 'config' / 'pangram_priority.csv'
BUDGET = ROOT / 'config' / 'pangram_budget.json'
TIMING = ROOT / 'config' / 'pangram_timing.jsonl'
USD_PER_100 = 0.04            # the Bulk API rate: the pipeline ALWAYS uses the bulk route (JP, 2026-12-06)
USD_PER_100_STANDARD = 0.05   # standard route, shown for comparison only (confirmed on Pangram's website by JP, 2026-12-06)
MARGIN = 1.0   # raise (for example 1.05) if Pangram counts words differently from a whitespace split; a request that no longer fits the balance fails with a 402 and costs nothing


def find_pdf(name):
    return next(iter(VAULT.glob('sysrev/dgraph/source/pdfs/**/' + glob.escape(name))), None)


def done_hashes():
    out = set()
    for p in store.load().get('papers', {}).values():
        for i in p.get('provenance', []):
            if i.get('id') == 'ai-writing' and i.get('status') != 'unavailable' and (i.get('data') or {}).get('pdf_sha256'): out.add(i['data']['pdf_sha256'])
    return out


def run_papers(runs=None):
    """Source PDF name prefixes of every paper in a run manifest (the plan covers papers that belong to a run; the priority file also lists the rest of the corpus)."""
    out = set()
    for m in ([str(ROOT / 'runs' / r / 'manifest.json') for r in runs] if runs else glob.glob(str(ROOT / 'runs' / '*' / 'manifest.json'))):
        ps = json.load(open(m)).get('papers') or {}
        for p in (ps.values() if isinstance(ps, dict) else ps):
            if p.get('source_pdf'): out.add(p['source_pdf'])
    return out


def credits(words):
    return -(-words // 100)


def seconds_per_1000_words():
    if not TIMING.exists(): return None
    rows = [json.loads(l) for l in TIMING.read_text().splitlines() if l.strip()]
    rows = [r for r in rows if r.get('words')]
    return statistics.median(r['seconds'] / r['words'] * 1000 for r in rows) if rows else None


def plan(balance, runs=None):
    done = done_hashes(); rows = []; mine = run_papers(runs)
    for r in list(csv.reader(open(PRIORITY)))[1:]:
        order, pdfname = r[0], r[4]
        if not any(pdfname.startswith(x) or x.startswith(pdfname[:40]) for x in mine): continue
        f = find_pdf(pdfname)
        if not f: rows.append(dict(order=order, pdf=pdfname, words=None, note='PDF not found')); continue
        if hashlib.sha256(f.read_bytes()).hexdigest() in done: continue
        w = len(AW.pdf_text(f).split()); rows.append(dict(order=order, pdf=pdfname, words=w, credits=credits(w), usd=round(credits(w) * USD_PER_100, 2), std_usd=round(credits(w) * USD_PER_100_STANDARD, 2), task=r[3]))
    spent = 0.0; sel = []; blocked = False
    for r in rows:
        if r['words'] is None: continue
        if not blocked and spent + r['usd'] * MARGIN <= balance: spent += r['usd'] * MARGIN; r['selected'] = True; sel.append(r)
        else: blocked = True; r['selected'] = False
    return rows, sel


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('--balance', type=float, required=True, help='Pangram API balance in USD (user-reported)'); ap.add_argument('--runs', nargs='*', help='run ids whose papers are planned (default: every run folder)'); ap.add_argument('--write', action='store_true'); a = ap.parse_args()
    rows, sel = plan(a.balance, a.runs); todo = [r for r in rows if r['words'] is not None]
    sp = seconds_per_1000_words(); sw = sum(r['words'] for r in sel); su = sum(r['usd'] for r in sel)
    print("PRICE NOTICE: Pangram bills per word, rounded up per request: $0.05 per 100 words on the standard route (confirmed by JP on Pangram's website, 2026-12-06) and $0.04 on the Bulk API, which this pipeline ALWAYS uses (a one-item bulk job per paper). The $0.04 rate was confirmed on 2026-12-06 by a real balance drop. There is no balance call: the balance below is what you reported.\n")
    print(f"{'order':>5} {'words':>7} {'credits':>7} {'bulk USD':>8} {'std USD':>8}  sel  paper")
    for r in rows:
        if r['words'] is None: print(f"{r['order']:>5} {'?':>7}  {r['note']}: {r['pdf'][:70]}"); continue
        print(f"{r['order']:>5} {r['words']:>7} {r['credits']:>7} {r['usd']:>8.2f} {r['std_usd']:>8.2f}  {'yes' if r['selected'] else 'no ':3}  {r['pdf'][:70]}")
    print(f"\nPapers without a Pangram result: {len(todo)}; selected for balance ${a.balance:.2f} (margin {int((MARGIN - 1) * 100)}%): {len(sel)} papers, {sw} words, predicted cost ${su:.2f} on the bulk route (the standard route would be ${sum(r['std_usd'] for r in sel):.2f}; the pipeline never uses it).")
    print(f"All {len(todo)} papers: ${sum(r['usd'] for r in todo):.2f} bulk, ${sum(r['std_usd'] for r in todo):.2f} standard; a balance of about ${sum(r['usd'] for r in todo) * MARGIN:.2f} covers every one.")
    print('Predicted time: ' + (f'about {sw / 1000 * sp / 60:.1f} minutes for the selected papers (median {sp:.1f} s per 1,000 words over {sum(1 for _ in open(TIMING))} timed requests; Pangram requests only: qs_export.py --checks-only also reruns the provenance network checks, which took about 7 minutes for 5 runs on 2026-12-06).' if sp else 'no timing recorded yet; the first run records it in config/pangram_timing.jsonl.'))
    if a.write:
        BUDGET.write_text(json.dumps(dict(balance_usd=a.balance, planned_utc=datetime.now(timezone.utc).isoformat(timespec='seconds'), usd_per_100_words=USD_PER_100, route='bulk', margin=MARGIN, selected_pdfs=[r['pdf'] for r in sel], predicted_usd=round(su, 2), predicted_words=sw), indent=1))
        print(f'saved {BUDGET}')


if __name__ == '__main__': main()
