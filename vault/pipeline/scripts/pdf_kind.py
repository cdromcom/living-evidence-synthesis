#!/usr/bin/env python3
"""Tell a slide deck from a research report before a PDF enters the vault (JP, 2026-12-05: Fazio 2025 was a slide deck).

  python3 pdf_kind.py check FILE_OR_FOLDER...     one line per PDF: kind (report or slide deck), score and reasons
  from pdf_kind import is_slide_deck               is_slide_deck(path) -> (bool, [reasons])

Signals (PyMuPDF, first 12 pages only):
  landscape     at least 70% of the pages are wider than tall (slides are 4:3 or 16:9; papers are portrait)
  sparse        median words per page under 150 (papers have 400 or more)
  app           the PDF's Creator or Producer names a presentation program (PowerPoint, Keynote, Google Slides, Impress)
  no sections   neither a References or Bibliography heading nor an Abstract heading appears in the text
A PDF is called a slide deck when 'landscape' is true together with at least one other signal, or when 'app' is true together with 'landscape' or 'sparse'.
Landscape alone is not enough (some journals print landscape tables) and sparse alone is not enough (a scanned paper has few words). The caller decides what to do. Wired in on 2026-12-05: fetch_pdfs_more.verify rejects a deck so the next download route is tried (reason 'slide deck, not a research report'), and fetch_pdfs.cmd_adopt and find_pdfs.collect skip a deck that was dropped in a folder and print the reasons. A file named supplement, appendix, figure or plot is never judged."""
import re, sys, statistics
from pathlib import Path

APPS = re.compile(r'powerpoint|keynote|google slides|impress|slides', re.I)
SECTION = re.compile(r'^\s*(abstract|references|bibliography)\s*$', re.I | re.M)


EXEMPT = re.compile(r'supplement|appendix|_basic|_detailed|plot|figure|poster', re.I)   # supplements, figures and plots are not main papers and are never judged here


def signals(src, max_pages=12):
    """src: a path, the PDF as bytes, or an open PyMuPDF document."""
    import fitz
    doc = src if hasattr(src, 'metadata') else (fitz.open(stream=src, filetype='pdf') if isinstance(src, (bytes, bytearray)) else fitz.open(src))
    try:
        n = min(len(doc), max_pages)
        if n == 0: return {'pages': 0}
        land = sum(1 for i in range(n) if doc[i].rect.width > doc[i].rect.height * 1.05) / n
        words = []; text = ''
        for i in range(n):
            t = doc[i].get_text(); words.append(len(t.split())); text += '\n' + t
        meta = doc.metadata or {}
    finally:
        if doc is not src: doc.close()
    return {'pages': n, 'landscape': land, 'median_words': statistics.median(words), 'app': bool(APPS.search((meta.get('creator') or '') + ' ' + (meta.get('producer') or ''))), 'has_sections': bool(SECTION.search(text))}


def is_slide_deck(src, max_pages=12):
    """(deck, reasons). src: a path, bytes or an open document. A file whose name says supplement, appendix, figure or plot is never called a deck."""
    if isinstance(src, (str, Path)) and EXEMPT.search(Path(src).name): return False, ['name says supplement, appendix, figure or plot']
    s = signals(src, max_pages)
    if not s.get('pages'): return False, ['no pages read']
    landscape = s['landscape'] >= 0.7; sparse = s['median_words'] < 150; app = s['app']; nosec = not s['has_sections']
    why = []
    if landscape: why.append(f"landscape pages {s['landscape']:.0%}")
    if sparse: why.append(f"median {s['median_words']:.0f} words per page")
    if app: why.append('presentation program in the PDF metadata')
    if nosec: why.append('no Abstract or References heading in the first pages')
    deck = (landscape and (sparse or app or nosec)) or (app and (landscape or sparse))
    return deck, why


def main(argv):
    if len(argv) < 2 or argv[0] != 'check': print(__doc__); return 2
    files = []
    for a in argv[1:]:
        p = Path(a); files += sorted(p.rglob('*.pdf')) if p.is_dir() else [p]
    flagged = 0
    for f in files:
        try: deck, why = is_slide_deck(f)
        except Exception as e: print(f'ERROR {f.name}: {str(e)[:80]}'); continue
        flagged += deck
        if deck: print(f'slide deck  {f.name}  ({"; ".join(why)})')
    print(f'{len(files)} PDFs read; {flagged} flagged as slide decks')
    return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
