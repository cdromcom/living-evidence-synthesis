#!/usr/bin/env python3
"""What the existing checks did with each number_not_in_pdf_text and span_not_found flag: plan step B0, read-only report (JP, 2026-12-11). No model call, no network, nothing in the runs is changed.

  python3 flag_outcomes.py            latest run of each paper in runs/2026-*/; prints the outcome table with examples, writes provenance/flag-outcomes.json

For each flagged finding (latest run per paper) the script finds the item that raised the flag and records:
  number_not_in_pdf_text  the numbers-list entries whose digit groups are not in the PDF text (the stage 2 rule of lives_run.stage_spans, rerun on the stored picost.json), then
                          (1) table_numbers: is the value among pdf_pages.table_numbers of its cited page, or of any page;
                          (2) format: is it in the text once the variants of numbers_on_pages are tried (.58 for 0.58, 0.58 for 58%, commas, symbol repair);
                          (3) numbers_check: the result in RUN/numbers_check.json for that finding and value ('seen on screenshot', 'not found: JP check', ...), or that the finding was
                              checked and the value was found on its cited pages, or that the value is not in the statement (numbers_check reads statement numbers only);
                          (4) verification: the stage 9 majority and judge vote of the finding's Outcome slot in RUN/verification.json.
  span_not_found          the spans with found = false, then (1) whether pdf_pages.find_quote finds them now, (2) whether their numbers are all in table_numbers of the cited page,
                          (3) the stage 3 quote check stored on the span ('vision': does the extractor's quote equal the printed page), (4) the stage 9 QUOTE item for that span.
Outcome (first rule that applies): settled by table_numbers; settled by number format; seen on screenshot by Liquid; sent to JP by numbers_check; passed stage 9; failed stage 9;
left for JP (no later check). For spans: found now by find_quote; equals print (stage 3) and passed stage 9; equals print (stage 3) only; differs from print; failed stage 9; no later check.
A flag 'reaches JP' when its outcome is sent to JP, failed stage 9 or left for JP."""
import glob, json, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fitz, pdf_pages as pp
from number_recheck import latest_runs, locate_pdf

PIPE = Path(__file__).resolve().parents[1]
OUT = PIPE / 'provenance' / 'flag-outcomes.json'


def toks_of(v): return [t for t in re.findall(r'\d+(?:[.,]\d+)?', str(v)) if len(re.sub(r'\D', '', t)) >= 2]


def variants(tok):   # as numbers_on_pages.variants
    t = pp.repair_cell_text(tok).replace(',', '').rstrip('%'); out = {t}
    if t.startswith('0.'): out.add(t[1:])
    if t.startswith('.'): out.add('0' + t)
    try: out.add(str(round(float(t) / 100, 4)).rstrip('0').rstrip('.'))
    except ValueError: pass
    return out


def load(path, default):
    try: return json.loads(Path(path).read_text(encoding='utf-8'))
    except Exception: return default


def number_items(ck, run, f, doc, ptxt, nc, ver):
    out = []
    for n in f.get('numbers', []):
        toks = toks_of(n.get('value', ''))
        if not toks or sum(1 for t in toks if pp.norm(t) in ptxt) / len(toks) >= 0.5: continue
        pg = n.get('pdf_page'); cited = pp.table_numbers(doc[pg - 1]) if pg and 1 <= pg <= len(doc) else set()
        vs = set().union(*[pp._number_set(t) for t in toks])
        tn_cited = bool(vs) and vs <= cited
        tn_any = tn_cited or (bool(vs) and any(vs <= pp.table_numbers(doc[i]) for i in range(len(doc))))
        raw = re.sub(r'(?<=\d),(?=\d{3})', '', pp.repair_cell_text(' '.join(pp.page_text(doc[i]) for i in range(len(doc)))))
        fmt = all(any(re.search(r'(?<![\d.])' + re.escape(v) + r'(?![\d])', raw) for v in variants(t)) for t in toks)
        e = nc.get((ck, f['id'])); res = None
        if e:
            for t, r in zip(e.get('tokens', []), e.get('result', [])):
                if pp._number_set(t) & vs: res = r; break
            if res is None: res = 'found on cited pages by numbers_check' if any(pp._number_set(t) & vs for t in e.get('numbers', [])) else 'value not in the statement'
        elif nc.get('_ran'): res = 'value not in the statement' if not any(pp._number_set(x) & vs for x in re.findall(r'\d+(?:\.\d+)?', f.get('statement', ''))) else 'found on cited pages by numbers_check'
        v = ver.get((ck, f'{f["id"]}: Outcome'))
        vmaj = v.get('majority') if v else None; vjudge = (v.get('votes') or {}).get('sonnet') if v and v.get('sonnet_called') else None
        if tn_cited: oc = 'settled by table_numbers (cited page)'
        elif tn_any: oc = 'settled by table_numbers (other page)'
        elif fmt: oc = 'settled by number format (variants)'
        elif res == 'seen on screenshot': oc = 'seen on screenshot by Liquid'
        elif res in ('not found: JP check', 'unclear (a changed number also scored high)', 'too short to check by image', 'no screenshot'): oc = 'sent to JP by numbers_check'
        elif vmaj == 'pass': oc = 'passed stage 9 (Outcome slot)'
        elif vmaj == 'fail': oc = 'failed stage 9 (Outcome slot)'
        else: oc = 'left for JP (no later check)'
        out.append({'flag': 'number_not_in_pdf_text', 'paper': ck, 'run': run.name, 'finding': f['id'], 'value': n.get('value'), 'label': n.get('label', ''), 'pdf_page': pg,
                    'table_numbers_cited_page': tn_cited, 'table_numbers_any_page': tn_any, 'format_variant_in_text': fmt, 'numbers_check': res, 'verification': vmaj, 'judge_vote': vjudge, 'outcome': oc})
    return out


def span_items(ck, run, f, doc, ver):
    out = []
    for k, s in enumerate(f.get('spans', [])):
        if s.get('found') is not False: continue
        now = pp.find_quote(doc, s.get('text', ''))['found']; pg = s.get('pdf_page')
        vs = set().union(set(), *[pp._number_set(t) for t in toks_of(s.get('text', ''))])
        tn = bool(vs) and pg and 1 <= pg <= len(doc) and vs <= pp.table_numbers(doc[pg - 1])
        vis = s.get('vision') or {}; eq = vis.get('a_equals_print')
        q = next((x for key, x in ver.items() if key[0] == ck and key[1].startswith(f'{f["id"]} quote') and (s.get('text', '')[:40] in x.get('text', ''))), None)
        qmaj = q.get('majority') if q else None
        if now: oc = 'found now by find_quote (text since repaired)'
        elif eq is True and qmaj == 'pass': oc = 'equals print (stage 3) and passed stage 9'
        elif eq is True: oc = 'equals print (stage 3); text layer differs'
        elif eq is False: oc = 'differs from print (stage 3): left for JP'
        elif qmaj == 'pass': oc = 'passed stage 9 (QUOTE)'
        elif qmaj == 'fail': oc = 'failed stage 9 (QUOTE): left for JP'
        else: oc = 'left for JP (no later check)'
        out.append({'flag': 'span_not_found', 'paper': ck, 'run': run.name, 'finding': f['id'], 'span': k + 1, 'text': s.get('text', '')[:160], 'pdf_page': pg,
                    'numbers_all_in_table_numbers': bool(tn), 'stage3_equals_print': eq, 'stage3_differences': vis.get('a_differences'), 'verification': qmaj, 'outcome': oc})
    return out


def main():
    items = []; flags = Counter()
    for ck, run in sorted(latest_runs().items()):
        ps = load(run / ck / 'picost.json', {}); p = load(run / 'manifest.json', {}).get('papers', {}).get(ck, {})
        fl = [f for f in ps.get('findings', []) if {'number_not_in_pdf_text', 'span_not_found'} & set(f.get('flags', []))]
        for f in fl: flags.update(x for x in f['flags'] if x in ('number_not_in_pdf_text', 'span_not_found'))
        if not fl: continue
        path, note = locate_pdf(p, ck)
        if not path: items += [{'flag': x, 'paper': ck, 'run': run.name, 'finding': f['id'], 'outcome': 'PDF not found (not checked)'} for f in fl for x in f['flags'] if x in ('number_not_in_pdf_text', 'span_not_found')]; continue
        doc = fitz.open(path); ptxt = ' '.join(pp.norm(pp.page_text(doc[i])) for i in range(len(doc)))
        ncj = load(run / 'numbers_check.json', None); nc = {'_ran': ncj is not None}
        for e in (ncj or {}).get('flagged', []): nc[(e['paper'], e['id'])] = e
        ver = {(x['paper'], x['nid']): x for x in load(run / 'verification.json', [])}
        for f in fl:
            n0 = len(items)
            if 'number_not_in_pdf_text' in f['flags']: items += number_items(ck, run, f, doc, ptxt, nc, ver)
            if 'span_not_found' in f['flags']: items += span_items(ck, run, f, doc, ver)
            for x in f['flags']:   # a flag whose item no longer fails the rule (the stored picost.json was rewritten by later stages)
                if x in ('number_not_in_pdf_text', 'span_not_found') and not any(i['flag'] == x for i in items[n0:]):
                    items.append({'flag': x, 'paper': ck, 'run': run.name, 'finding': f['id'], 'outcome': 'no failing item in the stored picost.json (rewritten after stage 2)'})
        doc.close()
    OUT.write_text(json.dumps({'finding_flags': dict(flags), 'items': items}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('finding-level flags in the latest runs:', dict(flags))
    for fl in ('number_not_in_pdf_text', 'span_not_found'):
        sel = [i for i in items if i['flag'] == fl]; c = Counter(i['outcome'] for i in sel)
        print(f'\n== {fl}: {len(sel)} flagged items')
        for oc, n in c.most_common():
            print(f'  {n:3}  {oc}')
            for i in [i for i in sel if i['outcome'] == oc][:3]:
                print(f"         {i['paper'][:28]} {i['run'][:20]} {i['finding']} p{i.get('pdf_page')} | {i.get('value') or i.get('text', '')[:90]!s} | {i.get('label', '')[:50]} nc={i.get('numbers_check')} ver={i.get('verification')} s3={i.get('stage3_equals_print')}")


if __name__ == '__main__': main()
