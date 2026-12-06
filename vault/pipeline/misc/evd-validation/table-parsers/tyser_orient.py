"""Tyser image-only pages: MinerU on the four orientations; which orientation wins per page and what the two choose_orientation scores pick. Writes tyser_orientation.json"""
import json, os, sys, collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import evaluate
from derotate import word_share, numeric_cells
names=['img0','img90','img180','img270']
R={n:evaluate.load(f'scratch/rot/results/{n}',repair=False)['mineru'] for n in names}
T=[t for t in evaluate.load_truth() if t['paper'].startswith('Tyser')]
ck=[P['citekey'] for P in evaluate.PAGES if P['citekey'].startswith('@tyser')][0]
pages=sorted(k[1] for k in R['img0'] if k[0]==ck)
rows=[]
for pg in pages:
    vals=[t for t in T if int(t['pdf_page'])==pg and evaluate.numbers_in(str(t['value']))]
    r={'page':pg,'truth_values':len(vals)}
    for n in names:
        rec=R[n].get((ck,pg)); tabs=rec['tables'] if rec else None
        if tabs is None: r[n]=None; continue
        found=sum(any(evaluate.numbers_in(str(t['value']))[0] in evaluate.numbers_in(c) for tb in tabs for row in tb for c in row if evaluate.is_numeric_cell(c)) for t in vals)
        r[n]={'values':found,'numeric_cells':numeric_cells(tabs),'word_share':round(word_share(tabs),3),'tables':len([x for x in tabs if x]),'seconds':rec['seconds']}
    if all(r[n] for n in names):
        for rule in ('numeric_cells','word_share'):
            sc=[(r[n][rule],-i) for i,n in enumerate(names)]; r['pick_'+rule]=names[max(range(4),key=lambda i:sc[i])]
        r['best_by_values']=[n for n in names if r[n]['values']==max(r[m]['values'] for m in names)]
    rows.append(r)
json.dump(rows,open('tyser_orientation.json','w'),indent=1)
for r in rows: print(r['page'],r['truth_values'],{n:(r[n]['values'],r[n]['numeric_cells'],r[n]['word_share']) if r.get(n) else None for n in names},'numeric->',r.get('pick_numeric_cells'),'words->',r.get('pick_word_share'),'best',r.get('best_by_values'))
