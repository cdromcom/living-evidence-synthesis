#!/usr/bin/env node
// Fails (exit 1) when the vault, the generated graph or the site code breaks a rule JP set during the
// winter-break design rounds (DESIGN-LOG.md, docs/design/site-design-rules.md, Skill.md rules 7 to 12).
// Run: npm run check:design   (also runs in the "Regenerate graph data" workflow after every vault change)
// Data rules are checked on what a pipeline run writes, so a new LIVES-DP batch that breaks one turns the check red.
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";

const ROOT = new URL("..", import.meta.url).pathname;
const read = (p) => readFileSync(join(ROOT, p), "utf8");
const errors = [];
const fail = (rule, msg) => errors.push(`${rule}: ${msg}`);

// ---------- data: the generated graph ----------
const graph = JSON.parse(read("lib/graph-data.generated.json"));
const srcs = graph.nodes.filter((n) => n.type === "SRC");
for (const n of srcs) {
  const ex = n.extras ?? {};
  const year = Number(String(ex.apaYear ?? "").trim());
  if (!Number.isInteger(year) || year < 1900) fail("Source year", `${n.id} (${n.filename}) has no publication year`);
  else if (year < 2023) fail("2023 onward", `${n.id} (${n.filename}) is from ${year}; sources must be from 2023 on`);
  for (const k of ["apaYear", "doi", "apaContainer", "apaLandingUrl", "apaVolume"]) {
    if (/not reported/i.test(String(ex[k] ?? ""))) fail("No 'Not reported' values", `${n.id} has ${k} = "${ex[k]}"`);
  }
}
for (const n of graph.nodes) {
  if (!["AI draft", "Human validated"].includes(n.curationStatus)) fail("Two statuses", `${n.id} has status "${n.curationStatus}"`);
}

// ---------- every node page: citations are superscripts (JP, 2026-12-21) ----------
// Runs the same conversion the pages use (lib/citations.ts) on every node of every type, then looks for a bracketed
// citation still showing in running text (outside link targets and titles, quotes, tags and code). Needs Node's
// --experimental-strip-types (npm run check:design passes it).
const { superscriptCitations } = await import(new URL("../lib/citations.ts", import.meta.url).href);
const STRICT_CITE = /\((?:[A-Z][\w'’-]+ (?:et al\.|(?:&|and) [A-Z][\w'’-]+),? (?:19|20)\d{2}[a-z]?|[A-Z][\w'’-]+, (?:19|20)\d{2}[a-z]?|(?:Tables?|Figures?|Fig\.|Sections?|Appendix|Supplementary (?:Table|Figure)) [A-Z0-9][\w.]*(?:, pp?\. \d+)?)[^()]{0,40}\)/g;
const leftovers = {};
const inQuote = [];
for (const n of graph.nodes) {
  const out = superscriptCitations(n.bodyMarkdown || "");
  // Quoted words are the study authors' own text: a bracket inside a quotation stays as written (JP, 2026-12-21).
  for (const l of out.split("\n")) {
    for (const m of l.matchAll(/<span class="cite"[^>]*>\d+<\/span>/g)) {
      const pre = l.slice(0, m.index).replace(/<span class="cite"[^>]*>\d+<\/span>/g, "").replace(/\]\([^)]*\)/g, "]");
      const post = l.slice(m.index + m[0].length);
      const straight = (pre.match(/"/g) || []).length % 2 === 1 && /"/.test(post);
      const curly = (pre.match(/“/g) || []).length > (pre.match(/”/g) || []).length && /”/.test(post);
      if (straight || curly) inQuote.push(n.id);
    }
  }
  const visible = out
    .split("\n")
    .filter((l) => !/^\s*#/.test(l))
    .map((l) => l
      .replace(/\]\(\/nodes\/[A-Z]{3}-\d+ "(?:[^"\\]|\\.)*"\)/g, "]")
      .replace(/\]\([^)\n]*\)/g, "]")
      .replace(/“[^”]*”/g, "")
      .replace(/(^|[\s(\[*_>:])"[^"\n]{3,}?"(?=$|[\s).,;:!?\]*_<])/g, "$1")
      .replace(/<[^>]*>/g, "")
      .replace(/`[^`]*`/g, ""))
    .join("\n");
  const hits = visible.match(STRICT_CITE) || [];
  if (hits.length) (leftovers[n.type] ||= []).push(`${n.id} ${hits[0]}`);
}
if (inQuote.length)
  fail("Quotes stay as written", `${inQuote.length} citation marker(s) sit inside quoted text, e.g. ${[...new Set(inQuote)].slice(0, 3).join(", ")}`);
for (const [t, list] of Object.entries(leftovers))
  fail("Superscript citations", `${list.length} ${t} page(s) still show a bracketed citation, e.g. ${list.slice(0, 3).join("; ")}`);

// ---------- data: the vault pages a run writes ----------
const DG = join(ROOT, "vault/sysrev/dgraph");
const pages = [];
for (const dir of readdirSync(DG, { withFileTypes: true })) {
  if (!dir.isDirectory() || dir.name === "archive") continue;
  for (const f of readdirSync(join(DG, dir.name))) if (f.endsWith(".md")) pages.push(join(dir.name, f));
}
const norm = (s) => s.replace(/[^a-z0-9]+/gi, " ").trim().toLowerCase();
for (const rel of pages) {
  const md = readFileSync(join(DG, rel), "utf8");
  // One entry per linked node in each section (Skill.md rule 8).
  for (const sec of md.split(/^#{2,3} /m).slice(1)) {
    const head = sec.split("\n")[0].trim();
    if (/^(Provenance|Snippet|Quality|TRIPOD|AI use|Node properties)/i.test(head)) continue;
    const links = [...sec.matchAll(/^-\s+\[\[([^\]|#]+)/gm)].map((m) => m[1].trim());   // top-level items only: an evidence item may sit under two claims
    const seen = new Set();
    for (const l of links) {
      if (seen.has(l)) { fail("One entry per linked node", `${rel}, section "${head}", lists "${l}" twice`); break; }
      seen.add(l);
    }
  }
  // A citation with no year, or a page number below 1 (a broken printed-page map), is a pipeline error.
  for (const m of md.matchAll(/([A-Z][\w'’-]+(?: et al\.| & [A-Z][\w'’-]+)?) Not reported/g)) {
    fail("Citation year", `${rel} cites "${m[0]}"`);
    break;
  }
  if (/\bpp?\. -\d+/.test(md)) fail("Page numbers", `${rel} has a page number below 1 (printed-page map is off)`);
  // No horizontal rule between a source's Caveats and the next section (JP, 2026-12-21).
  if (rel.startsWith("source/")) {
    const cav = md.match(/^### 🛑 Caveats[\s\S]*?(?=^## |$(?![\s\S]))/m);
    if (cav && /^---[ \t]*$/m.test(cav[0])) fail("No rule after Caveats", `${rel} has a horizontal rule in or after its Caveats section`);
  }
  // A wording that repeats the question gets no "Also stated as" heading (Skill.md rule 11).
  if (rel.startsWith("questions/")) {
    const title = (md.match(/^## Question\s*\n+([^\n]+)/m) ?? [])[1] ?? rel.replace(/^questions\/QUE - |\.md$/g, "");
    for (const m of md.matchAll(/^#### Also stated as:\s*(.+)$/gm)) {
      if (norm(m[1]) === norm(title)) fail("No repeated wording", `${rel} has an "Also stated as" that repeats the question`);
    }
  }
}

// ---------- site code: rules that live in components ----------
const code = (p) => (existsSync(join(ROOT, p)) ? read(p) : "");
const plot = code("components/ClaimResultsPlot.tsx");
if (/overflow-(x|y)?-?(auto|scroll)|max-h-/.test(plot)) fail("No scrolling in Weighted Evidence", "ClaimResultsPlot.tsx has a scroll container or max-height");
if (!/<h2 id="claim-results-heading" className="sr-only">/.test(plot)) fail("Plot titles", "the synthesis plot shows a long visible heading; only the short per-panel title is visible");
if (/Figure \d/.test(plot)) fail("Plot titles", 'the synthesis plot shows a "Figure" label');
if (!/data-plot-title/.test(plot) || !/\.toLowerCase\(\)/.test(plot)) fail("Plot titles", "each synthesis plot needs a short lowercase title naming the metric and the grouping rule");
if (/with 95% CI\s*<\/p>/.test(plot)) fail("No plot footer", "the synthesis plot has an axis-label footer; the metric belongs in the title and the hover note");
if (/\bitalic\b/.test(plot) || /<i>/.test(plot)) fail("No italic titles", "ClaimResultsPlot.tsx uses italics");
if (!/<tbody aria-hidden>/.test(plot)) fail("Axis below the rule", "the synthesis plot's scale is no longer in its own body under the bottom rule");
const css = code("app/globals.css");
if (!/\.plot-media \.media-scroll \{ overflow: visible; \}/.test(css)) fail("No scrolling in Weighted Evidence", "globals.css lost `.plot-media .media-scroll { overflow: visible; }`");
if (!/\.prose-node \.cite \{[^}]*color: inherit;/s.test(css)) fail("Superscript colour", "the .cite superscript markers are no longer the colour of the text around them");
if (!/\.media-overlay \{[^}]*background: var\(--color-paper\)/s.test(css)) fail("Solid full screen", ".media-overlay background is not var(--color-paper)");
if (!/layout"\) \?\? "none"/.test(code("components/NodeArticle.tsx"))) fail("One column", "NodeArticle.tsx no longer defaults to one column");
const linked = code("components/LinkedNodes.tsx");
if (!/className="group-label/.test(linked) || /lucide-react/.test(linked)) fail("Linked nodes", "the rail groups linked nodes by relation under muted labels, with no mark on each line (design A)");
if (!/<Network\b/.test(code("components/Footer.tsx"))) fail("Footer icon", "Footer.tsx lost the icon before Discourse graph");
if (/What is a discourse graph\?/.test(code("components/Footer.tsx"))) fail("Footer", 'the footer link is called "About"');
const explorer = code("components/NodesExplorer.tsx");
if (!/w-px whitespace-nowrap p-3 text-center">Links/.test(explorer)) fail("Table columns", "the node list's narrow columns no longer fit their contents, or the Links column is not centred");
if (!/function centreNumberColumns/.test(code("components/media-tools.ts"))) fail("Table columns", "media-tools.ts no longer centres columns of small numbers");
if (!/numericCols/.test(code("components/EvidenceQualityTable.tsx"))) fail("Table columns", "the Quality table no longer centres columns of small numbers");
const quality = code("app/quality/page.tsx");
if (!/>Quality<\/h1>/.test(quality)) fail("Quality page", 'the Quality page title is "Quality"');
if (!/aria-label="Key to the concern marks"/.test(code("components/EvidenceQualityTable.tsx"))) fail("Quality page", "the concern key is no longer a vertical list beside the table");
const css2 = code("app/globals.css");
if (!/\.group-label \{[^}]*font-variant-caps: normal/s.test(css2) || !/\.group-label \{[^}]*color: var\(--color-muted-ink\)/s.test(css2) || !/\.group-label \{[^}]*font-size: var\(--text-xs\)/s.test(css2))
  fail("Group labels", "group labels are sentence case in a muted colour, no small caps, at the ID chip's size (--text-xs)");
if (!/className="group-label/.test(plot)) fail("Group labels", "the synthesis plot's group headings no longer use .group-label");
if (!/plot-title-bar/.test(code("components/PlotMedia.tsx"))) fail("Plot titles", "the plot title no longer sits in the toolbar row above the top rule");
if (!/table:not\(\.plot-table\) thead th \{[^}]*border-top: 1px solid var\(--apa-rule\)/s.test(css2)) fail("APA tables", "body tables lost their APA rules (thin subtle rules above and under the header and under the last row, no cell borders)");
const mdLib = code("lib/markdown.ts");
if (!/MISSING_SHOT_SVG/.test(mdLib) || /none\("screenshot"\)/.test(mdLib)) fail("Missing screenshot", 'a node with no screenshot shows the drawn "missing screenshot" placeholder');
if (!/EVD: \[\[\/\^Source\$\/i, "Paper Showing"\]\]/.test(mdLib)) fail("Section names", 'an EVD page\'s "Source" section reads "Paper Showing"');
if (!/CLM: \[\[\/\^Refutes Question\\\(s\\\)\$\/i, "Answers Questions"\]\]/.test(mdLib)) fail("Section names", 'a claim page\'s "Refutes Question(s)" section reads "Answers Questions"');
if (!/1px solid var\(--apa-rule\)/.test(css2) || /1\.5px solid var\(--color-ink\)/.test(css2)) fail("APA tables", "every table rule is thin and in the same subtle colour (--apa-rule)");
if (!/function collapseLongTable/.test(code("components/media-tools.ts"))) fail("Long tables", "body tables over 8 rows show the first 8 until opened");
if (/\.toLowerCase\(\);\s*$/m.test(plot.split("const title")[1]?.split("\n")[0] ?? "")) fail("Plot titles", "plot titles keep names and abbreviations capitalised (Cohen's kappa, F1 score)");
if (!/policy === "EVD" \|\| policy === "CVT"\)\s*\n\s*md = md\.replace\(\/\^\(## Source/.test(mdLib)) fail("Paper tiles", "a caveat page's Source papers show as tiles too");
if (/one row per finding/.test(plot)) fail("Plot titles", 'an ungrouped synthesis plot\'s title names only the metric (no ", one row per finding")');
if (!/@media \(hover: hover\) \{\s*\.media-fig > \.media-toolbar > :not\(\.plot-title-bar\) \{ opacity: 0/.test(css2))
  fail("Hover-only icons", "Copy, Download and Full screen show only on hover or keyboard focus, on every table, plot and screenshot");
if (!/gap-x-30/.test(code("components/NodeLayout.tsx"))) fail("Sidebar gap", "the gap between the reading column and the sidebar is 7.5rem (gap-x-30)");
if (!/removeAttribute\("title"\)/.test(code("components/media-tools.ts"))) fail("No link previews", "node links show no hover preview (media-tools.ts strips their title)");
const home = code("components/home/HomeCharts.tsx");
if (!/[Tt]reemap/.test(home) || existsSync(join(ROOT, "components/home/SourceYearsChart.tsx"))) fail("Homepage", "the homepage shows the node-count treemap and no sources-by-year chart");
for (const [vault, shown] of [["Papers Making This Claim", "Papers Claiming"], ["Asking (?:this )?Question", "Papers Asking"], ["Supports Question", "Support Questions"], ["Answers Question", "Answers Questions"], ["Supports Claim", "Supports Claims"], ["Refutes Claim", "Refute Claims"]])
  if (!mdLib.includes(`"${shown}"]`)) fail("Section names", `the site shows "${shown}"`);
if (!/function paperTiles/.test(mdLib) || (mdLib.match(/paperTiles\(body\)/g) || []).length < 2)
  fail("Paper tiles", "Papers Claiming, Papers Asking and Paper Showing show one tile per paper (design B)");
if (!/md = superscriptCitations\(/.test(mdLib)) fail("Superscript citations", "lib/markdown.ts no longer turns bracketed citations into superscript markers");
if (!/Papers \(\?:Making This Claim/.test(mdLib)) fail("Paper tiles", "lib/markdown.ts no longer takes the Papers Claiming links out of their Info box");
if (!/details\.media-menu\[open\]/.test(code("components/media-tools.ts"))) fail("One menu at a time", "media-tools.ts no longer closes other open format menus");
const siteFiles = ["components", "app", "lib"].flatMap((d) =>
  readdirSync(join(ROOT, d), { recursive: true }).filter((f) => /\.(tsx?|css)$/.test(f)).map((f) => join(d, f))
);
if (/h4\.list-group \{[^}]*font-style: italic/s.test(css)) fail("No italic titles", "group headings (h4.list-group) are italic");
for (const f of siteFiles) {
  const t = read(f);
  if (/<(h[1-6]|caption)\b[^>]*className="[^"]*\bitalic\b/.test(t) || /scope="colgroup"[^>]*\bitalic\b/.test(t))
    fail("No italic titles", `${f} sets a heading, caption or group heading in italics`);
  if (/Underline links/.test(t) && !/no "Underline links"/i.test(t)) fail("Subtle links", `${f} brings back the "Underline links" option`);
  if (/>\s*Clear filters\s*</.test(t)) fail("No Clear filters", `${f} brings back the Clear filters button`);
}

if (errors.length) {
  console.error(`Design rules: ${errors.length} problem(s)\n` + errors.map((e) => `  - ${e}`).join("\n"));
  process.exit(1);
}
console.log(`Design rules: all checks pass (${srcs.length} sources, ${pages.length} vault pages, ${graph.nodes.length} nodes).`);
