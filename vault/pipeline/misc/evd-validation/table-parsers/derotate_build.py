"""Build derotated copies (derot_<variant>) of the rotation variants that have a text layer; records the decision per page."""
import json, os, pymupdf
from derotate import derotate_page
pymupdf.TOOLS.mupdf_display_errors(False)
log={}
for v in ('rot90','rot180','rot270','cont90','cont180','cont270'):
    plist=json.load(open(f'scratch/rot/pages_{v}.json')); os.makedirs(f'scratch/rot/derot_{v}',exist_ok=True); out=[]
    for P in plist:
        src=pymupdf.open(P['pdf']); dst=pymupdf.open()
        for e in P['pages']:
            up,info=derotate_page(src[e['pdfpage']-1]); dst.insert_pdf(up.parent); log.setdefault(v,[]).append(info)
        fn=os.path.abspath(f"scratch/rot/derot_{v}/{P['citekey']}.pdf"); dst.save(fn)
        out.append({'citekey':P['citekey'],'pdf':fn,'pages':P['pages']})
    json.dump(out,open(f'scratch/rot/pages_derot_{v}.json','w'))
    print(v,{k:sum(1 for i in log[v] if (i['new_rotation'],i['method'])==k) for k in {(i['new_rotation'],i['method']) for i in log[v]}})
json.dump(log,open('derotate_log.json','w'))
