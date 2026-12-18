"""Minimal client for the three decision models (Perplexity Decider 1.3, Liquid d1.3-ultra, with d1.2-ultra as the fallback, Baseten bison-1; Jev was dropped on 2026-11-26). JP, 2026-11-27: all three vote (roles.decision_models). bison-1 and Perplexity read text only; only Liquid reads images. Keys come from
~/.config/lives-ai-raters/.env (PERPLEXITY_API_KEY, LIQUID_API_KEY); never print or commit them.
Same request shapes as benchmarking-validation/run_raters.py. A question is noul(...) (returns a probability) or choice(...)."""
import os, time
from pathlib import Path
import requests

MODELS = {'perplexity': 'pplx-decider-v1.3', 'liquid': 'd1.3-ultra', 'baseten': 'decision-models/baseten-bison-latest'}
KEY_ENV = {'perplexity': 'PERPLEXITY_API_KEY', 'liquid': 'LIQUID_API_KEY', 'baseten': 'BASETEN_API_KEY'}
PRICE_PER_M = {'perplexity': 0.02, 'liquid': 0.042, 'baseten': 0.10}   # USD per million input tokens, list prices (2026-11-23; baseten bison-1 added 2026-11-27)


PREFERRED = {'liquid': ['d1.3-ultra', 'd1.2-ultra']}   # JP, 2026-11-27: use the newest Liquid model the API accepts; d1.3-ultra returned HTTP 404 on 2026-11-27 but answered 84 of 84 calls in the ensemble test of 2026-12-04, so it is used and d1.2-ultra is only the fallback
TEXT_ONLY = {'perplexity', 'baseten'}   # cannot read screenshots: bison-1 read digits wrongly in an image test (0.03 for a correct quote), so for an item scored on a screenshot these models abstain and the sheet shows NOT_USED_TEXT_ONLY
NOT_USED_TEXT_ONLY = 'not used (text only)'
_PAIR = {'same': {'type': 'noul', 'instructions': 'Do TEXT A and TEXT P say exactly the same thing?'}}


def resolve_preferred():
    """Probe each preferred model id with one trivial question and keep the first that answers (cached for the process). Returns {provider: model id used}."""
    for prov, cands in PREFERRED.items():
        if os.environ.get(KEY_ENV.get(prov, ''), '') == '': continue
        for mid in cands:
            if mid == MODELS.get(prov) and prov in _RESOLVED: break
            old = MODELS[prov]; MODELS[prov] = mid
            r, e = decide(prov, 'TEXT A: 0.58\nTEXT P: 0.58', _PAIR, retries=1)
            if r: _RESOLVED[prov] = mid; break
            MODELS[prov] = old
    return dict(_RESOLVED)


_RESOLVED = {}
def load_env(path=None):
    p = Path(path or Path.home() / '.config' / 'lives-ai-raters' / '.env')
    if p.exists():
        for line in p.read_text().splitlines():
            if '=' in line and not line.lstrip().startswith('#'):
                k, v = line.split('=', 1); os.environ.setdefault(k.strip(), v.strip().strip('"\''))
    if not _RESOLVED and not os.environ.get('LIVES_NO_PROBE'): resolve_preferred()


def missing_keys(providers):
    """Names of the key variables (never their values) that are not set for these decision-model providers."""
    return [KEY_ENV[p] for p in providers if not os.environ.get(KEY_ENV[p], '')]


def noul(q): return {'type': 'noul', 'instructions': q}
def choice(q, opts): return {'type': 'choice', 'instructions': q, 'criteria': opts}


def image_data_url(path, max_side=1600):
    """JPEG data URL (Liquid d1.2 takes base64 images, at most 4.5 MB per request in all)."""
    import base64, io
    from PIL import Image
    im = Image.open(path).convert('RGB'); im.thumbnail((max_side, max_side)); b = io.BytesIO(); im.save(b, 'JPEG', quality=85)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def request_for(provider, state: str, questions: dict, images=None):
    m = MODELS[provider]; key = os.environ.get(KEY_ENV[provider], '')
    if provider == 'perplexity':
        return ('https://api.perplexity.ai/v1/decisions', {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'},
                {'model': m, 'state': [state], 'questions': questions})
    if provider == 'liquid':
        return ('https://api.liquid.ai/decisions/v1/systemone', {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'},
                {'model': m, 'state': state, 'questions': questions, **({'images': [image_data_url(p) for p in images]} if images else {})})   # Perplexity Decider is text only: images are sent to Liquid only
    if provider == 'baseten':   # bison-1 on Baseten Model APIs; images go inside state.messages (at most 16 per request)
        content = [{'type': 'text', 'text': state}] + [{'type': 'image_url', 'image_url': {'url': image_data_url(p)}} for p in (images or [])]
        return ('https://inference.baseten.co/v1/systemone', {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'},
                {'model': m, 'state': {'messages': [{'role': 'user', 'content': content}]}, 'questions': questions})
    raise ValueError(provider)


def _dm_key(body):
    import hashlib, json as _j; return hashlib.sha256(_j.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def decide(provider, state, questions, retries=4, images=None):
    """Returns (response_json, error). Retries on rate limits and server errors. Recorded to LIVES_TAPE and answered from LIVES_REPLAY_FROM like llm_batch (JP, 2026-12-18)."""
    import os, json as _j
    url, headers, body = request_for(provider, state, questions, images); key = _dm_key({'url': url, 'body': body})
    if os.environ.get('LIVES_REPLAY_FROM'):
        import llm_batch as _L; e = _L._tape()['key'].get(key)
        return (e['json'], e.get('error')) if e else (None, 'replay: no recorded answer')
    out = _decide(url, headers, body, retries)
    import llm_batch as _L; _L._tape_line({'key': key, 'id': f'decision:{provider}', 'model': provider, 'res': {'json': out[0], 'error': out[1]}})
    return out


def _decide(url, headers, body, retries):
    err = None
    for attempt in range(retries):
        try:
            r = requests.post(url, headers=headers, json=body, timeout=120)
        except requests.RequestException as e:
            err = str(e)
        else:
            if r.status_code == 200: return r.json(), None
            err = f'HTTP {r.status_code}: {r.text[:300]}'
            if r.status_code not in (429, 500, 502, 503, 504, 529): return None, err
        time.sleep(2 ** attempt * 2)
    return None, err
