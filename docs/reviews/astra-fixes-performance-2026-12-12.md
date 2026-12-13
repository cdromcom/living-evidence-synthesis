> **AI disclosure.** Written by Claude Opus 5.5 (Claude Code) on 2026-12-12. Measured: JavaScript bytes and requests, DOMContentLoaded, load and Largest Contentful Paint (LCP) for the home page and one node page (EVD-222), before and after the A21 change (header search loads a compact index on first open instead of importing the full graph). Script: `docs/reviews/astra-fixes-performance-measure-2026-12-12.py`. Prompt: JP's task list for the Astra review fixes (A21).

# A21 performance, before and after (2026-12-12)

## How it was measured

- Production builds (`npm run build`, then `next start -p 3911`, Node 22.14.0) of `origin/main` at 21ca432d (before) and of branch `astra-review-fixes-2026-12-12` (after), on JP's laptop, server and browser on the same machine (localhost, no network throttling).
- Browser: Brave (Chromium), headless, driven by Python Playwright 1.61.0. Each load uses a new browser context with the HTTP cache disabled (cold load). One warm-up load per page is discarded, then 5 loads; the table shows the median of the 5.
- Bytes are bytes on the wire (compressed), from the Chrome DevTools Protocol.
- "Page JS" counts only the scripts named in the page's own HTML, that is, the code the page needs to run. "All JS" also counts scripts Next.js downloads after the page loads to prefetch the pages that visible links point to.
- Firefox: not measured. Playwright's Firefox is not installed in `~/Library/Caches/ms-playwright` (only Chromium headless shells and ffmpeg are there), and the task said not to download browsers.

## Results (Brave, median of 5 cold loads)

| Page | Measure | Before | After |
|---|---|---:|---:|
| Home `/` | Page JS bytes | 2,200,473 | 207,193 |
| Home `/` | Page JS requests | 10 | 8 |
| Home `/` | All JS bytes (with link prefetch) | 2,238,512 | 2,247,919 |
| Home `/` | All JS requests (with link prefetch) | 18 | 17 |
| Home `/` | DOMContentLoaded (ms) | 170 | 173 |
| Home `/` | Load event (ms) | 311 | 443 |
| Home `/` | LCP (ms) | 168 | 168 |
| Node `/nodes/EVD-222` | Page JS bytes | 2,216,246 | 2,207,531 |
| Node `/nodes/EVD-222` | Page JS requests | 12 | 11 |
| Node `/nodes/EVD-222` | All JS bytes (with link prefetch) | 2,238,512 | 2,247,919 |
| Node `/nodes/EVD-222` | All JS requests (with link prefetch) | 18 | 17 |
| Node `/nodes/EVD-222` | DOMContentLoaded (ms) | 179 | 182 |
| Node `/nodes/EVD-222` | Load event (ms) | 323 | 347 |
| Node `/nodes/EVD-222` | LCP (ms) | 180 | 180 |

Per-run load times (ms): home before 276, 318, 320, 304, 311; home after 420, 447, 441, 456, 443; node before 331, 295, 347, 316, 323; node after 309, 347, 349, 387, 331.

## What the numbers mean

- The home page's own JavaScript fell from 2.2 MB to 0.2 MB, because the header search no longer bundles the graph (913 nodes with their Markdown).
- The browser still downloads the graph chunk (about 2.0 MB compressed, 13.6 MB uncompressed) on the home page, because Next.js prefetches the pages that the home page links to (graph, nodes, node pages), and those pages still import the full graph. In the after build the chunk is requested at about 254 ms, after DOMContentLoaded, and finishes at about 414 ms; the load event waits for it, which is why the home page's load event is later (443 ms against 311 ms). DOMContentLoaded and LCP did not change.
- Node pages barely changed: other components on the node page (for example the source citation) still import the full graph, so the page still needs the 2.2 MB chunk. Removing that would be a separate change.
- The search index is fetched only when search is first opened: `/search-index.json`, built statically at build time, 1.1 MB (the tags make up most of it). Local `next start` sent it uncompressed even when asked for gzip; whether the live host compresses it was not checked.
- These are localhost numbers with no network delay; on a real connection the byte savings matter more and the timings will be larger.
