import json, sys, time, torch
from sentence_transformers import SentenceTransformer
recs = [json.loads(l) for l in open('bench_sample.jsonl')]
txt = [' '.join(r['title'].split()) + '. ' + ' '.join(r['abstract'].split()) for r in recs]
which = sys.argv[1]
if which == 'yuan':
    m = SentenceTransformer('IEITYuan/Yuan-embedding-2.0-en', device='mps', model_kwargs={'torch_dtype': torch.float16}); m.max_seq_length = int(sys.argv[2])
    enc = lambda T: m.encode(T, batch_size=int(sys.argv[3]), normalize_embeddings=True, convert_to_numpy=True)
else:
    from transformers import AutoTokenizer; from adapters import AutoAdapterModel
    tok = AutoTokenizer.from_pretrained('allenai/specter2_base'); mod = AutoAdapterModel.from_pretrained('allenai/specter2_base')
    mod.load_adapter('allenai/specter2', source='hf', load_as='proximity', set_active=True); mod = mod.half().to('mps').eval()
    stxt = [' '.join(r['title'].split()) + tok.sep_token + ' '.join(r['abstract'].split()) for r in recs]
    def enc(T, bs=int(sys.argv[3])):
        out = []
        for i in range(0, len(T), bs):
            b = tok(stxt[i:i+bs], padding=True, truncation=True, max_length=int(sys.argv[2]), return_tensors='pt').to('mps')
            with torch.no_grad(): out.append(mod(**b).last_hidden_state[:, 0].float().cpu())
        return torch.cat(out).numpy()
T = sorted(txt, key=len); enc(T[:64]); t = time.time(); E = enc(T); torch.mps.synchronize(); dt = time.time() - t
print(which, sys.argv[2:], E.shape, f'{len(T)/dt:.0f} per second', f'3.27M would take {3.27e6/(len(T)/dt)/3600:.1f} h')
