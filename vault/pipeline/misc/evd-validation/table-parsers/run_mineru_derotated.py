"""MinerU that always reads a derotated page. usage: run_mineru_derotated.py pages.json out_dir [citekey_substring]
Pages with a text layer: derotate_page (text-direction rule, derotate.py) and read the upright copy. Pages without a text layer: the four orientations are read and the one with the highest
share of dictionary words in its cells is kept (choose_orientation with derotate.word_share; the as-given orientation wins ties). The decision is written to the result as 'derotate'."""
import sys, json, os, time, resource, traceback, tempfile
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)
from tablelib import html_to_grids
from run_mineru import tables_of
from derotate import derotate_page, choose_orientation, word_share

def read_tables(parse, page, tmp):
    """Tables (lists of rows of cell strings) MinerU returns for one pymupdf page, after derotation; returns (tables, info)."""
    def run(pg):
        fn=os.path.join(tmp,'p.pdf'); pg.parent.save(fn)
        r=parse(fn,tier='basic',ocr_mode='auto',image_analysis=False,page_range='1'); mj=r.middle_json.to_dict()
        return [g for pgd in mj['pages'] for h in tables_of(pgd) for g in (html_to_grids(h) or [[]])]
    up,info=derotate_page(page)
    if info['method']=='text-direction': return run(up),info
    seen=[]; res={}
    def score(c):
        add=(0,90,180,270)[len(seen)]; seen.append(add); res[add]=run(c); return word_share(res[add])
    best,add,scores=choose_orientation(page,score)
    info.update({'method':'no-text-layer: four orientations, word share','rotation_added':add,'word_share_by_rotation':{str(k):round(v,3) for k,v in scores.items()}})
    return res[add],info

def main():
    from mineru.parser import parse
    pages=json.load(open(sys.argv[1])); outd=sys.argv[2]; flt=sys.argv[3] if len(sys.argv)>3 else ''
    os.makedirs(outd,exist_ok=True); tmp=tempfile.mkdtemp(prefix='derot_')
    for P in pages:
        if flt not in P['citekey'] or not P['pdf']: continue
        doc=pymupdf.open(P['pdf'])
        for pg in P['pages']:
            fn=f"{outd}/{P['citekey']}__p{pg['page']}.json"
            if os.path.exists(fn): continue
            t=time.time(); rec={'citekey':P['citekey'],'page':pg['page']}
            try: rec['tables'],rec['derotate']=read_tables(parse,doc[pg.get('pdfpage',pg['page'])-1],tmp)
            except Exception as e: rec['error']=repr(e)[:300]; rec['tables']=[]; traceback.print_exc()
            rec['seconds']=round(time.time()-t,2); rec['maxrss_mb']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
            json.dump(rec,open(fn,'w')); print(P['citekey'][:30],pg['page'],len(rec['tables']),rec['seconds'],rec.get('derotate',{}).get('method',''),flush=True)
if __name__=='__main__': main()
