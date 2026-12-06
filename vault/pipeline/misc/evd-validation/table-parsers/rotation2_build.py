"""Extra rotation variants: rot180, img180, img270 and 'cont' copies where the content itself is turned (page.rotation stays 0, text layer kept)."""
import json, os, pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)
pages=[P for P in json.load(open('pages.json')) if P['citekey'].startswith(('@sarol','@bougie','@tyser','@woelfle'))]
VARS={'rot180':('rot',180),'img180':('img',180),'img270':('img',270),'cont90':('cont',90),'cont180':('cont',180),'cont270':('cont',270)}
for v,(kind,deg) in VARS.items():
    os.makedirs(f'scratch/rot/{v}',exist_ok=True); plist=[]
    for P in pages:
        src=pymupdf.open(P['pdf']); out=pymupdf.open(); entries=[]
        for k,pg in enumerate(P['pages']):
            sp=src[pg['page']-1]; w,h=sp.rect.width,sp.rect.height; swap=deg in (90,270)
            if kind=='rot':
                out.insert_pdf(src,from_page=pg['page']-1,to_page=pg['page']-1); out[-1].set_rotation((sp.rotation+deg)%360)
            elif kind=='img':
                pix=sp.get_pixmap(dpi=200); np_=out.new_page(width=(h if swap else w),height=(w if swap else h)); np_.insert_image(np_.rect,pixmap=pix,rotate=deg)
            else:
                np_=out.new_page(width=(h if swap else w),height=(w if swap else h)); np_.show_pdf_page(np_.rect,src,pg['page']-1,rotate=deg)
            entries.append({'page':pg['page'],'tables':pg['tables'],'pdfpage':k+1})
        fn=os.path.abspath(f"scratch/rot/{v}/{P['citekey']}.pdf"); out.save(fn)
        plist.append({'citekey':P['citekey'],'pdf':fn,'pages':entries})
    json.dump(plist,open(f'scratch/rot/pages_{v}.json','w')); print(v,sum(len(p['pages']) for p in plist))
