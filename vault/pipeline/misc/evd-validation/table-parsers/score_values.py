"""score_values(page_numbers_fn): score the verified table values (the 463 of Evaluation A) with any function that maps a PDF page to a set of normalized numbers,
for example pdf_pages.table_numbers. Usage: python3 score_values.py   (uses the vault pdf_pages.table_numbers)"""
import os, sys, json, collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import evaluate
from evaluate import load_truth, PAGES, KEYMAP, numbers_in, VAULT
sys.path.insert(0,os.path.join(VAULT,'pipeline','scripts'))
import fitz

def score_values(page_numbers_fn, truth=None):
    """Returns {'n','found','by_paper','missing'}; a value is found when its first number (normalized as in Evaluation A) is in page_numbers_fn(page), signed or unsigned."""
    truth=load_truth() if truth is None else truth
    pdfof={P['citekey']:P['pdf'] for P in PAGES}; docs={}; cache={}
    found=0; n=0; byp=collections.defaultdict(lambda:[0,0]); missing=[]
    for t in truth:
        ck=[P['citekey'] for P in PAGES if any(P['citekey'].startswith(v) for k,v in KEYMAP.items() if t['paper'].startswith(k))][0]
        toks=numbers_in(str(t['value']))
        if not toks: continue
        pg=int(t['pdf_page'])
        if (ck,pg) not in cache:
            d=docs.setdefault(ck,fitz.open(pdfof[ck])); cache[(ck,pg)]=page_numbers_fn(d[pg-1])
        nums=cache[(ck,pg)]; tok=toks[0]; ok=tok in nums or tok.lstrip('-') in nums
        n+=1; found+=ok; byp[t['paper'].split('-et-al')[0]][0]+=ok; byp[t['paper'].split('-et-al')[0]][1]+=1
        if not ok: missing.append({'paper':t['paper'].split('-et-al')[0],'page':pg,'table':t['table_or_figure'],'row':t.get('row',''),'value':str(t['value'])})
    return {'n':n,'found':found,'by_paper':{k:{'found':v[0],'n':v[1]} for k,v in byp.items()},'missing':missing}

if __name__=='__main__':
    import pdf_pages as pp
    r=score_values(pp.table_numbers); print(r['found'],'of',r['n'],r['by_paper']); print('missing',r['missing'][:5])
    json.dump(r,open('score_values_result.json','w'),indent=1)
