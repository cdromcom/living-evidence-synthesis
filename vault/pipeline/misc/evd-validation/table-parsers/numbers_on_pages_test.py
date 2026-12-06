"""Effect of switching numbers_on_pages.check to pp.table_numbers (no LLM call: only check() is run). Usage: python3 numbers_on_pages_test.py RUN [RUN...]  (run ids as for numbers_on_pages.py)"""
import json, re, sys, os
VAULT=os.environ.get('LIVES_VAULT') or os.path.expanduser('~/Documents/living-synthesis')
sys.path.insert(0,os.path.join(VAULT,'pipeline','scripts'))
import fitz, lives_run as LR, lives_stages as S, pdf_pages as pp, numbers_on_pages as NP
tot=0; old_flag=0; new_flag=0; rescued=[]
for run in sys.argv[1:]:
    M=LR.Manifest(run)
    for ck,p in M.m['papers'].items():
        base=NP.check(M,ck,p)
        f_=M.dir/ck/'picost.json'
        if p.get('failed') or not f_.exists(): continue
        ps=json.loads(f_.read_text(encoding='utf-8')); doc=fitz.open(S.ex(p['pdf']))
        byid={r['id']:r for r in base}
        for f in ps.get('findings',[]):
            r=byid.get(f['id'])
            if not r or not r['not_on_cited_pages']: 
                tot+=1; continue
            pgs=r['pages']; tn=set()
            for i in pgs:
                if 1<=i<=len(doc): tn|=pp.table_numbers(doc[i-1])
            still=[t for t in r['not_on_cited_pages'] if not any(pp._number_set(v)&tn for v in NP.variants(t))]
            tot+=1; old_flag+=1; new_flag+=bool(still)
            for t in r['not_on_cited_pages']:
                if t not in still: rescued.append({'paper':ck[:12],'id':f['id'],'pages':pgs,'number':t})
print(f'findings {tot}; flagged now {old_flag}; flagged with table_numbers {new_flag}; numbers rescued {len(rescued)}')
for r in rescued[:15]: print('  rescued',r)
json.dump({'findings':tot,'flagged_now':old_flag,'flagged_with_table_numbers':new_flag,'rescued':rescued},open('numbers_on_pages_test.json','w'),indent=1)
