#!/usr/bin/env python3
"""Tidy new files in the report folders (JP, 2026-12-04): Word files become PDFs, and every PDF gets the standard name "Author - Year - Title.pdf".

  python3 tidy_new_papers.py [--dry-run] [FOLDER ...]     default folders: seed-papers and off-shoot-papers under ~/Documents/living-synthesis/sysrev/dgraph/source/pdfs

1. Each top-level .docx is converted to a PDF with the same name (Microsoft Word through osascript on a Mac; no other converter is wired in). The Word file moves to word-originals/ in the same folder.
   A PDF made from a Word file has the authors' pagination, not the publisher's. Say so when you cite page numbers.
2. Each top-level PDF whose name is not "Author - Year - Title.pdf" is renamed: the DOI printed on page 1 or 2 goes to OpenAlex for the title, year and authors (title search when there is no DOI).
   One author: "Zhang"; two: "Alharbi and Asiri"; more: "Huang et al.". Colons and question marks are dropped from the title.
3. A renamed PDF whose title already exists in the folder is a duplicate: it moves to the Trash and is reported.
Nothing is deleted except duplicates (to the Trash). A log of every change is appended to ~/.cache/lives-bench/screening/tidy_log.jsonl.
A file that cannot be identified stays where it is and is listed, so JP can name it by hand (then run find_supp_mat.py scan)."""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parent)); from pdf_dirs import task_dirs, all_pdfs, find_pdf
ROOT = Path.home() / 'Documents/living-synthesis/sysrev/dgraph/source/pdfs'
LOG = Path.home() / '.cache/lives-bench/screening/tidy_log.jsonl'
STD = re.compile(r'^.+ - (19|20)\d\d - .+\.(pdf|docx)$')
DOI = re.compile(r'10\.\d{4,9}/[^\s"<>\x00-\x1f]+')
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())


def api(url):
    import fetch_pdfs; fetch_pdfs.load_env()   # reads OPENALEX_API_KEY from ~/.config/lives-ai-raters/.env (never printed)
    k = os.environ.get('OPENALEX_API_KEY')
    if k and 'openalex.org' in url: url += ('&' if '?' in url else '?') + 'api_key=' + k
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'lives-tidy'}), timeout=30))
        except Exception as e:
            if '429' in str(e): time.sleep(5 * (i + 1))
            else: return None
    return None


def first_pages(p):
    import fitz
    d = fitz.open(p); txt = ' '.join(d[i].get_text() for i in range(min(2, d.page_count))); return txt, (d.metadata or {}).get('title') or ''


def identify(p):
    txt, mt = first_pages(p)
    cand = [m.rstrip('.,;)') for m in DOI.findall(txt)]
    sel = 'title,publication_year,authorships,doi'
    for doi in cand[:3]:
        w = api('https://api.openalex.org/works/doi:' + urllib.parse.quote(doi) + '?select=' + sel)
        if w and w.get('title') and norm(w['title'])[:25] in norm(txt): return w
    lines = [l.strip() for l in txt.splitlines() if len(l.strip()) > 25][:8]   # the title is one of the first long lines; a header line may come first
    for q in [mt, ' '.join(lines[:4]), ' '.join(lines[2:6])] + lines:   # titles wrap over lines, so also try joined lines
        if len(q) < 20: continue
        d = api('https://api.openalex.org/works?search=' + urllib.parse.quote(q[:200]) + '&per-page=1&select=' + sel)
        if d and d.get('results') and d['results'][0].get('authorships') and norm(d['results'][0]['title'] or '')[:25] in norm(txt): return d['results'][0]   # skip records without authors (for example a proceedings volume matched by its header line)
    return None


def standard_name(w):
    fam = [(a['author']['display_name'].split()[-1]) for a in w.get('authorships', [])]
    if not fam or not w.get('publication_year'): return None   # OpenAlex record without authors or year: name it by hand
    who = fam[0] if len(fam) == 1 else f'{fam[0]} and {fam[1]}' if len(fam) == 2 else f'{fam[0]} et al.'
    title = re.sub(r'\s+', ' ', re.sub(r'[:?]', '', w['title'])).strip()
    return f"{who} - {w['publication_year']} - {title}"[:200]


def log(**k): LOG.parent.mkdir(parents=True, exist_ok=True); open(LOG, 'a').write(json.dumps({'time': time.strftime('%F %T'), **k}) + '\n')


def same_text(docx, pdf):
    """Check that the PDF is of this Word file: the first words of the document appear in the first two pages of the PDF."""
    try:
        import docx as D
        first = ' '.join(p.text for p in D.Document(str(docx)).paragraphs if p.text.strip())[:200]
        txt, _ = first_pages(pdf); return norm(first)[:30] in norm(txt)
    except Exception: return True   # cannot check: accept


def word_to_pdf(src):
    """Word is sandboxed: it failed to write beside the file in Documents and in the user temp folder (TMPDIR) but works in /private/tmp, so it converts a copy there and the PDF is moved back."""
    import shutil, tempfile
    dst = src.with_suffix('.pdf')
    if dst.exists(): return dst
    with tempfile.TemporaryDirectory(dir='/private/tmp') as t:
        t = Path(t); uid = f'{os.getpid()}-{int(time.time() * 1000)}'; tmp_in = t / f'in-{uid}.docx'; tmp_out = t / f'out-{uid}.pdf'; shutil.copy(src, tmp_in)   # unique names: Word returned the earlier document when the name repeated
        osa = f'''tell application "Microsoft Word"
  open POSIX file "{tmp_in}"
  delay 2
  set d to active document
  if name of d is not "{tmp_in.name}" then error "wrong document is active"
  save as d file name "{tmp_out}" file format format PDF
  try
    close d saving no
  end try
end tell'''   # delay: without it the save failed; the name check stops an export of a document that was left open earlier; close is wrapped in try because some Word versions refuse it
        try: subprocess.run(['osascript', '-e', osa], capture_output=True, timeout=240)
        except Exception: pass
        if tmp_out.exists() and tmp_out.stat().st_size > 10_000 and same_text(src, tmp_out): shutil.move(str(tmp_out), str(dst))
        elif tmp_out.exists(): print('  the PDF text does not match the Word file; not saved')
    return dst if dst.exists() else None


def main(a):
    dry = '--dry-run' in a; folders = [Path(x).expanduser() for x in a if not x.startswith('--')] or [d for r in (ROOT / 'seed-papers', ROOT / 'off-shoot-papers', ROOT / 'off-shoot-papers/open-data', ROOT / 'off-shoot-papers/closed-data') for d in task_dirs(r)]
    todo = []
    for d in folders:
        for p in sorted(d.glob('*.docx')):
            if p.name.startswith('~$'): continue
            print(('would convert' if dry else 'converting'), p.name[:90])
            if dry: continue
            pdf = word_to_pdf(p)
            if pdf:
                (d / 'word-originals').mkdir(exist_ok=True); p.rename(d / 'word-originals' / p.name); log(action='docx to pdf', src=str(p), dst=str(pdf))
                print(f'  saved {pdf.name[:90]} (Word original in word-originals/)')
            else: print('  FAILED: Microsoft Word could not convert it; open the file in Word and use Save As PDF')
    import pdf_kind   # first step (JP, 2026-12-05): a slide deck is not a research report; it moves to slide-decks/ in the same folder
    decks = 0
    for d in folders:
        for p in sorted(d.glob('*.pdf')):
            if STD.match(p.name): continue
            try: deck, why = pdf_kind.is_slide_deck(p)
            except Exception: deck, why = False, []
            if deck:
                decks += 1; print(('would move to slide-decks/' if dry else 'slide deck, moved to slide-decks/') + f': {p.name[:80]} ({"; ".join(why)})')
                if not dry: (d / 'slide-decks').mkdir(exist_ok=True); p.rename(d / 'slide-decks' / p.name); log(action='slide deck set aside', src=str(p), reasons=why)
                continue
            todo.append((d, p))
    names = {norm(f.stem.split(' - ', 2)[-1])[:40]: f for d in folders for f in d.glob('*.pdf') if STD.match(f.name)}
    renamed = dups = lost = 0
    for d, p in todo:
        try: w = identify(p)
        except Exception as e: w = None
        if not w: print('NOT IDENTIFIED (name it by hand):', p.name); lost += 1; continue
        nm = standard_name(w)
        if not nm: print('OpenAlex record has no authors or year (name it by hand):', p.name, '|', (w.get('title') or '')[:70]); lost += 1; continue
        new = nm + '.pdf'; key = norm(w['title'])[:40]
        if key in names and names[key] != p:
            print(f'DUPLICATE of {names[key].name[:70]}: {p.name}' + ('' if dry else ' -> Trash'))
            if not dry: subprocess.run(['osascript', '-e', f'tell application "Finder" to delete POSIX file "{p}"'], capture_output=True); log(action='duplicate to trash', src=str(p), same_as=str(names[key]))
            dups += 1; continue
        print(f'{p.name[:60]}\n   -> {new}')
        if not dry: p.rename(d / new); log(action='rename', src=str(p), dst=str(d / new)); names[key] = d / new
        renamed += 1
    print(f'{renamed} renamed, {dups} duplicates, {lost} not identified' + (' (dry run)' if dry else ''))
    print('\nNEXT: python3 pipeline/scripts/find_supp_mat.py scan, then fetch (looks for supplementary files of the new reports).')


if __name__ == '__main__': main(sys.argv[1:])
