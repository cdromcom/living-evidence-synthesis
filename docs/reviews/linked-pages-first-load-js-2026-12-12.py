"""Per-route first-load JS: chunks referenced by each route's HTML, raw and gzip sizes from .next/static.
Next 16 (Turbopack) no longer prints First Load JS in `next build`, so this recomputes it.
Args: BASE NEXT_DIR LABEL OUT"""
import gzip, json, os, re, sys, urllib.request
BASE, NEXT, LABEL, OUT = sys.argv[1:5]
ROUTES = ["/", "/nodes/EVD-222", "/nodes/SRC-028", "/nodes", "/quality", "/contribute", "/review", "/about", "/graph"]
res = {}
for r in ROUTES:
    html = urllib.request.urlopen(BASE + r).read().decode()
    chunks = sorted(set(re.findall(r'/_next/static/chunks/[^"\'\s\\]+?\.js', html)))
    raw = gz = 0; biggest = (0, "")
    for c in chunks:
        b = open(os.path.join(NEXT, "static", c.split("/_next/static/", 1)[1]), "rb").read()
        raw += len(b); g = len(gzip.compress(b, 9)); gz += g
        biggest = max(biggest, (len(b), c.rsplit("/", 1)[1]))
    res[r] = {"chunks": len(chunks), "raw_bytes": raw, "gzip_bytes": gz, "html_bytes": len(html.encode()), "largest_chunk": biggest}
    print(LABEL, r, json.dumps(res[r]))
json.dump(res, open(OUT, "w"), indent=1)
