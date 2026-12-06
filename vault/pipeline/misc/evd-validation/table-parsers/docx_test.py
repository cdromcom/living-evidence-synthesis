"""Compare ways to read Word tables on the vault docx files; writes docx_results.json"""
import os, sys, json, time, glob, re, zipfile, subprocess, shutil
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from tablelib import repair_cell_text, html_to_grids
exec(open(os.path.join(here,'vault_docx_tables_block.py')).read())
import docx
VAULT=os.environ.get('LIVES_VAULT') or os.path.expanduser('~/Documents/living-synthesis')
ROOT=os.path.join(VAULT,'sysrev/dgraph/source/pdfs')
files=sorted(glob.glob(ROOT+'/*.docx')+glob.glob(ROOT+'/*/*.docx'))
out={'files':[]}
def simple(path):   # python-docx table.rows / row.cells, no XML handling
    d=docx.Document(path); return [[[ ' '.join(c.text.split()) for c in row.cells] for row in t.rows] for t in d.tables]
for f in files:
    rec={'file':os.path.relpath(f,ROOT)}
    z=zipfile.ZipFile(f); x=z.read('word/document.xml').decode('utf8','ignore')
    rec['xml_tables']=x.count('<w:tbl>'); rec['xml_nested_or_textbox']={'textbox':x.count('<w:txbxContent'),'gridSpan':x.count('<w:gridSpan'),'vMerge':x.count('<w:vMerge')}
    t=time.time(); a=docx_tables(f); rec['xml_reader']={'tables':len(a),'seconds':round(time.time()-t,3),'cells':sum(len(r) for tb in a for r in tb)}
    t=time.time(); b=simple(f); rec['python_docx_rows_cells']={'tables':len(b),'seconds':round(time.time()-t,3)}
    rec['same_grid_as_xml_reader']=(a==b) if len(a)==len(b) else False
    out['files'].append(rec)
# nested tables inside cells?
for f in files:
    d=docx.Document(f); n=0
    from docx.oxml.ns import qn
    for tc in d.element.body.iter(qn('w:tc')):
        if tc.find(qn('w:tbl')) is not None: n+=1
    out['files'][files.index(f)]['cells_with_nested_table']=n
# score on Woelfle mmc5 against the 10 hand-corrected values (same rule as score_supp.py)
import importlib.util
mk=[f for f in files if f.endswith('mmc5.docx')][0]
tabs=docx_tables(mk)
spec=importlib.util.spec_from_file_location('ss',os.path.join(here,'score_supp.py'))
src=open(os.path.join(here,'score_supp.py')).read(); ns={}
# reuse hit() and truth from score_supp without re-running its file loop
a=src.index('comp=lambda'); b=src.index('sc={}')
import glob as G
pre="import json,glob,re,os,sys\nsys.path.insert(0,%r)\nfrom evaluate import words,is_numeric_cell,numbers_in\nT=[]\nd=json.load(open(glob.glob(os.path.join(%r,'pipeline/runs/2026-11-26_batch07/Woelfle*/picost.json'))[0]))\nfor f in d['findings']:\n    for n in f.get('numbers',[]):\n        if n.get('from_supplement'): T.append(n)\n"%(here,VAULT)
exec(pre+src[a:b],ns)
res=[ns['hit'](tabs,n) for n in ns['T']]
out['woelfle_mmc5_xml_reader']={'n':len(ns['T']),**{k:sum(x[k] for x in res) for k in ('value','row','row_and_column')}}
# compare with MinerU docx grids
mu=json.load(open('results_supp/mineru/1-s2.0-S0895435624002890-mmc5.docx.json'))['tables']
out['mmc5_cellwise_equal_to_mineru']={'tables_equal':[tabs[i]==mu[i] for i in range(min(len(tabs),len(mu)))],'xml_tables':len(tabs),'mineru_tables':len(mu)}
mm=0;tot=0
for ta,tb in zip(tabs,mu):
    for ra,rb in zip(ta,tb):
        for x,y in zip(ra,rb): tot+=1; mm+=(x!=y)
out['mmc5_cell_text_differences_vs_mineru']={'cells_compared':tot,'different':mm}
# textutil route for old .doc files
tu=shutil.which('textutil'); out['textutil']=tu
if tu:
    sc=os.path.join(here,'scratch','doc_test'); os.makedirs(sc,exist_ok=True)
    t=time.time(); subprocess.run([tu,'-convert','doc','-output',os.path.join(sc,'mmc5.doc'),mk],capture_output=True); t1=time.time()-t
    t=time.time(); r=subprocess.run([tu,'-convert','docx','-output',os.path.join(sc,'mmc5_from_doc.docx'),os.path.join(sc,'mmc5.doc')],capture_output=True,text=True); t2=time.time()-t
    try:
        tb2=docx_tables(os.path.join(sc,'mmc5_from_doc.docx')); res=[ns['hit'](tb2,n) for n in ns['T']]
        out['textutil_doc_to_docx']={'seconds':round(t2,2),'tables':len(tb2),'values':sum(x['value'] for x in res),'row_and_column':sum(x['row_and_column'] for x in res),'note':'round trip test only: the .doc that textutil writes holds no tables, so this does not test reading a real Word .doc'}
    except Exception as e: out['textutil_doc_to_docx']={'error':repr(e)[:200],'stderr':r.stderr[:200]}
t=time.time(); r=subprocess.run([tu,'-convert','html','-stdout',mk],capture_output=True,text=True) if tu else None
if r is not None:
    tb3=html_to_grids(r.stdout); res=[ns['hit'](tb3,n) for n in ns['T']]
    out['textutil_docx_to_html_then_grid']={'seconds':round(time.time()-t,2),'tables':len(tb3),'values':sum(x['value'] for x in res),'row_and_column':sum(x['row_and_column'] for x in res)}
out['soffice']={'path':shutil.which('soffice'),'works':False}
try:
    r=subprocess.run(['soffice','--version'],capture_output=True,text=True,timeout=20); out['soffice']['works']=(r.returncode==0); out['soffice']['output']=(r.stdout+r.stderr)[:160]
except Exception as e: out['soffice']['output']=repr(e)[:160]
json.dump(out,open('docx_results.json','w'),indent=1)
for r in out['files']: print(r)
print({k:v for k,v in out.items() if k!='files'})
