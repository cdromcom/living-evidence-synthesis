"""Evaluation A in two scoring modes. strict: value is a number in a number-like cell (old). any: value is a number inside ANY cell of the parser's tables, or in the caption/footnote text of the tables on the page.
Writes scoring_modes.json"""
import json, os, re, sys, collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import evaluate
from evaluate import load, load_truth, PAGES, KEYMAP, numbers_in, is_numeric_cell, PARS
import tablenumbers as TN
import pymupdf
R=load(repair=True)   # PyMuPDF and Marker with the extended repair; MinerU as read
pdfof={P['citekey']:P['pdf'] for P in PAGES}; docs={}; capcache={}
def capnums(ck,pg):
    if (ck,pg) not in capcache:
        d=docs.setdefault(ck,pymupdf.open(pdfof[ck])); txt=TN.caption_footnote_text(d[pg-1])
        capcache[(ck,pg)]=(set().union(*[TN._number_set(TN.repair_cell_text(t)) for t in txt]) if txt else set(), txt)
    return capcache[(ck,pg)]
miss=json.load(open('missed_values.json')); cause={(r['ck'],r['page'],r['value'],r['row']):r['cause'] for r in miss['missed_repair_v1']}
rows=[]
for t in load_truth():
    ck=[P['citekey'] for P in PAGES if any(P['citekey'].startswith(v) for k,v in KEYMAP.items() if t['paper'].startswith(k))][0]
    nums=numbers_in(str(t['value']))
    if not nums: continue
    v=nums[0]; vu=v.lstrip('-'); pg=int(t['pdf_page']); rl=(t.get('row') or '').strip()
    cn,ctxt=capnums(ck,pg)
    r={'paper':t['paper'].split('-et-al')[0],'page':pg,'table':t['table_or_figure'],'row':rl,'column':t.get('column',''),'value':str(t['value']),'caption_hit':(v in cn or vu in cn)}
    for p in PARS:
        tabs=R[p].get((ck,pg),{}).get('tables',[])
        r[p+'_strict']=any(v in numbers_in(c) for tb in tabs for row in tb for c in row if is_numeric_cell(c))
        r[p+'_anycell']=any(v in TN._number_set(c) or vu in TN._number_set(c) for tb in tabs for row in tb for c in row)
        r[p+'_any']=r[p+'_anycell'] or r['caption_hit']
    r['cause_v1']=cause.get((ck,pg,str(t['value']),rl),'')
    rows.append(r)
summ={m:{p:sum(r[f'{p}_{m}'] for r in rows) for p in PARS} for m in ('strict','anycell','any')}
summ['caption_footnote_text_only']=sum(r['caption_hit'] for r in rows)
notfound=[r for r in rows if not any(r[p+'_any'] for p in PARS)]
# accidental: the truth is a caption/footnote or label value but the credit comes from a cell elsewhere
acc=[r for r in rows if r['cause_v1']=='caption_or_footnote_text' and not r['caption_hit'] and r['pymupdf_anycell']]
byp=collections.defaultdict(lambda:collections.Counter())
for r in rows:
    for p in PARS:
        for m in ('strict','any'): byp[r['paper']][f'{p}_{m}']+=r[f'{p}_{m}']
    byp[r['paper']]['n']+=1
json.dump({'n':len(rows),'summary':summ,'per_paper':{k:dict(v) for k,v in byp.items()},'not_found_by_any_parser':notfound,'accidental':acc,'rows':rows},open('scoring_modes.json','w'),indent=1,ensure_ascii=False)
print(len(rows),json.dumps(summ)); print({k:dict(v) for k,v in byp.items()})
print('not found by any parser',len(notfound)); 
for r in notfound: print(' ',r['paper'],r['page'],r['table'],'|',r['row'][:30],'|',r['value'],'|',r['cause_v1'])
print('accidental',len(acc)); 
for r in acc: print(' ',r['paper'],r['page'],r['row'],r['value'])
