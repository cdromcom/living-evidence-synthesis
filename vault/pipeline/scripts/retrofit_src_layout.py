#!/usr/bin/env python3
"""Brings the SRC pages already in the vault to the layout of 2026-12-05 (JP): Summary in four small paragraphs, one Tools table, the Sample part of Methods as tables (initial, screened out, final), no Not reported section, no test-page banner. Wording is unchanged except the Sample tables, which one Sonnet 5.5 batch per run writes from the Sample bullets and the paper's text; every number in them must appear in that text or the page is left as written.
Usage: python3 retrofit_src_layout.py [--only CITEKEY ...] [--no-sample] [--dry]. A copy of each changed page goes to the scratch folder given by --backup (default /private/tmp/claude-501/s/038346317221/scratchpad/src-backup)."""
import argparse, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import write_src as W, src_tools as ST, src_sample as SS, src_pirdot as SP, config as C, fitz

SRC = C.VAULT / 'sysrev/dgraph/source'


def deterministic(t):
    t = re.sub(r'^> \[!note\]-? Test page, not validated\n(?:>.*\n)*\n?', '', t, flags=re.M)
    t = re.sub(r'^### \S* ?Not reported\s*\n.*?(?=^#{2,3} |\Z)', '', t, flags=re.S | re.M)
    t = W.paragraph_summary(t); t = ST.merge_tools(t); t = ST.to_table(t)
    return re.sub(r'\n{3,}(?=### )', '\n\n\n', t)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--only', nargs='*'); ap.add_argument('--no-sample', action='store_true'); ap.add_argument('--no-pirdot', action='store_true'); ap.add_argument('--dry', action='store_true')
    ap.add_argument('--backup', default='/private/tmp/claude-501/s/038346317221/scratchpad/src-backup'); ap.add_argument('--cap', type=float, default=3.0); a = ap.parse_args()
    pages = {}
    for f in sorted(SRC.glob('*.md')):
        ck = f.stem
        if a.only and ck not in a.only: continue
        import cite_hover as CH; pages[ck] = CH.undo_text(f.read_text(encoding='utf-8'))   # markers back to parentheses; put back at the end
    new = {ck: deterministic(t) for ck, t in pages.items()}; flags = {}
    if not a.no_sample:
        byrun = {}
        for ck, t in new.items():
            aud = json.loads((SRC / 'src-audits' / f'{ck}.audit.json').read_text(encoding='utf-8')); sx = SS.sample_text(t)
            if not sx: flags[ck] = 'no Sample bullets'; continue
            pf = C.VAULT / aud['source_pdf']['file']; pf = pf if pf.exists() else next((SRC / 'pdfs').rglob(pf.name))   # the PDFs were moved into subfolders after some pages were written
            doc = fitz.open(pf); pdf = W.pdf_pages_text(doc); doc.close()
            byrun.setdefault(aud['run_id'], {})[ck] = (sx, pdf)
        sys_ = W.system_prompt(W.SAMPLE_PROMPT_FILE)
        for run, d in byrun.items():
            dirs = {ck: Path(a.backup) / 'sample-calls' / ck for ck in d}
            for p in dirs.values(): p.mkdir(parents=True, exist_ok=True)
            reqs = {ck: W.L.Req(f'{ck}__src_sample', W.TOOLS_MODEL, SS.request_text(sx, pdf), system=sys_, effort=W.SAMPLE_EFFORT, max_tokens=W.SAMPLE_MAX_TOKENS) for ck, (sx, pdf) in d.items()}
            res, _, _ = W.run_stage(run, W.SAMPLE_STAGE, W.TOOLS_MODEL, W.SAMPLE_EFFORT, W.SAMPLE_PROMPT_FILE, reqs, dirs, W.SAMPLE_MAX_TOKENS, a.cap)
            for ck, (sx, pdf) in d.items():
                g = SS.parse(res[ck].text) if ck in res else None; bad = SS.check(g, sx + ' ' + pdf) if g else None
                if g and not bad: new[ck] = SS.apply(new[ck], g)
                else: flags[ck] = 'not applied: ' + ('answer was not the expected JSON' if not g else 'numbers not in the paper: ' + ', '.join(bad))
    if not a.no_pirdot:   # Summary and Methods by the PIRD-OT schema: a second batch per run, after the Sample tables are in
        byrun = {}
        for ck, t in new.items():
            aud = json.loads((SRC / 'src-audits' / f'{ck}.audit.json').read_text(encoding='utf-8')); pf = C.VAULT / aud['source_pdf']['file']; pf = pf if pf.exists() else next((SRC / 'pdfs').rglob(pf.name))
            doc = fitz.open(pf); pdf = W.pdf_pages_text(doc); doc.close(); byrun.setdefault(aud['run_id'], {})[ck] = (SP.summary_text(t), SP.methods_text(t), pdf)
        psys = W.system_prompt(W.PIRDOT_PROMPT_FILE)
        for run, d in byrun.items():
            dirs = {ck: Path(a.backup) / 'pirdot-calls' / ck for ck in d}
            for p_ in dirs.values(): p_.mkdir(parents=True, exist_ok=True)
            reqs = {ck: W.L.Req(f'{ck}__src_pirdot', W.TOOLS_MODEL, SP.request_text(x[0], x[1], x[2]), system=psys, effort=W.PIRDOT_EFFORT, max_tokens=W.PIRDOT_MAX_TOKENS) for ck, x in d.items()}
            res, _, _ = W.run_stage(run, W.PIRDOT_STAGE, W.TOOLS_MODEL, W.PIRDOT_EFFORT, W.PIRDOT_PROMPT_FILE, reqs, dirs, W.PIRDOT_MAX_TOKENS, a.cap)
            for ck, x in d.items():
                o = SP.parse(res[ck].text) if ck in res else None; bad = SP.check(o, x[0] + ' ' + x[1] + ' ' + x[2]) if o else None
                if o and not bad:
                    w = SP.summary_words(o); new[ck] = SP.apply(new[ck], o)
                    if not (W.PIRDOT_SUMMARY_WORDS[0] <= w <= W.PIRDOT_SUMMARY_WORDS[1]): flags[ck + ' summary'] = f'{w} words'
                else: flags[ck + ' pirdot'] = 'not applied: ' + ('answer was not the expected JSON' if not o else 'numbers not in the paper: ' + ', '.join(bad))
    for ck in new: new[ck] = SP.fix_label_periods(ST.blank_repeated_types(new[ck]))
    for ck, t in new.items():
        if t == pages[ck]: print(ck, 'unchanged'); continue
        if not a.dry:
            Path(a.backup).mkdir(parents=True, exist_ok=True); shutil.copy(SRC / f'{ck}.md', Path(a.backup) / f'{ck}.md'); (SRC / f'{ck}.md').write_text(t, encoding='utf-8'); CH.apply([SRC / f'{ck}.md'])
        print(ck, 'rewritten' + (' (dry)' if a.dry else ''), flags.get(ck, ''))
    print(json.dumps(flags, indent=1))


if __name__ == '__main__': main()
