"""Derotated 180 and 270 degree copies: values found of 463 under the any-cell + caption/footnote scorer (strict scorer shown too). Writes derot_any_results.json
MinerU: its cells from results/<variant>/mineru plus the caption and footnote numbers of the derotated page (pdf_pages.caption_footnote_text); PyMuPDF: pdf_pages.table_numbers of the derotated page."""
import os, sys, json, collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import evaluate
from evaluate import load_truth, PAGES, KEYMAP, numbers_in, is_numeric_cell
sys.path.insert(0,os.path.join(evaluate.VAULT,'pipeline','scripts'))
import pdf_pages as pp, fitz
T=load_truth(); out={}
def ck_of(t): return [P['citekey'] for P in PAGES if any(P['citekey'].startswith(v) for k,v in KEYMAP.items() if t['paper'].startswith(k))][0]
for v in sys.argv[1:] or ['derot_rot90','derot_cont90','derot_rot180','derot_rot270','derot_cont180','derot_cont270']:
    root=f'scratch/rot/results/{v}'
    if not os.path.isdir(root+'/mineru'): continue
    R=evaluate.load(root,repair=False)['mineru']
    pl=json.load(open(f'scratch/rot/pages_{v}.json')); loc={(P['citekey'],e['page']):(P['pdf'],e['pdfpage']) for P in pl for e in P['pages']}
    docs={}; capc={}; tnc={}
    def cap(key):
        if key not in capc:
            f,pg=loc[key]; d=docs.setdefault(f,fitz.open(f)); s=set()
            for t in pp.caption_footnote_text(d[pg-1]): s|=pp._number_set(pp.repair_cell_text(t))
            capc[key]=s
        return capc[key]
    def tn(key):
        if key not in tnc:
            f,pg=loc[key]; d=docs.setdefault(f,fitz.open(f)); tnc[key]=pp.table_numbers(d[pg-1])
        return tnc[key]
    c=collections.Counter(); n=0
    for t in T:
        ck=ck_of(t); toks=numbers_in(str(t['value']))
        if not toks: continue
        key=(ck,int(t['pdf_page'])); tok=toks[0]; tu=tok.lstrip('-'); n+=1
        tabs=R.get(key,{}).get('tables',[])
        c['mineru_strict']+=any(tok in numbers_in(x) for tb in tabs for row in tb for x in row if is_numeric_cell(x))
        anyc=any(tok in pp._number_set(x) or tu in pp._number_set(x) for tb in tabs for row in tb for x in row)
        c['mineru_anycell']+=anyc
        c['mineru_any_cell_or_caption']+=anyc or tok in cap(key) or tu in cap(key)
        s=tn(key); c['pymupdf_table_numbers']+=(tok in s or tu in s)
    out[v]={'n':n,**c}; print(v,out[v])
json.dump(out,open('derot_any_results.json','w'),indent=1)
