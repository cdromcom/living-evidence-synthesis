"""MinerU value found before and after derotation. Needs scratch/rot/results/<variant>/ for the variants below. Writes rotation2_results.json"""
import json, os, re, sys, collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import evaluate
from evaluate import numcells
R={}
def get(v,rep=False):
    root=f'scratch/rot/results/{v}'
    if v not in R and os.path.isdir(root): R[v]=evaluate.load(root,repair=rep)
    return R.get(v)
def score(Rv,p='mineru'):
    A,_=evaluate.eval_A(Rv); a=A[p]; return {'value':a['val'],'row':a['row'],'n':a['n']}
def meansec(v,p='mineru'):
    r=get(v); 
    return round(sum(x['seconds'] for x in r[p].values())/max(len(r[p]),1),2) if r and r[p] else None
out={}
for p in ('mineru','pymupdf'):
    for v in ('rot0','rot90','rot180','rot270','cont90','cont180','cont270','derot_rot90','derot_rot180','derot_rot270','derot_cont90','derot_cont180','derot_cont270','img0','img90','img180','img270'):
        r=get(v,rep=(p=='pymupdf'))
        if r and r[p]: out[f'{p}|{v}']={**score(r,p),'pages':len(r[p]),'sec_per_page':meansec(v,p)}
# image-only: choose the best of four orientations per page (only pages for which all four renders were run)
words=set()
try: words={w.strip().lower() for w in open('/usr/share/dict/words') if len(w.strip())>=3}
except Exception: pass
def wordshare(tabs):
    toks=[t.lower() for tb in tabs for row in tb for c in row for t in re.findall(r'[A-Za-z]{3,}',c)]
    return (sum(t in words for t in toks)/len(toks)) if toks else 0
names=['img0','img90','img180','img270']
if all(get(n) for n in names):
    K=set.intersection(*[set(R[n]['mineru']) for n in names])
    def sub(n): return {'mineru':{k:R[n]['mineru'][k] for k in K},'pymupdf':{},'marker':{}}
    def scoreK(res):
        # score only the values on the pages in K
        Rk={'mineru':res,'pymupdf':{},'marker':{}}; A,_=evaluate.eval_A_pages(Rk,K) if hasattr(evaluate,'eval_A_pages') else (None,None); return A
    import evaluate as E
    T=[t for t in E.load_truth()]
    def score_pages(res):
        # re-implementation: count values (and rows) on pages in K
        n=v=rw=nr=0
        for t in T:
            ck=[P['citekey'] for P in E.PAGES if any(P['citekey'].startswith(x) for k,x in E.KEYMAP.items() if t['paper'].startswith(k))][0]
            pg=int(t['pdf_page'])
            if (ck,pg) not in K: continue
            nums=E.numbers_in(str(t['value']))
            if not nums: continue
            tabs=res[(ck,pg)]['tables']; hit=any(nums[0] in E.numbers_in(c) for tb in tabs for row in tb for c in row if E.is_numeric_cell(c)); n+=1; v+=hit
            rl=(t.get('row') or '').strip()
            if rl: nr+=1; rw+=bool(hit and E.row_hit(tabs,nums[0],rl))
        return {'value':v,'n':n,'row':rw,'row_n':nr}
    out['image_pages_used']=len(K)
    for n in names: out[f'mineru|{n}|image_subset']=score_pages({k:R[n]['mineru'][k] for k in K})
    for rule in ('numeric_cells','word_share','word_share_margin_0.10'):
        for theta in range(4):
            res={}; picks=collections.Counter()
            for key in K:
                cands=[names[(theta+k)%4] for k in range(4)]
                sc=[(numcells(R[c]['mineru'][key]['tables']) if rule=='numeric_cells' else wordshare(R[c]['mineru'][key]['tables']),-i) for i,c in enumerate(cands)]
                best=max(range(4),key=lambda i:sc[i])
                if rule.startswith('word_share_margin') and sc[best][0]<sc[0][0]+0.10: best=0
                picks[best*90]+=1; res[key]=R[cands[best]]['mineru'][key]
            out[f'mineru|img_best_of_4_by_{rule}|start_{theta*90}']={**score_pages(res),'rotation_added_counts':dict(picks)}
json.dump(out,open('rotation2_results.json','w'),indent=1)
for k,v in out.items(): print(k,v)
