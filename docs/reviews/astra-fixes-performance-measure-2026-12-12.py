"""Cold-load performance of the home page, node pages and other linked pages, median of 5 runs, Brave via Playwright."""
import json, statistics, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1]
LABEL = sys.argv[2]
OUT = sys.argv[3]
PAGES = {
    "home": "/",
    "node EVD-222": "/nodes/EVD-222",
    "node SRC-028": "/nodes/SRC-028",
    "nodes list": "/nodes",
    "quality": "/quality",
    "contribute": "/contribute",
    "review": "/review",
}
BRAVE = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
RUNS = 5

LCP_JS = """() => new Promise(res => {
  let v = null;
  try {
    new PerformanceObserver(l => { for (const e of l.getEntries()) v = e.startTime; })
      .observe({type: 'largest-contentful-paint', buffered: true});
  } catch (e) {}
  setTimeout(() => res(v), 300);
})"""

def one(browser, url):
    ctx = browser.new_context()  # fresh profile state: empty HTTP cache
    page = ctx.new_page()
    cdp = ctx.new_cdp_session(page)
    cdp.send("Network.enable")
    cdp.send("Network.setCacheDisabled", {"cacheDisabled": True})
    reqs = {}
    def on_resp(p):
        r = p["response"]
        reqs[p["requestId"]] = {"url": r["url"], "mime": r.get("mimeType", ""), "type": p.get("type")}
    def on_fin(p):
        if p["requestId"] in reqs:
            reqs[p["requestId"]]["bytes"] = p["encodedDataLength"]
    cdp.on("Network.responseReceived", on_resp)
    cdp.on("Network.loadingFinished", on_fin)
    resp = page.goto(url, wait_until="load")
    try:
        html = resp.text()
    except Exception:
        # Very large HTML (the 13 MB /nodes page) is evicted from the browser's
        # inspector cache; the rendered DOM still lists the same <script src> tags.
        html = page.content()
    page.wait_for_timeout(1500)
    nav = page.evaluate("() => { const n = performance.getEntriesByType('navigation')[0]; return {dcl: n.domContentLoadedEventEnd, load: n.loadEventEnd}; }")
    lcp = page.evaluate(LCP_JS)
    js = [r for r in reqs.values() if r.get("type") == "Script" or r["url"].split("?")[0].endswith(".js")]
    import re
    own = set(re.findall(r'/_next/static/chunks/[^"' + "'" + r'\s]+?\.js', html))
    page_js = [r for r in js if any(r["url"].endswith(o) for o in own)]
    out = {"page_js_requests": len(page_js), "page_js_bytes": sum(r.get("bytes", 0) for r in page_js),
           "js_requests": len(js), "js_bytes": sum(r.get("bytes", 0) for r in js),
           "all_bytes": sum(r.get("bytes", 0) for r in reqs.values()),
           "dcl_ms": nav["dcl"], "load_ms": nav["load"], "lcp_ms": lcp}
    ctx.close()
    return out

results = {}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=BRAVE, headless=True)
    for name, path in PAGES.items():
        one(browser, BASE + path)  # warm the server (not the browser), discarded
        runs = [one(browser, BASE + path) for _ in range(RUNS)]
        med = {k: statistics.median([r[k] for r in runs if r[k] is not None]) if any(r[k] is not None for r in runs) else None for k in runs[0]}
        results[name] = {"median": med, "runs": runs}
        print(LABEL, name, json.dumps(med))
    browser.close()
json.dump(results, open(OUT, "w"), indent=1)
