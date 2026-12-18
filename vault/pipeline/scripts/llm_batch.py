#!/usr/bin/env python3
"""One request format, four providers, two modes (JP, 2026-11-25).

  Req(id, model, text, system='', pdf=None, effort='high', max_tokens=16000)  ->  Res(id, ok, text, tin, tout, finish, err)

  run_standard(reqs)           answer now (pilots, when someone is waiting); Anthropic, OpenAI and Gemini one call each, in parallel
  submit_batch(reqs)           Anthropic Message Batches, OpenAI Batch (/v1/responses), Gemini Batch (inline requests); about half price, results within 24 h
  poll_batch(job) / fetch_batch(job) / cancel_batch(job)
  Inkling 2 Small (Tinker) has no batch mode: submit_batch runs the requests in parallel instead and returns a finished job.

The model decides the provider: claude-* Anthropic, gpt-* OpenAI, gemini-* Google, thinkingmachines/* Tinker. Keys come from ~/.config/lives-ai-raters/.env
(ANTHROPIC_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY, TINKER_API_KEY); keys are never printed or logged.
Prices (USD per million tokens, list prices, batch = half): see PRICE. GPT-6.2 Sol and the Gemini prices come from third-party pages: confirm before relying on them."""
import base64, concurrent.futures as cf, hashlib, json, os, re, time, urllib.error, urllib.request
from dataclasses import dataclass, field
from pathlib import Path
import call_logger as cl, config as C

PRICE = {k: (v['price_in'], v['price_out']) for k, v in C.MODELS.items()}   # from pipeline/config/models.json
BATCH_DISCOUNT = 0.5   # default; each model's own batch_discount in the registry wins
GEMINI = 'https://generativelanguage.googleapis.com/v1beta'
SEED = int(C.PIPE.get('seed', 13))   # config/pipeline.json "seed": sent wherever a provider accepts one (Gemini only, 2026-12-18)
# What each provider lets a run fix (JP, 2026-12-18; recorded in every manifest as environment.sampling):
SAMPLING = {
 'anthropic': 'model id, effort and thinking mode sent; temperature, top_p and seed not sent: Claude Opus 5.5 rejects sampling parameters, Sonnet 5.5 and Haiku 5.5 reject non-default values, and the API has no seed; Claude ids have no dated versions, so message.model is recorded per call',
 'openai': 'model id and reasoning effort sent; temperature and seed not sent: the Responses API with reasoning models does not take them; the model version in each response is recorded per call',
 'google': f'model id, thinking level and seed {SEED} sent; temperature left at the default: Google advises against lowering it for its thinking models (not re-checked for Gemini 4 Neon on 2026-12-18); modelVersion recorded per call',
 'decision-model': 'Perplexity Decider and Liquid d1: request body recorded in the tape; no sampling settings are offered',
}


@dataclass
class Req:
    id: str
    model: str
    text: str
    system: str = ''
    pdf: str | None = None
    effort: str = 'high'
    max_tokens: int = 16000
    images: list = field(default_factory=list)   # PNG paths (crops), for vision checks
    pdf_uri: str | None = None                  # set by upload_pdfs() when the PDF is sent through the Gemini File API
    cache_sys: str | None = None                # Anthropic only: TTL ('5m' or '1h') of a cache breakpoint on the system prompt; set by plan_caching()
    cache_pdf: str | None = None                # Anthropic only: TTL of a cache breakpoint on the PDF block; set by plan_caching()
    schema: dict | None = None                  # Anthropic only: a JSON schema; the API then returns text that matches it (output_config.format; harness audit, JP, 2026-12-09)


@dataclass
class Res:
    id: str
    ok: bool
    text: str = ''
    tin: int = 0
    tout: int = 0
    finish: str = ''
    err: str = ''
    cache_read: int = 0    # input tokens the provider served from its prompt cache (included in tin for OpenAI and Gemini; added into tin for Anthropic)
    cache_write: int = 0   # Anthropic only: input tokens written to the cache (included in tin)
    model_version: str = ''   # the exact model version the provider says answered (Anthropic message.model, OpenAI model, Gemini modelVersion; JP, 2026-12-18)


def provider_of(model):
    p = C.provider_of(model)
    return p if p in ('anthropic', 'openai', 'google', 'tinker') else None


def cost(model, tin, tout, batch=False):
    pi, po = PRICE[model]; return (tin * pi + tout * po) / 1e6 * (C.batch_discount(model) if batch else 1)


def _env():
    cl.load_env()


def _pdf_b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


def _safe_id(i): return re.sub(r'[^A-Za-z0-9_-]', '_', i)[:64]
def _batch_id(i): return _safe_id(i) if len(i) <= 64 else f'{_safe_id(i)[:55]}_{hashlib.sha1(i.encode()).hexdigest()[:8]}'   # providers allow 64 characters; a longer id keeps its start plus a hash, so quote_check ids that differ only at the end stay different (2026-12-16)


# ------------------------------------------------------------------ prompt caching (JP, 2026-12-05)
def caching_on(): return bool(C.PIPE.get('prompt_caching', True))   # config/pipeline.json "prompt_caching"


def plan_caching(reqs):
    """Marks Anthropic requests whose system prompt, or system prompt plus PDF, is shared by two or more requests of the call. A cache write costs more than a plain read of the input (1.25x for 5 minutes, 2x for 1 hour), so a prefix that is used once is never marked. Groups of 3 or more use the 1-hour cache (the Batches documentation recommends it, because a batch can take longer than 5 minutes)."""
    if not caching_on(): return reqs
    a = [r for r in reqs if provider_of(r.model) == 'anthropic']
    for key, sel in (('sys', lambda r: (r.model, r.system) if r.system else None), ('pdf', lambda r: (r.model, r.system, r.pdf) if r.pdf else None)):
        groups = {}
        for r in a:
            k = sel(r)
            if k: groups.setdefault(k, []).append(r)
        for g in groups.values():
            if len(g) >= 2:
                for r in g: setattr(r, 'cache_' + key, '1h' if len(g) >= 3 else '5m')
    return reqs


def _cc(ttl): return {'type': 'ephemeral', 'ttl': '1h'} if ttl == '1h' else {'type': 'ephemeral'}


# ------------------------------------------------------------------ Anthropic
def _anthropic_params(r):
    doc = {'type': 'document', 'source': {'type': 'base64', 'media_type': 'application/pdf', 'data': _pdf_b64(r.pdf)}} if r.pdf else None
    if doc and r.cache_pdf and caching_on(): doc['cache_control'] = _cc(r.cache_pdf)   # the PDF comes first in the user turn, so the prefix is system + PDF
    content = ([doc] if doc else []) + [{'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png', 'data': _pdf_b64(i)}} for i in r.images] + [{'type': 'text', 'text': r.text}]
    p = {'model': r.model, 'max_tokens': r.max_tokens, 'messages': [{'role': 'user', 'content': content}]}
    if r.system: p['system'] = [{'type': 'text', 'text': r.system, 'cache_control': _cc(r.cache_sys)}] if (r.cache_sys and caching_on()) else r.system
    if r.effort in ('low', 'medium', 'high'): p['output_config'] = {'effort': r.effort}   # sent explicitly (harness audit, JP, 2026-12-09): before, 'low' sent nothing and Sonnet ran at its default 'high', Opus at its default 'medium'
    if r.effort in ('high', 'medium'): p['thinking'] = {'type': 'adaptive'}
    elif r.effort == 'between_tools': p['thinking'] = {'type': 'between_tools'}   # Sonnet 5.5 rejects 'disabled' (HTTP 400, 2026-12-02)
    elif r.effort == 'none': p['thinking'] = {'type': 'disabled'}   # short classification answers (title screen, 2026-12-01)
    if r.schema: p.setdefault('output_config', {})['format'] = {'type': 'json_schema', 'schema': r.schema}
    return p


def _anthropic_res(rid, message):
    text = ''.join(b.text for b in message.content if getattr(b, 'type', '') == 'text')
    u = message.usage; cr = getattr(u, 'cache_read_input_tokens', 0) or 0; cw = getattr(u, 'cache_creation_input_tokens', 0) or 0
    why = 'refusal (stop_reason refusal)' if str(message.stop_reason) == 'refusal' else ('empty reply' if not text.strip() else '')   # a refusal is HTTP 200; it is not an answer (harness audit, JP, 2026-12-09)
    return Res(rid, not why, text, u.input_tokens + cr + cw, u.output_tokens, str(message.stop_reason), err=why, cache_read=cr, cache_write=cw, model_version=str(getattr(message, 'model', '') or ''))   # tin counts cached tokens at the full price: the cost and the cap stay conservative (cache reads are cheaper, see the manifest's cache_read_tokens)


# ------------------------------------------------------------------ OpenAI (Responses API)
def _openai_body(r):
    content = ([{'type': 'input_file', 'filename': Path(r.pdf).name, 'file_data': 'data:application/pdf;base64,' + _pdf_b64(r.pdf)}] if r.pdf else []) + [{'type': 'input_image', 'image_url': 'data:image/png;base64,' + _pdf_b64(i)} for i in r.images] + [{'type': 'input_text', 'text': r.text}]
    b = {'model': r.model, 'input': [{'role': 'user', 'content': content}], 'max_output_tokens': r.max_tokens, 'reasoning': {'effort': r.effort}}
    if r.system: b['instructions'] = r.system
    return b


def _openai_res(rid, body):
    x = _openai_res0(rid, body); x.model_version = str(body.get('model') or ''); return x


def _openai_res0(rid, body):
    text = ''.join(c.get('text', '') for o in body.get('output', []) if o.get('type') == 'message' for c in o.get('content', []) if c.get('type') == 'output_text')
    u = body.get('usage', {}); return Res(rid, body.get('status') == 'completed', text, u.get('input_tokens', 0), u.get('output_tokens', 0), str(body.get('status')), '' if body.get('status') == 'completed' else json.dumps(body.get('incomplete_details') or body.get('error'))[:200], cache_read=(u.get('input_tokens_details') or {}).get('cached_tokens', 0) or 0)   # OpenAI caches automatically


# ------------------------------------------------------------------ Gemini
def _gemini_body(r):
    pdfpart = [{'file_data': {'mime_type': 'application/pdf', 'file_uri': r.pdf_uri}}] if r.pdf_uri else ([{'inline_data': {'mime_type': 'application/pdf', 'data': _pdf_b64(r.pdf)}}] if r.pdf else [])
    parts = pdfpart + [{'inline_data': {'mime_type': 'image/png', 'data': _pdf_b64(i)}} for i in r.images] + [{'text': r.text}]
    b = {'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': {'maxOutputTokens': r.max_tokens, 'thinkingConfig': {'thinkingLevel': r.effort}, 'seed': SEED}}   # seed: JP, 2026-12-18
    if r.system: b['systemInstruction'] = {'parts': [{'text': r.system}]}
    return b


def _gemini_res(rid, resp):
    x = _gemini_res0(rid, resp); x.model_version = str(resp.get('modelVersion') or ''); return x


def _gemini_res0(rid, resp):
    if 'error' in resp: return Res(rid, False, err=json.dumps(resp['error'])[:200])
    c = (resp.get('candidates') or [{}])[0]; text = ''.join(p.get('text', '') for p in c.get('content', {}).get('parts', []) if not p.get('thought')); u = resp.get('usageMetadata', {})
    fin = c.get('finishReason', ''); return Res(rid, fin == 'STOP' and bool(text), text, u.get('promptTokenCount', 0), (u.get('candidatesTokenCount') or 0) + (u.get('thoughtsTokenCount') or 0), fin, '' if fin == 'STOP' else f'finishReason {fin}', cache_read=u.get('cachedContentTokenCount') or 0)   # Gemini 4 caches implicitly


def _gemini_call(path, body=None, method='POST'):
    _env(); req = urllib.request.Request(f'{GEMINI}/{path}', json.dumps(body).encode() if body is not None else None, {'Content-Type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']}, method=method)
    try: return json.load(urllib.request.urlopen(req, timeout=1500))   # large extractions with High thinking can run for many minutes
    except urllib.error.HTTPError as e: raise RuntimeError(f'Gemini HTTP {e.code}: {e.read().decode()[:300]}')


# ------------------------------------------------------------------ Gemini File API (lifts the inline size limit)
FILE_API_MIN_MB = C.PIPE['limits']['file_api_min_mb']   # PDFs at or above this size go through the File API; smaller ones are sent inline (a request, and an inline batch as a whole, must stay under about 19 MB)


def gemini_upload(path, display_name=None):
    """Resumable upload to the Gemini File API; waits until the file is ACTIVE. Returns {'name': 'files/...', 'uri': ...}. Files expire after 48 hours; delete them with gemini_delete when the run ends."""
    _env(); data = Path(path).read_bytes(); key = os.environ['GEMINI_API_KEY']
    start = urllib.request.Request('https://generativelanguage.googleapis.com/upload/v1beta/files', json.dumps({'file': {'display_name': display_name or Path(path).name[:100]}}).encode(),
                                   {'x-goog-api-key': key, 'X-Goog-Upload-Protocol': 'resumable', 'X-Goog-Upload-Command': 'start', 'X-Goog-Upload-Header-Content-Length': str(len(data)), 'X-Goog-Upload-Header-Content-Type': 'application/pdf', 'Content-Type': 'application/json'})
    url = urllib.request.urlopen(start, timeout=120).headers['X-Goog-Upload-URL']
    up = urllib.request.Request(url, data, {'Content-Length': str(len(data)), 'X-Goog-Upload-Offset': '0', 'X-Goog-Upload-Command': 'upload, finalize'})
    f = json.load(urllib.request.urlopen(up, timeout=600))['file']
    for _ in range(60):
        if f.get('state') == 'ACTIVE': return {'name': f['name'], 'uri': f['uri']}
        if f.get('state') == 'FAILED': raise RuntimeError('Gemini file processing failed')
        time.sleep(3); f = _gemini_call(f['name'], method='GET')
    raise RuntimeError('Gemini file not ACTIVE after 3 minutes')


def gemini_delete(name):
    try: _gemini_call(name, method='DELETE'); return True
    except Exception: return False


# ------------------------------------------------------------------ tape: record every answer, replay a run without calling a model (JP, 2026-12-18)
# LIVES_TAPE=<file>: every answer is appended as one JSON line {key, id, model, res}. key is the SHA-256 of the request content (model, system, text,
# PDF and image bytes, effort, max_tokens), so the same request finds the same answer. LIVES_REPLAY_FROM=<tape file>: no model is called; each request
# gets the recorded answer with the same key (else the same request id); a request with no recorded answer fails with 'replay: no recorded answer'.
def _fsha(p):
    try: return hashlib.sha256(Path(p).read_bytes()).hexdigest()
    except Exception: return None


def req_key(r):
    d = {'model': r.model, 'system': r.system, 'text': r.text, 'pdf': _fsha(r.pdf) if r.pdf else None, 'images': [_fsha(i) for i in (r.images or [])],
         'effort': r.effort, 'max_tokens': r.max_tokens, 'schema': r.schema}
    return hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


import threading
_TAPE_LOCK = threading.Lock()   # threads append at the same time (decision models, --fast): one whole line at a time


def _tape_line(entry):
    t = os.environ.get('LIVES_TAPE')
    if not t or os.environ.get('LIVES_REPLAY_FROM'): return
    line = json.dumps(entry, ensure_ascii=False, default=str) + '\n'
    with _TAPE_LOCK, open(t, 'a', encoding='utf-8') as f: f.write(line)


def tape_write(reqs_or_keys, results):
    if not os.environ.get('LIVES_TAPE') or os.environ.get('LIVES_REPLAY_FROM'): return
    keys = reqs_or_keys if isinstance(reqs_or_keys, dict) else {r.id: req_key(r) for r in reqs_or_keys}
    models = {} if isinstance(reqs_or_keys, dict) else {r.id: r.model for r in reqs_or_keys}
    for rid, x in results.items(): _tape_line({'key': keys.get(rid), 'id': rid, 'model': models.get(rid), 'res': vars(x)})


_TAPE = None
def _tape():
    global _TAPE
    if _TAPE is None:
        _TAPE = {'key': {}, 'id': {}}
        for line in open(os.environ['LIVES_REPLAY_FROM'], encoding='utf-8'):
            e = json.loads(line); _TAPE['id'][e['id']] = e['res']
            if e.get('key'): _TAPE['key'][e['key']] = e['res']
    return _TAPE


def replaying(): return bool(os.environ.get('LIVES_REPLAY_FROM'))


REPLAY_MATCH = {'by_content': 0, 'by_id': 0, 'missing': 0}   # how each replayed request found its answer; replay_run.py reports it


def replay(reqs):
    """Answer from the tape: same request content first; the same request id only when LIVES_REPLAY_KEY_ONLY is not set (older runs, whose
    answers carry no content key). A match by id means the request text may differ from the original; it is counted."""
    t = _tape(); out = {}; key_only = bool(os.environ.get('LIVES_REPLAY_KEY_ONLY'))
    for r in reqs:
        e = t['key'].get(req_key(r)); how = 'by_content'
        if not e and not key_only: e = t['id'].get(r.id); how = 'by_id'
        ok = bool(e) and 'json' not in e and 'direct' not in e; REPLAY_MATCH[how if ok else 'missing'] += 1
        out[r.id] = Res(**{**e, 'id': r.id}) if ok else Res(r.id, False, err='replay: no recorded answer')
    return out


def upload_pdfs(reqs, cache):
    """For Gemini requests whose PDF is at least FILE_API_MIN_MB, upload it (once per file; `cache` maps path to {'name','uri'}) and set pdf_uri. Returns the list of uploaded file names for later deletion."""
    new = []
    if replaying(): return new
    for r in reqs:
        if provider_of(r.model) == 'google' and r.pdf and not r.pdf_uri and Path(r.pdf).stat().st_size >= FILE_API_MIN_MB * 1e6:
            if r.pdf not in cache: cache[r.pdf] = gemini_upload(r.pdf); new.append(cache[r.pdf]['name'])
            r.pdf_uri = cache[r.pdf]['uri']
    return new


# ------------------------------------------------------------------ Tinker (Inkling)
def _tinker_one(r):
    _env(); body = json.dumps({'model': r.model, 'messages': ([{'role': 'system', 'content': r.system}] if r.system else []) + [{'role': 'user', 'content': r.text}], 'max_completion_tokens': r.max_tokens, 'reasoning_effort': r.effort}).encode()
    req = urllib.request.Request(cl.TINKER_URL, body, {'Authorization': 'Bearer ' + os.environ['TINKER_API_KEY'], 'Content-Type': 'application/json', 'User-Agent': 'LIVES-provenance/1.0'})
    j = json.load(urllib.request.urlopen(req, timeout=300)); u = j.get('usage', {}); c = j['choices'][0]
    return Res(r.id, bool(c['message'].get('content')), c['message'].get('content') or '', u.get('prompt_tokens', 0), u.get('completion_tokens', 0), str(c.get('finish_reason')))


# ------------------------------------------------------------------ standard mode (parallel)
def _one(r):
    _env(); pv = provider_of(r.model)
    try:
        if pv == 'anthropic':
            import anthropic
            with anthropic.Anthropic().messages.stream(**_anthropic_params(r)) as s: m = s.get_final_message()   # streaming avoids request time-outs on long outputs
            return _anthropic_res(r.id, m)
        if pv == 'openai':
            from openai import OpenAI
            return _openai_res(r.id, OpenAI().responses.create(**_openai_body(r)).model_dump())
        if pv == 'google': return _gemini_res(r.id, _gemini_call(f'models/{r.model}:generateContent', _gemini_body(r)))
        if pv == 'tinker': return _tinker_one(r)
    except Exception as e:
        return Res(r.id, False, err=f'{type(e).__name__}: {str(e)[:250]}')
    return Res(r.id, False, err=f'unknown provider for {r.model}')


STRAGGLER_MIN = C.PIPE['limits'].get('straggler_minutes', 5)
STRAGGLER_MSG = 'straggler: no answer {} minutes after most requests finished (cancelled); needs human review'


def _tail_count(n):
    """How many requests may still be missing before the grace period starts: all but about one in ten, at least one."""
    return max(1, round(0.1 * n))


def run_standard(reqs, workers=4):
    """Parallel standard calls. Once all but about 10% of the requests have answered, the rest get STRAGGLER_MIN more minutes; a request that is still out then is dropped and marked for human review."""
    if replaying(): return replay(reqs)
    for m in {r.model for r in reqs}: C.assert_allowed(m)   # origin policy
    plan_caching(reqs)
    ex = cf.ThreadPoolExecutor(workers); futs = {r.id: ex.submit(_one, r) for r in reqs}; out = {}; t90 = None
    while len(out) < len(futs):
        for rid, f in futs.items():
            if rid not in out and f.done(): out[rid] = f.result()
        if 0 < len(out) < len(futs) and len(out) >= len(futs) - _tail_count(len(futs)) and t90 is None: t90 = time.time()
        if t90 and time.time() - t90 >= STRAGGLER_MIN * 60:
            for rid in futs:
                if rid not in out: out[rid] = Res(rid, False, err=STRAGGLER_MSG.format(STRAGGLER_MIN))
            break
        if len(out) < len(futs): time.sleep(0.5)
    ex.shutdown(wait=False, cancel_futures=True); res = {r.id: out[r.id] for r in reqs}; tape_write(reqs, res); return res


# ------------------------------------------------------------------ batch mode
def submit_batch(reqs):
    """All requests must use one model. Returns a job dict (JSON-serializable) to store before waiting, so a crash can resume."""
    if replaying(): return {'provider': 'tinker', 'model': reqs[0].model, 'id': 'parallel', 'replay': True, 'ids': {r.id: r.id for r in reqs}, 'n': len(reqs), 'submitted': time.time(), 'results': {k: vars(v) for k, v in replay(reqs).items()}}
    _env(); models = {r.model for r in reqs}; assert len(models) == 1, 'one model per batch'; model = reqs[0].model; C.assert_allowed(model); pv = provider_of(model); ids = {r.id: _batch_id(r.id) for r in reqs}
    if len({*ids.values()}) != len(ids): raise ValueError('request ids collide after cleaning')
    job = {'provider': pv, 'model': model, 'ids': ids, 'submitted': time.time(), 'n': len(reqs), 'keys': {r.id: req_key(r) for r in reqs}}   # keys: for the tape
    if pv == 'google':   # Gemini batch refuses more than 65536 output tokens; larger budgets need standard mode
        for r in reqs: r.max_tokens = min(r.max_tokens, 65000)
    if pv == 'anthropic':
        import anthropic; plan_caching(reqs)
        b = anthropic.Anthropic().messages.batches.create(requests=[{'custom_id': ids[r.id], 'params': _anthropic_params(r)} for r in reqs]); job['id'] = b.id
    elif pv == 'openai':
        from openai import OpenAI
        c = OpenAI(); tmp = cl.RUNS / f'_batch_input_{os.getpid()}_{int(time.time() * 1000)}.jsonl'   # one file per submission: runs in parallel must not share a name; tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text('\n'.join(json.dumps({'custom_id': ids[r.id], 'method': 'POST', 'url': '/v1/responses', 'body': _openai_body(r)}) for r in reqs), encoding='utf-8')
        f = c.files.create(file=open(tmp, 'rb'), purpose='batch'); tmp.unlink(); b = c.batches.create(input_file_id=f.id, endpoint='/v1/responses', completion_window='24h'); job['id'] = b.id; job['input_file'] = f.id
    elif pv == 'google':
        body = {'batch': {'display_name': f'lives-{int(time.time())}', 'input_config': {'requests': {'requests': [{'request': _gemini_body(r), 'metadata': {'key': ids[r.id]}} for r in reqs]}}}}
        if len(json.dumps(body)) > 19_000_000: raise ValueError('Gemini inline batch over 19 MB: use fewer or smaller PDFs (the File API route is not built)')
        job['id'] = _gemini_call(f'models/{model}:batchGenerateContent', body)['name']
    elif pv == 'tinker':   # no batch mode: parallel run, finished at once
        job['id'] = 'parallel'; job['results'] = {r.id: vars(x) for r, x in zip(reqs, run_standard(reqs, workers=8).values())}
    else: raise ValueError(f'no provider for {model}')
    return job


def poll_batch(job):
    """'running' | 'done' | 'failed'."""
    _env(); pv = job['provider']
    if pv == 'tinker': return 'done'
    if pv == 'anthropic':
        import anthropic
        s = anthropic.Anthropic().messages.batches.retrieve(job['id']).processing_status; return 'done' if s == 'ended' else 'running'   # a cancelled batch also ends
    if pv == 'openai':
        from openai import OpenAI
        s = OpenAI().batches.retrieve(job['id']).status; return 'done' if (s == 'completed' or (s == 'cancelled' and job.get('straggler'))) else 'failed' if s in ('failed', 'expired', 'cancelled') else 'running'
    if pv == 'google':
        j = _gemini_call(job['id'], method='GET'); st = (j.get('metadata') or {}).get('state', '')
        return 'done' if (j.get('done') and 'SUCCEEDED' in st) or (job.get('straggler') and j.get('done')) else 'failed' if st in ('JOB_STATE_FAILED', 'BATCH_STATE_FAILED', 'JOB_STATE_CANCELLED', 'BATCH_STATE_CANCELLED', 'BATCH_STATE_EXPIRED', 'JOB_STATE_EXPIRED') or (j.get('done') and 'error' in j) else 'running'


def batch_progress(job):
    """(finished, total) requests of a running batch job, or None when the provider does not say."""
    _env(); pv = job['provider']
    try:
        if pv == 'openai':
            from openai import OpenAI; rc = OpenAI().batches.retrieve(job['id']).request_counts; return rc.completed + rc.failed, rc.total
        if pv == 'anthropic':
            import anthropic; rc = anthropic.Anthropic().messages.batches.retrieve(job['id']).request_counts; tot = rc.processing + rc.succeeded + rc.errored + rc.canceled + rc.expired; return tot - rc.processing, tot
        if pv == 'google':
            bs = (_gemini_call(job['id'], method='GET').get('metadata') or {}).get('batchStats') or {}; tot = int(bs.get('requestCount', 0)); return (tot - int(bs.get('pendingRequestCount', tot)), tot) if tot else None
    except Exception: return None
    return None


def fetch_batch(job):
    """{request id: Res} for a finished job."""
    _env(); pv = job['provider']; back = {v: k for k, v in job['ids'].items()}; out = {}
    if pv == 'tinker': return {k: Res(**v) for k, v in job['results'].items()}
    if pv == 'anthropic':
        import anthropic
        for attempt in range(5):   # JP, 2026-12-06: the results stream failed with ReadError 'Bad file descriptor' (o2); retry with a fresh client
            try:
                out = {}
                for r in anthropic.Anthropic().messages.batches.results(job['id']):
                    k = back[r.custom_id]; out[k] = _anthropic_res(k, r.result.message) if r.result.type == 'succeeded' else Res(k, False, err=f'{r.result.type}: {str(getattr(r.result, "error", ""))[:200]}')
                break
            except Exception as e:
                if attempt == 4: raise
                import time; print(f'fetch_batch: {type(e).__name__}, retry {attempt + 1}'); time.sleep(5 * (attempt + 1))
    elif pv == 'openai':
        from openai import OpenAI
        c = OpenAI(); b = c.batches.retrieve(job['id'])
        for fid in (b.output_file_id, b.error_file_id):
            if not fid: continue
            for line in c.files.content(fid).text.splitlines():
                j = json.loads(line); k = back[j['custom_id']]; resp = j.get('response') or {}
                out[k] = _openai_res(k, resp['body']) if resp.get('status_code') == 200 else Res(k, False, err=json.dumps(j.get('error') or resp.get('body'))[:200])
    elif pv == 'google':
        j = _gemini_call(job['id'], method='GET'); items = ((j.get('response') or {}).get('inlinedResponses') or {}).get('inlinedResponses') or (j.get('response') or {}).get('inlinedResponses') or []
        for it in items:
            k = back[(it.get('metadata') or {}).get('key')]; out[k] = _gemini_res(k, it.get('response') or {'error': it.get('error', 'no response')})
    for k in job['ids']: out.setdefault(k, Res(k, False, err=STRAGGLER_MSG.format(STRAGGLER_MIN) if job.get('straggler') else 'no result returned'))
    if job.get('keys') and not job.get('taped'): tape_write(job['keys'], out); job['taped'] = True
    return out


def cancel_batch(job):
    _env(); pv = job['provider']
    try:
        if pv == 'anthropic':
            import anthropic; anthropic.Anthropic().messages.batches.cancel(job['id'])
        elif pv == 'openai':
            from openai import OpenAI; OpenAI().batches.cancel(job['id'])
        elif pv == 'google': _gemini_call(job['id'] + ':cancel', {})
        return True
    except Exception as e:
        return f'cancel failed: {e}'
