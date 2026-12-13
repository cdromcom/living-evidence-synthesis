> **AI disclosure.** Written by Claude Opus 5.5 (Claude Code subagent) on 2026-12-12. Prompt, in one sentence: stop pages other than /graph from shipping the whole graph dataset to the browser, measure before and after, and open a pull request without merging it. Output: the before/after measurements for that change (per-route first-load JavaScript, and cold-load bytes, requests and timings in Brave), with what was changed and how it was measured. Raw data: `docs/reviews/linked-pages-performance-2026-12-12-data/`.

# Linked pages without the full graph: performance before and after (2026-12-12)

## What changed

`lib/graph-data.generated.json` (13,988,859 bytes, about 14.0 MB) was bundled into a 13.6 MB JavaScript chunk (about 2.0 MB compressed) that every page with one of the client components below loaded, and that the home page and others downloaded in the background through link prefetch. A dependency trace from every `"use client"` file found these paths to the JSON (only `GraphExplorer`, used by `/graph`, still reaches it):

| Client component | Path to the graph JSON | Fix |
|---|---|---|
| `components/QualitySignalsTable.tsx`, `components/ScaleTooltip.tsx` (node pages) | `lib/scales.ts` imported label tables from `lib/data.ts` | Label tables, types and tag readers moved to the new `lib/data-shared.ts`, which does not import the JSON. `lib/data.ts` re-exports it, so server code is unchanged. `lib/scales.ts` imports from `data-shared`. |
| `components/EvidenceQualityTable.tsx` (`/quality`) | `lib/qualityColumns.ts`, which reads the graph for two columns | The server page computes the cells (as before) and now also passes the column list (id, label, group, default visibility) as a prop. |
| `components/NodesExplorer.tsx` (`/nodes`) | `NODE_TYPE_ORDER`, `getDegree` from `lib/data.ts` | `NODE_TYPE_ORDER` from `data-shared`; connection counts passed from the server as a prop. The server page also now sends only the seven fields the list uses, not node bodies, which cut the `/nodes` HTML from 13.8 MB to 1.4 MB. |
| `components/ContributeForm.tsx`, `components/NodePicker.tsx` (`/contribute`) | `ALL_NODES` | Both use the existing `/search-index.json` (id, type, title, tags) through a shared loader, `lib/searchIndex.ts`, fetched once the user is signed in. |
| `components/LiveReviewPanel.tsx` (`/review`) | `getNodeById` for the node-type badge | Same loader, fetched only when there are reviews to show. |
| Links to `/graph` (header, mobile menu, footer, home, about, narratives) | Link prefetch downloaded the `/graph` JavaScript and data (about 4 MB) from every page | `prefetch={false}` on those links. `/graph` itself is unchanged; it loads when clicked. |

`components/SearchPalette.tsx` now uses the same loader, so a page that needs the index fetches it once.

## How it was measured

- Production builds (`next build`, then `next start`, Node 22.14.0) of `origin/main` at 091fdc7b (before, port 3201) and of branch `slim-linked-pages-2026-12-12` (after, port 3202), on JP's laptop, server and browser on the same machine (localhost, no throttling). Both servers ran at the same time; runs alternated before, after, before, after (23:31 to 23:39 EST).
- Cold loads: `docs/reviews/astra-fixes-performance-measure-2026-12-12.py` (PAGES extended to the seven pages below). Brave 1.101.63 (Chromium 159), headless, Python Playwright 1.61.0, new browser context with HTTP cache disabled for every load, one discarded warm-up, then the median of 5 loads. Bytes are bytes on the wire (compressed), from the Chrome DevTools Protocol. "Page JS" counts only the scripts named in the page's own HTML; "All JS" also counts scripts Next.js prefetches for visible links within 1.5 s after load.
- First-load JS per route: Next.js 16 with Turbopack no longer prints First Load JS in the `next build` output (the route table lists only the routes), so `docs/reviews/linked-pages-first-load-js-2026-12-12.py` recomputes it: the scripts named in each route's HTML, with their sizes read from `.next/static` (raw, and gzip level 9).
- Firefox: not measured. Playwright's Firefox is not installed in `~/Library/Caches/ms-playwright` (only Chromium headless shells and ffmpeg), and the task said not to download browsers.
- Another agent was running a headless browser on the same laptop during the measurements, so the millisecond figures have more spread than usual; the byte and request counts were identical across rounds.

## First-load JavaScript per route (from the build output)

| Route | Scripts before | Scripts after | JS bytes before (raw) | JS bytes after (raw) | JS bytes before (gzip -9) | JS bytes after (gzip -9) | HTML bytes before | HTML bytes after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `/` | 9 | 9 | 825,366 | 825,790 | 242,575 | 242,718 | 50,328 | 50,525 |
| `/nodes/EVD-222` | 12 | 11 | 14,521,753 | 883,888 | 2,228,159 | 261,609 | 215,760 | 215,477 |
| `/nodes/SRC-028` | 12 | 11 | 14,521,753 | 883,888 | 2,228,159 | 261,609 | 714,288 | 714,005 |
| `/nodes` | 11 | 10 | 14,504,912 | 867,017 | 2,223,090 | 256,564 | 13,773,547 | 1,361,927 |
| `/quality` | 11 | 10 | 14,486,772 | 833,160 | 2,216,123 | 245,147 | 955,694 | 958,696 |
| `/contribute` | 11 | 10 | 14,514,358 | 865,537 | 2,225,426 | 255,683 | 38,046 | 37,960 |
| `/review` | 11 | 10 | 14,483,208 | 834,405 | 2,215,506 | 245,785 | 48,831 | 48,745 |
| `/about` | 9 | 9 | 825,366 | 825,790 | 242,575 | 242,718 | 49,043 | 49,240 |
| `/graph` | 12 | 11 | 14,503,384 | 14,503,202 | 2,222,313 | 2,221,633 | 13,958,939 | 13,958,851 |

The 13.6 MB chunk (raw) is gone from every route except `/graph`. The `/graph` route still loads the graph, as intended; its total JavaScript changed by 182 bytes (some code moved between chunks; its largest chunk grew from 13,649,307 to 13,666,113 bytes).

## Cold loads in Brave (median of 5, two rounds)

Byte and request counts were the same in both rounds, so they are listed once; "All bytes" and the timings are listed per round.

| Page | Measure | Before | After |
|---|---|---:|---:|
| home `/` | Page JS bytes | 207,196 | 207,342 |
| home `/` | Page JS requests | 8 | 8 |
| home `/` | All JS bytes (with link prefetch) | 2,247,937 | 260,132 |
| home `/` | All JS requests (with link prefetch) | 17 | 14 |
| home `/` | All bytes, every request, round 1 | 6,389,699 | 623,009 |
| home `/` | All bytes, every request, round 2 | 6,390,440 | 623,009 |
| home `/` | DOMContentLoaded ms, round 1 | 217.5 | 203.4 |
| home `/` | DOMContentLoaded ms, round 2 | 189.1 | 229.5 |
| home `/` | load ms, round 1 | 367.4 | 313.2 |
| home `/` | load ms, round 2 | 300.0 | 397.2 |
| home `/` | LCP ms, round 1 | 208.0 | 192.0 |
| home `/` | LCP ms, round 2 | 176.0 | 212.0 |
| node EVD-222 `/nodes/EVD-222` | Page JS bytes | 2,207,549 | 227,081 |
| node EVD-222 `/nodes/EVD-222` | Page JS requests | 11 | 10 |
| node EVD-222 `/nodes/EVD-222` | All JS bytes (with link prefetch) | 2,247,937 | 260,132 |
| node EVD-222 `/nodes/EVD-222` | All JS requests (with link prefetch) | 17 | 14 |
| node EVD-222 `/nodes/EVD-222` | All bytes, every request, round 1 | 6,509,864 | 745,340 |
| node EVD-222 `/nodes/EVD-222` | All bytes, every request, round 2 | 6,509,864 | 744,562 |
| node EVD-222 `/nodes/EVD-222` | DOMContentLoaded ms, round 1 | 256.7 | 231.9 |
| node EVD-222 `/nodes/EVD-222` | DOMContentLoaded ms, round 2 | 221.5 | 276.4 |
| node EVD-222 `/nodes/EVD-222` | load ms, round 1 | 488.1 | 364.4 |
| node EVD-222 `/nodes/EVD-222` | load ms, round 2 | 346.7 | 380.6 |
| node EVD-222 `/nodes/EVD-222` | LCP ms, round 1 | 264.0 | 228.0 |
| node EVD-222 `/nodes/EVD-222` | LCP ms, round 2 | 220.0 | 272.0 |
| node SRC-028 `/nodes/SRC-028` | Page JS bytes | 2,207,549 | 227,081 |
| node SRC-028 `/nodes/SRC-028` | Page JS requests | 11 | 10 |
| node SRC-028 `/nodes/SRC-028` | All JS bytes (with link prefetch) | 2,247,937 | 260,132 |
| node SRC-028 `/nodes/SRC-028` | All JS requests (with link prefetch) | 17 | 14 |
| node SRC-028 `/nodes/SRC-028` | All bytes, every request, round 1 | 7,187,309 | 1,423,133 |
| node SRC-028 `/nodes/SRC-028` | All bytes, every request, round 2 | 7,187,309 | 1,423,133 |
| node SRC-028 `/nodes/SRC-028` | DOMContentLoaded ms, round 1 | 242.9 | 215.1 |
| node SRC-028 `/nodes/SRC-028` | DOMContentLoaded ms, round 2 | 260.2 | 268.6 |
| node SRC-028 `/nodes/SRC-028` | load ms, round 1 | 471.5 | 330.2 |
| node SRC-028 `/nodes/SRC-028` | load ms, round 2 | 371.6 | 399.1 |
| node SRC-028 `/nodes/SRC-028` | LCP ms, round 1 | 236.0 | 208.0 |
| node SRC-028 `/nodes/SRC-028` | LCP ms, round 2 | 252.0 | 260.0 |
| nodes list `/nodes` | Page JS bytes | 2,202,128 | 221,699 |
| nodes list `/nodes` | Page JS requests | 10 | 9 |
| nodes list `/nodes` | All JS bytes (with link prefetch) | 2,247,937 | 260,132 |
| nodes list `/nodes` | All JS requests (with link prefetch) | 17 | 14 |
| nodes list `/nodes` | All bytes, every request, round 1 | 8,486,808 | 840,189 |
| nodes list `/nodes` | All bytes, every request, round 2 | 8,486,808 | 840,189 |
| nodes list `/nodes` | DOMContentLoaded ms, round 1 | 545.8 | 219.6 |
| nodes list `/nodes` | DOMContentLoaded ms, round 2 | 600.4 | 258.8 |
| nodes list `/nodes` | load ms, round 1 | 546.8 | 367.1 |
| nodes list `/nodes` | load ms, round 2 | 601.7 | 433.6 |
| nodes list `/nodes` | LCP ms, round 1 | 300.0 | 196.0 |
| nodes list `/nodes` | LCP ms, round 2 | 296.0 | 236.0 |
| quality `/quality` | Page JS bytes | 2,195,098 | 210,162 |
| quality `/quality` | Page JS requests | 10 | 9 |
| quality `/quality` | All JS bytes (with link prefetch) | 2,251,987 | 262,952 |
| quality `/quality` | All JS requests (with link prefetch) | 18 | 15 |
| quality `/quality` | All bytes, every request, round 1 | 6,640,179 | 875,466 |
| quality `/quality` | All bytes, every request, round 2 | 6,640,179 | 875,466 |
| quality `/quality` | DOMContentLoaded ms, round 1 | 271.5 | 247.6 |
| quality `/quality` | DOMContentLoaded ms, round 2 | 252.0 | 250.2 |
| quality `/quality` | load ms, round 1 | 546.9 | 367.9 |
| quality `/quality` | load ms, round 2 | 465.6 | 431.4 |
| quality `/quality` | LCP ms, round 1 | 252.0 | 228.0 |
| quality `/quality` | LCP ms, round 2 | 232.0 | 232.0 |
| contribute `/contribute` | Page JS bytes | 2,204,458 | 220,769 |
| contribute `/contribute` | Page JS requests | 10 | 9 |
| contribute `/contribute` | All JS bytes (with link prefetch) | 2,231,436 | 240,393 |
| contribute `/contribute` | All JS requests (with link prefetch) | 15 | 12 |
| contribute `/contribute` | All bytes, every request, round 1 | 6,350,369 | 581,961 |
| contribute `/contribute` | All bytes, every request, round 2 | 6,350,369 | 581,961 |
| contribute `/contribute` | DOMContentLoaded ms, round 1 | 184.9 | 180.3 |
| contribute `/contribute` | DOMContentLoaded ms, round 2 | 205.1 | 200.7 |
| contribute `/contribute` | load ms, round 1 | 428.1 | 304.6 |
| contribute `/contribute` | load ms, round 2 | 481.1 | 321.0 |
| contribute `/contribute` | LCP ms, round 1 | 172.0 | 164.0 |
| contribute `/contribute` | LCP ms, round 2 | 188.0 | 184.0 |
| review `/review` | Page JS bytes | 2,194,461 | 210,795 |
| review `/review` | Page JS requests | 10 | 9 |
| review `/review` | All JS bytes (with link prefetch) | 2,231,436 | 240,393 |
| review `/review` | All JS requests (with link prefetch) | 15 | 12 |
| review `/review` | All bytes, every request, round 1 | 6,351,324 | 582,924 |
| review `/review` | All bytes, every request, round 2 | 6,351,324 | 582,924 |
| review `/review` | DOMContentLoaded ms, round 1 | 216.1 | 219.1 |
| review `/review` | DOMContentLoaded ms, round 2 | 239.5 | 213.5 |
| review `/review` | load ms, round 1 | 416.8 | 346.0 |
| review `/review` | load ms, round 2 | 437.9 | 342.8 |
| review `/review` | LCP ms, round 1 | 204.0 | 208.0 |
| review `/review` | LCP ms, round 2 | 228.0 | 204.0 |

## Reading the results

- Page JS fell from about 2.2 MB to about 0.21 to 0.23 MB on both node pages, the nodes list, quality, contribute and review. Home was already 0.21 MB after PR #142.
- All JS, with link prefetch, fell from about 2.25 MB to about 0.24 to 0.26 MB on every measured page, because no page prefetches `/graph` any more and no prefetched page carries the graph chunk.
- All bytes per load fell from 6.4 to 8.5 MB to 0.58 to 1.42 MB. The largest single drop is `/nodes`: its HTML was 13.8 MB because every node body was sent to the browser.
- Timings: `/nodes` was clearly faster (DOMContentLoaded 546 and 600 ms before, 220 and 259 ms after; LCP 300 and 296 ms before, 196 and 236 ms after). The load event was earlier after the change in 11 of 14 page-round pairs; the three exceptions are all in round 2: home (300.0 ms before, 397.2 after), node EVD-222 (346.7, 380.6) and node SRC-028 (371.6, 399.1). DOMContentLoaded and LCP on the other pages moved by tens of milliseconds in both directions between rounds, which is within the spread of this setup.
- `/search-index.json` is served uncompressed by `next start` (1,110,765 bytes); a host that compresses responses would send much less. It is only fetched on `/contribute` after sign-in, on `/review` when there are reviews, and when the search box is opened, so it does not appear in the cold loads above.
