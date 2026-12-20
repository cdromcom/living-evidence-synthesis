#!/usr/bin/env node
// One-time parser: reads the Obsidian vault and produces lib/graph-data.generated.json
// Run with: node scripts/build-graph.mjs

import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";

// A trailing page citation on an evidence title, e.g. " (Table 2, p. 4)" (JP, 2026-12-14: superfluous and inconsistent).
const EVD_PAGE_CITE = /\s*\((?:Table|Figure|Fig\.)[^()]*,\s*pp?\.\s*[\d\u2013-]+\)$/;
const VAULT = path.join(process.cwd(), "vault");
const OUT = path.join(process.cwd(), "lib", "graph-data.generated.json");
const ID_MAP = path.join(process.cwd(), "lib", "node-ids.json");

/**
 * Optional alt-text map: vault/_alt/alt-text.json = { "<image filename>": "<alt string>" }.
 * Filled later (e.g. by a vision model); absent or partial is fine. Images
 * without an entry get a generated alt from the nearest quote or table/figure
 * label in the page, never the filename. See altFor() below.
 */
const ALT_MAP = (function loadAltMap() {
  const f = path.join(VAULT, "_alt", "alt-text.json");
  if (!fs.existsSync(f)) return {};
  try {
    const m = JSON.parse(fs.readFileSync(f, "utf8"));
    return m && typeof m === "object" ? m : {};
  } catch (e) {
    console.warn(`Ignoring unreadable ${f}: ${e.message}`);
    return {};
  }
})();

/** Markdown-image-safe alt text: one line, no brackets or parentheses. */
function cleanAlt(s) {
  return s.replace(/\s+/g, " ").replace(/[\[\]()]/g, "").replace(/!/g, "").trim();
}

/**
 * Alt text for an embed: the map entry if there is one, otherwise a description
 * built from the text just before the image in the page (its nearest quote,
 * with any Table/Figure label and the page number found there or in the crop's
 * filename pattern `-p<page>`). Never returns the filename.
 */
function altFor(name, before) {
  const mapped = ALT_MAP[name];
  if (typeof mapped === "string" && mapped.trim()) return cleanAlt(mapped);
  const window = before.slice(-900).replace(/^(?:\s*>\s?)+/gm, "");
  // nearest preceding quote: "..." (Author, Year, p. N)
  const quotes = [...window.matchAll(/["\u201c]([^"\u201d]{20,}?)["\u201d]\s*\(([^()]*?)(?:,\s*)?(?:pp?\.\s*([\w\u2013-]+))?\)/g)];
  const q = quotes.length ? quotes[quotes.length - 1] : null;
  const labels = [...window.matchAll(/\b(Table|Figure|Fig\.?|Box|Appendix)\s*([A-Z]?\d+[A-Za-z]?)/g)];
  const label = labels.length ? `${labels[labels.length - 1][1].replace(/^Fig\.?$/, "Figure")} ${labels[labels.length - 1][2]}` : null;
  const pageFromName = name.match(/-p(\d+)(?:[-_.]|$)/i);
  const page = (q && q[3]) || (pageFromName ? pageFromName[1] : null);
  const kind = /table/i.test(name) ? "Table" : /fig/i.test(name) ? "Figure" : null;
  const what = label || kind || "Screenshot";
  const pageText = page ? `, p. ${page}` : "";
  if (q) {
    const words = q[1].split(/\s+/).slice(0, 14).join(" ");
    return cleanAlt(`${what} from the source paper${pageText}, next to the quote: ${words}\u2026`);
  }
  return cleanAlt(`${what} from the source paper${pageText}`);
}

const TYPE_CONFIG = [
  { type: "QUE", dir: "sysrev/dgraph/questions", expected: 27 },
  { type: "CLM", dir: "sysrev/dgraph/claims", expected: 31 },
  { type: "EVD", dir: "sysrev/dgraph/evidence", expected: 77 },
  { type: "CVT", dir: "sysrev/dgraph/caveats", expected: 49 },
  { type: "SRC", dir: "sysrev/dgraph/source", expected: 27 }, // spec said 28; actual vault has 27 .md files
];

/**
 * Every figure/table crop that actually exists in the vault, indexed by bare
 * filename the way Obsidian resolves embeds. Used to tell a real image from an
 * embed whose file was never committed.
 */
const AVAILABLE_IMAGES = (function indexImages(dir, out = new Set()) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) indexImages(p, out);
    else if (/\.(png|jpe?g|gif|webp|svg)$/i.test(entry.name)) out.add(entry.name);
  }
  return out;
})(VAULT);

function listMdFiles(dir) {
  return fs
    .readdirSync(dir, { withFileTypes: true })
    .filter((e) => e.isFile() && e.name.toLowerCase().endsWith(".md"))
    .map((e) => e.name)
    .sort((a, b) => a.localeCompare(b));
}

function humanize(v) {
  if (!v) return v;
  return String(v)
    .replace(/[-_]/g, " ")
    .replace(/([a-z])([A-Z])/g, "$1 $2")
    .replace(/^./, (c) => c.toUpperCase());
}

// Two statuses a reader can tell apart (JP, 2026-12-20): "AI draft" until a person has checked the
// page, then "Human validated". The vault's draft and "test, not validated" both mean AI draft.
function mapCurationStatus(nodeFormality, fallbackStatus) {
  if (nodeFormality === "ReadyForInternal" || /^(reviewed|validated|human[- ]validated)$/i.test(String(fallbackStatus ?? ""))) return "Human validated";
  return "AI draft";
}

// ---- Pass 1: load all files, assign IDs, build filename -> id lookup ----

/**
 * Node IDs are permanent, not positional.
 *
 * They were originally the file's alphabetical index within its folder, which
 * meant renaming or inserting one file silently renumbered every node after it
 * — and a node's ID is its public URL (`/nodes/EVD-030`), the key each
 * accuracy review is stored under in Supabase (`node_reviews.node_id`), and
 * what `app/narratives/page.tsx` and `lib/promptTactics.ts` hard-code. A
 * renumber would therefore reattach existing review verdicts to whichever node
 * inherited the number.
 *
 * `lib/node-ids.json` pins each filename to the ID it already has. A file in
 * the map keeps its ID wherever it sorts; a new file takes the next unused
 * number for its type; a mapped file that has disappeared is reported (its
 * number is retired rather than reused, so a rename must be recorded here
 * rather than left to re-derive). The map is committed alongside the vault.
 */
const idMap = fs.existsSync(ID_MAP) ? JSON.parse(fs.readFileSync(ID_MAP, "utf8")) : {};
const assignedIds = new Set(Object.values(idMap));
const newlyAssigned = [];

function idFor(type, filenameNoExt) {
  const key = `${type}/${filenameNoExt}`;
  if (idMap[key]) return idMap[key];
  let n = 1;
  let candidate = `${type}-${String(n).padStart(3, "0")}`;
  while (assignedIds.has(candidate)) {
    n += 1;
    candidate = `${type}-${String(n).padStart(3, "0")}`;
  }
  idMap[key] = candidate;
  assignedIds.add(candidate);
  newlyAssigned.push(`${candidate}  ${filenameNoExt}`);
  return candidate;
}

const seenKeys = new Set();
const rawNodes = []; // { id, type, filename (no ext), frontmatter, body }
const titleToId = new Map(); // normalized filename -> id
const realNameById = new Map(); // id -> "PREFIX - real title", for nodes whose filename had to drop characters
// Every node's file name without the extension (for example "EVD - Full text scored worse than abstracts…"): the display name of a link that has no alias.
const fileNameById = new Map();
// id -> the node's `summary` property, shown as a tooltip on links to the node
const summaryById = new Map();
// SRC pages whose file name starts with "archive" are older versions kept for reference: they are not nodes, and a link to one resolves to the current page of the same citekey
const archivedSrc = [];

for (const cfg of TYPE_CONFIG) {
  const dir = path.join(VAULT, cfg.dir);
  const files = listMdFiles(dir);
  files.forEach((fname) => {
    const filePath = path.join(dir, fname);
    const raw = fs.readFileSync(filePath, "utf8");
    const { data, content } = matter(raw);
    const filenameNoExt = fname.replace(/\.md$/i, "");
    if (cfg.type === "SRC" && /^archive/i.test(filenameNoExt)) { archivedSrc.push(filenameNoExt); return; }
    const id = idFor(cfg.type, filenameNoExt);
    seenKeys.add(`${cfg.type}/${filenameNoExt}`);
    rawNodes.push({
      id,
      type: cfg.type,
      filename: filenameNoExt,
      frontmatter: data || {},
      body: content || "",
    });
    titleToId.set(filenameNoExt.trim().toLowerCase(), id);
    fileNameById.set(id, filenameNoExt);
    if (typeof data?.summary === "string" && data.summary.trim()) summaryById.set(id, data.summary.trim());
    // Filenames can't hold characters Windows forbids (e.g. a question's "?"),
    // so such nodes keep their real title in frontmatter `title`. Also accept
    // wikilinks written with that real title.
    if (typeof data?.title === "string" && data.title.trim()) {
      const realName = `${cfg.type} - ${data.title.trim()}`;
      titleToId.set(realName.toLowerCase(), id);
      realNameById.set(id, realName);
    }
  });
  if (files.length !== cfg.expected) {
    console.warn(
      `WARNING: ${cfg.type} (${cfg.dir}) expected ${cfg.expected} files, found ${files.length}`
    );
  }
}

// A link to an archived SRC page (for example [[source/@sarolAssessing...]] in an older node) opens the current page of the same citekey.
for (const name of archivedSrc) {
  const ck = name.replace(/^archive[-_ ]*/i, "").replace(/^@/, "");
  const cur = rawNodes.find((n) => n.type === "SRC" && (n.frontmatter?.citekey === ck || n.filename === ck));
  if (cur) titleToId.set(`@${ck}`.toLowerCase(), cur.id);
}

// Quality-signal screenshots that SRC pages link to ([[pipeline/provenance/quality-signal-screenshots/<citekey>/<file>.jpg|image]]): they become links to /quality-signals/<citekey>/<file>
// and are copied to public/quality-signals with the rest of the quality-signal screenshots.
const QS_LINKED = new Set();

function resolveWikilink(rawTarget) {
  // rawTarget is the text between [[ and ]], possibly "Target|Alias" and "Target#^anchor" / "Target#Section"
  let target = rawTarget.split("|")[0].trim();
  target = target.split("#")[0].trim();
  let id = titleToId.get(target.toLowerCase());
  // Obsidian path-qualified links ([[sysrev/dgraph/evidence/EVD - x]]): fall back to the file name.
  if (!id && target.includes("/")) id = titleToId.get(target.slice(target.lastIndexOf("/") + 1).toLowerCase());
  return id || null;
}

const WIKILINK_RE = /\[\[([^\]]+)\]\]/g;

function extractLinksFromText(text) {
  const out = [];
  let m;
  WIKILINK_RE.lastIndex = 0;
  while ((m = WIKILINK_RE.exec(text))) {
    if (m[1].trim().startsWith("!")) continue; // image embed guard (rare)
    const id = resolveWikilink(m[1]);
    if (id) out.push(id);
  }
  return out;
}

// Extracts the text of a named section (## or ### heading) up to the next heading of same-or-higher level.
function extractSection(body, headingRegexes) {
  const lines = body.split("\n");
  for (const re of headingRegexes) {
    const startIdx = lines.findIndex((l) => re.test(l.trim()));
    if (startIdx === -1) continue;
    const startLevel = (lines[startIdx].match(/^#+/) || ["#"])[0].length;
    let endIdx = lines.length;
    for (let i = startIdx + 1; i < lines.length; i++) {
      const hm = lines[i].match(/^(#+)\s/);
      if (hm && hm[1].length <= startLevel) {
        endIdx = i;
        break;
      }
    }
    return lines.slice(startIdx + 1, endIdx).join("\n");
  }
  return "";
}

// Only wikilinks that are on TOP-LEVEL list items (not nested under indentation) in a section.
function extractTopLevelListLinks(sectionText) {
  const out = [];
  for (const line of sectionText.split("\n")) {
    if (/^-\s/.test(line)) {
      out.push(...extractLinksFromText(line));
    }
  }
  return out;
}

// ---- Pass 2: build edges ----

const edgeSet = new Map(); // key `${type}:${from}:${to}` -> edge object
function addEdge(type, from, to) {
  if (!from || !to || from === to) return;
  const key = `${type}:${from}:${to}`;
  if (!edgeSet.has(key)) edgeSet.set(key, { type, from, to });
}

// pair tracker to dedupe generic `mentions` edges against any typed edge already
// connecting the same two nodes (in either direction)
const connectedPairs = new Set();
function markConnected(a, b) {
  connectedPairs.add(`${a}|${b}`);
  connectedPairs.add(`${b}|${a}`);
}
function isConnected(a, b) {
  return connectedPairs.has(`${a}|${b}`);
}

const byId = new Map(rawNodes.map((n) => [n.id, n]));
const frontMatterQuestionLinks = []; // [type, CLM id, QUE id], added after the main pass

for (const n of rawNodes) {
  if (n.type === "QUE") {
    // Claims under "## Supported By" support the question; claims under "## Refuted By" refute it
    // (JP, 2026-12-14: the build looked for "### Supporting Claims", a heading no page uses, so no claim was linked to its question).
    for (const [re, type] of [
      [/^##\s+Supported By/i, "supports"],
      [/^##\s+Refuted By/i, "refutes"],
      [/^###\s+Supporting Claims/i, "supports"],
    ]) {
      for (const clmId of extractTopLevelListLinks(extractSection(n.body, [re]))) {
        if (byId.get(clmId)?.type !== "CLM") continue;
        addEdge(type, clmId, n.id);
        markConnected(clmId, n.id);
      }
    }
  } else if (n.type === "CLM") {
    // The claim's own front matter lists its questions too. These are added after this loop, and only for pairs
    // the question pages leave out: where the two disagree on support or refute, the question page wins.
    for (const [key, type] of [["supports_QUE", "supports"], ["refutes_QUE", "refutes"]]) {
      const list = n.frontmatter[key];
      if (!Array.isArray(list)) continue;
      for (const raw of list) {
        const m = String(raw).match(/\[\[([^\]]+)\]\]/);
        const queId = m && resolveWikilink(m[1]);
        if (queId && byId.get(queId)?.type === "QUE") frontMatterQuestionLinks.push([type, n.id, queId]);
      }
    }
    for (const evdId of extractTopLevelListLinks(extractSection(n.body, [/^###\s+Refuting Evidence/i]))) {
      if (byId.get(evdId)?.type !== "EVD") continue;
      addEdge("refutes", evdId, n.id);
      markConnected(evdId, n.id);
    }
    const supportingEvidence = extractSection(n.body, [
      /^###\s+Supporting Evidence/i,
    ]);
    const groundingEvd = extractSection(n.body, [/^###\s+Grounding EVDs/i]);
    for (const evdId of [
      ...extractTopLevelListLinks(supportingEvidence),
      ...extractLinksFromText(groundingEvd),
    ]) {
      addEdge("supports", evdId, n.id);
      markConnected(evdId, n.id);
    }
  } else if (n.type === "EVD") {
    const caveats = extractSection(n.body, [/^##\s+Caveats/i]);
    for (const cvtId of extractLinksFromText(caveats)) {
      addEdge("qualifies", cvtId, n.id);
      markConnected(cvtId, n.id);
    }
    const supportsClaims = extractSection(n.body, [/^##\s+Supports Claim/i]);
    for (const clmId of extractLinksFromText(supportsClaims)) {
      addEdge("supports", n.id, clmId);
      markConnected(n.id, clmId);
    }
    for (const clmId of extractLinksFromText(extractSection(n.body, [/^##\s+Refutes Claim/i]))) {
      if (byId.get(clmId)?.type !== "CLM") continue;
      addEdge("refutes", n.id, clmId);
      markConnected(n.id, clmId);
    }
    const sourceSection = extractSection(n.body, [
      /^##\s+Source$/i,
      /^##\s+Source2$/i,
    ]);
    for (const srcId of extractLinksFromText(sourceSection)) {
      addEdge("derivedFrom", n.id, srcId);
      markConnected(n.id, srcId);
    }
  } else if (n.type === "CVT") {
    // frontmatter appliesTo array
    const appliesTo = n.frontmatter.appliesTo;
    if (Array.isArray(appliesTo)) {
      for (const raw of appliesTo) {
        const m = String(raw).match(/\[\[([^\]]+)\]\]/);
        if (m) {
          const evdId = resolveWikilink(m[1]);
          if (evdId) {
            addEdge("qualifies", n.id, evdId);
            markConnected(n.id, evdId);
          }
        }
      }
    }
    const appliesToSection = extractSection(n.body, [/^###\s+Applies To/i]);
    for (const evdId of extractLinksFromText(appliesToSection)) {
      addEdge("qualifies", n.id, evdId);
      markConnected(n.id, evdId);
    }
  }
}

// Claim-to-question links from claim front matter, only for pairs the question pages leave out.
for (const [type, clmId, queId] of frontMatterQuestionLinks) {
  if (isConnected(clmId, queId)) continue;
  addEdge(type, clmId, queId);
}
for (const [, clmId, queId] of frontMatterQuestionLinks) markConnected(clmId, queId);

// SRC: generic `mentions` edges from inline wikilinks throughout the body,
// deduped against any pair already connected by a typed edge.
for (const n of rawNodes) {
  if (n.type !== "SRC") continue;
  const seen = new Set();
  for (const targetId of extractLinksFromText(n.body)) {
    if (targetId === n.id) continue;
    if (isConnected(n.id, targetId)) continue;
    if (seen.has(targetId)) continue;
    seen.add(targetId);
    addEdge("mentions", n.id, targetId);
    markConnected(n.id, targetId);
  }
}

// ---- Pass 3: rewrite wikilinks in body markdown to internal links, strip image embeds ----

function rewriteBody(body) {
  let text = body;
  // Rewrite Obsidian image embeds ![[name.png]] to a real markdown image
  // pointing at public/vault-img/, which scripts/sync-attachments.mjs fills
  // from the vault. These used to be stripped outright, which is why every
  // figure and table crop was missing from the site while sitting in the repo
  // the whole time. Non-image embeds (there are none today) still drop out.
  text = text.replace(/!\[\[([^\]]+)\]\]/g, (whole, inner, offset, full) => {
    const name = inner.split("|")[0].trim();
    if (!/\.(png|jpe?g|gif|webp|svg)$/i.test(name)) return "";
    // A handful of embeds point at crops that were never committed. Emit a
    // labelled placeholder rather than a markdown image that would render as a
    // broken-file icon with no clue which crop is missing.
    if (!AVAILABLE_IMAGES.has(name)) {
      return `<span class="figure-missing">Figure not available: ${name}</span>`;
    }
    return `![${altFor(name, full.slice(0, offset))}](/vault-img/${encodeURIComponent(name)})`;
  });
  // rewrite [[Target|Alias]] / [[Target#^anchor]] / [[Target]]
  text = text.replace(/\[\[([^\]]+)\]\]/g, (whole, inner) => {
    const [targetRaw, aliasRaw] = inner.split("|");
    const qs = targetRaw.trim().match(/quality-signal-screenshots\/([A-Za-z0-9][A-Za-z0-9._-]*)\/([A-Za-z0-9][A-Za-z0-9._-]*\.(?:jpe?g|png))$/i);
    if (qs) {
      QS_LINKED.add(`${qs[1]}/${qs[2]}`);
      return `[${(aliasRaw || "image").trim()}](/quality-signals/${qs[1]}/${qs[2]})`;
    }
    const target = targetRaw.split("#")[0].trim();
    let id = titleToId.get(target.toLowerCase());
    if (!id && target.includes("/")) id = titleToId.get(target.slice(target.lastIndexOf("/") + 1).toLowerCase());
    // A link without an alias shows the node's name, never the folder path it was written with
    // ([[sysrev/dgraph/evidence/EVD - x]] shows "EVD - x"), whether or not the node has a separate frontmatter title.
    const bare = targetRaw.split("#")[0].split("/").pop();
    let label = (aliasRaw || (id && (realNameById.get(id) || fileNameById.get(id))) || bare).trim();
    // Evidence links drop a trailing page citation such as " (Table 2, p. 4)", as the titles do (JP, 2026-12-14).
    if (id && id.startsWith("EVD-")) label = label.replace(EVD_PAGE_CITE, "");
    if (id) {
      // A node's `summary` property (written by the pipeline) becomes the link's tooltip text.
      const tip = summaryById.get(id);
      return tip ? `[${label}](/nodes/${id} "${tip.replace(/"/g, "'").replace(/\s+/g, " ").slice(0, 320)}")` : `[${label}](/nodes/${id})`;
    }
    return label; // broken link: render as plain text
  });
  return text;
}

// ---- Pass 4: assemble final node objects ----

const PREFIX_LABEL = {
  QUE: "Question",
  CLM: "Claim",
  EVD: "Evidence",
  CVT: "Caveat",
  SRC: "Source",
};

function shortLabel(title, max = 90) {
  if (title.length <= max) return title;
  return title.slice(0, max - 1).trimEnd() + "…";
}

const nodes = rawNodes.map((n) => {
  const fm = n.frontmatter;
  // Prefer frontmatter `title` (the real title when the filename had to drop
  // Windows-invalid characters); fall back to the filename.
  let title = typeof fm.title === "string" && fm.title.trim() ? fm.title.trim() : n.filename;
  // strip leading "PREFIX - " and, for SRC, keep the @citekey form as-is
  const prefixMatch = title.match(/^(QUE|CLM|EVD|CVT)\s*-\s*/);
  if (prefixMatch) title = title.slice(prefixMatch[0].length);
  if (n.type === "EVD") {
    // strip trailing " - @citekey"
    title = title.replace(/\s*-\s*@[^-]+$/, "");
    // and a trailing page citation such as " (Table 2, p. 4)": the page lives in the quote, not the title (JP, 2026-12-14)
    title = title.replace(EVD_PAGE_CITE, "");
  }

  const curationStatus = mapCurationStatus(fm.NodeFormality, fm.status);

  const extras = {};
  if (fm.TruthValue !== undefined) extras.truthValue = fm.TruthValue;
  // Who set Weighted Evidence. Without it the 0.5 that every claim starts at is a default, not a rating,
  // and the site shows "Not rated yet" (design review fix 5, 2026-12-20).
  if (fm.TruthValueRatedBy) extras.truthValueRatedBy = String(fm.TruthValueRatedBy);
  if (fm.type !== undefined) extras.caveatType = fm.type; // author-stated | inferred
  if (fm.severity !== undefined) extras.severity = fm.severity;
  if (fm.appraisal_overall !== undefined)
    extras.appraisalOverall = fm.appraisal_overall;
  if (fm.tripod_llm_pct !== undefined) extras.tripodLlmPct = fm.tripod_llm_pct;
  if (fm.citekey !== undefined) extras.citekey = fm.citekey;
  if (fm.rating !== undefined) extras.rating = fm.rating;
  if (fm.doi !== undefined) extras.doi = fm.doi;
  if (fm.sourceUrl !== undefined) extras.sourceUrl = fm.sourceUrl;
  if (fm.critiqueStatus !== undefined) extras.critiqueStatus = fm.critiqueStatus;
  if (fm.critiqueNote !== undefined) extras.critiqueNote = fm.critiqueNote;
  if (fm.authors !== undefined) extras.authors = fm.authors;
  if (fm.authorTrackRecord !== undefined) extras.authorTrackRecord = fm.authorTrackRecord;
  if (fm.authorTrackRecordChecked !== undefined)
    extras.authorTrackRecordChecked = fm.authorTrackRecordChecked;
  if (fm.authorTrackRecordNote !== undefined) extras.authorTrackRecordNote = fm.authorTrackRecordNote;
  if (fm.pubType !== undefined) extras.pubType = fm.pubType;
  if (fm.selfCitationRate !== undefined) extras.selfCitationRate = fm.selfCitationRate;
  if (fm.selfCitationChecked !== undefined) extras.selfCitationChecked = fm.selfCitationChecked;
  if (fm.doajListed !== undefined) extras.doajListed = fm.doajListed;
  if (fm.citationCount !== undefined) extras.citationCount = fm.citationCount;
  if (fm.citationCountSource !== undefined) extras.citationCountSource = fm.citationCountSource;
  if (fm.predatoryPublisherFlag !== undefined)
    extras.predatoryPublisherFlag = fm.predatoryPublisherFlag;
  if (fm.predatoryPublisherNote !== undefined)
    extras.predatoryPublisherNote = fm.predatoryPublisherNote;
  if (fm.pubpeerCommentCount !== undefined) extras.pubpeerCommentCount = fm.pubpeerCommentCount;
  if (fm.pubpeerUrl !== undefined) extras.pubpeerUrl = fm.pubpeerUrl;
  if (fm.crossNodeChecked !== undefined) extras.crossNodeChecked = fm.crossNodeChecked;
  if (fm.crossNodeCorroborated !== undefined) extras.crossNodeCorroborated = fm.crossNodeCorroborated;
  if (fm.nameConsistency !== undefined) extras.nameConsistency = fm.nameConsistency;
  if (fm.nameConsistencyNote !== undefined) extras.nameConsistencyNote = fm.nameConsistencyNote;
  if (fm.apaTitle !== undefined) extras.apaTitle = fm.apaTitle;
  if (fm.apaContainer !== undefined) extras.apaContainer = fm.apaContainer;
  if (fm.apaYear !== undefined) extras.apaYear = fm.apaYear;
  if (fm.apaVolume !== undefined) extras.apaVolume = fm.apaVolume;
  if (fm.apaIssue !== undefined) extras.apaIssue = fm.apaIssue;
  if (fm.apaPages !== undefined) extras.apaPages = fm.apaPages;
  if (fm.apaArticleNumber !== undefined) extras.apaArticleNumber = fm.apaArticleNumber;
  if (fm.apaLandingUrl !== undefined) extras.apaLandingUrl = fm.apaLandingUrl;
  if (fm.apaAuthors !== undefined) extras.apaAuthors = fm.apaAuthors;
  if (fm.peerReviewStatus !== undefined) extras.peerReviewStatus = fm.peerReviewStatus;
  if (fm.peerReviewNote !== undefined) extras.peerReviewNote = fm.peerReviewNote;

  return {
    id: n.id,
    type: n.type,
    typeLabel: PREFIX_LABEL[n.type],
    title,
    filename: n.filename,
    shortLabel: shortLabel(title),
    curationStatus,
    tags: Array.isArray(fm.tags) ? fm.tags.filter(Boolean) : [],
    created: fm.created || null,
    updated: fm.updated || null,
    extras,
    bodyMarkdown: rewriteBody(n.body).trim(),
  };
});

const edges = Array.from(edgeSet.values());

// The same node listed twice in one section (two local questions merged into one QUE page; CLM-096
// showed "Refutes Question(s)" twice, JP 2026-12-20). The site drops the repeat; name the pages so the
// pipeline (write_nodes.py, uniq_links) can be checked.
{
  let dupPages = 0;
  for (const n of nodes) {
    let seen = new Set();
    let dup = 0;
    for (const line of n.bodyMarkdown.split("\n")) {
      if (/^#{1,6}\s/.test(line)) { seen = new Set(); continue; }
      const m = /^\s*- \[[^\]\n]*\]\(\/nodes\/((?:QUE|CLM|EVD|CVT|SRC)-\d+)/.exec(line);
      if (!m) continue;
      if (seen.has(m[1])) dup++;
      seen.add(m[1]);
    }
    if (dup) dupPages++;
  }
  if (dupPages) console.warn(`WARNING: ${dupPages} page(s) list the same node twice in one section; the site shows it once.`);
}

// ---- Sanity checks ----

const counts = {};
for (const n of nodes) counts[n.type] = (counts[n.type] || 0) + 1;
console.log("Node counts:", counts);
console.log("Total nodes:", nodes.length, "Total edges:", edges.length);

const edgeTypeCounts = {};
for (const e of edges) edgeTypeCounts[e.type] = (edgeTypeCounts[e.type] || 0) + 1;
console.log("Edge type counts:", edgeTypeCounts);

// EvidencePatterns were archived on 2026-11-25; cross-paper claims are CLMs that list several key papers.

// ---- ID map bookkeeping ----

if (newlyAssigned.length) {
  console.log(`Assigned ${newlyAssigned.length} new node ID(s):`);
  for (const line of newlyAssigned) console.log(`  ${line}`);
}
const vanished = Object.keys(idMap).filter((k) => !seenKeys.has(k));
if (vanished.length) {
  console.warn(
    `WARNING: ${vanished.length} ID(s) in node-ids.json have no file (renamed or deleted). ` +
      `Their numbers stay retired so existing links and reviews never point at a different node. ` +
      `If a file was renamed, move its entry to the new name by hand:`
  );
  for (const k of vanished) console.warn(`  ${idMap[k]}  ${k}`);
}

fs.mkdirSync(path.dirname(OUT), { recursive: true });
// Hand-written pages that cite node IDs go stale when a paper is extracted again and its nodes
// get new IDs (design review fix 1, 2026-12-20). Name every cited ID that is no longer a node;
// the site opens a "retired node" page for it, but the text around it may no longer be true.
{
  const current = new Set(nodes.map((n) => n.id));
  for (const rel of ["app/narratives/page.tsx", "lib/promptTactics.ts"]) {
    const f = path.join(process.cwd(), rel);
    if (!fs.existsSync(f)) continue;
    const cited = [...new Set(fs.readFileSync(f, "utf8").match(/\b(?:QUE|CLM|EVD|CVT|SRC)-\d{3}\b/g) ?? [])];
    const gone = cited.filter((id) => !current.has(id));
    if (gone.length) console.warn(`WARNING: ${rel} cites ${gone.length} of ${cited.length} node IDs that are retired: ${gone.join(", ")}`);
  }
}

// The review covers studies published from 2023 on (JP, 2026-12-20; REVIEW_START_YEAR in
// lib/data-shared.ts). A source from an earlier year must not reach the site, so the build stops
// and names it rather than publishing it: move the SRC page and every node drawn only from it to
// vault/sysrev/dgraph/archive/pre-2023/ (see DESIGN-LOG.md, 2026-12-20, for the first such move).
const REVIEW_START_YEAR = 2023;
const preStart = nodes.filter((n) => n.type === "SRC" && /^\d{4}/.test(String(n.extras.apaYear ?? "")) && parseInt(String(n.extras.apaYear), 10) < REVIEW_START_YEAR);
// A source with no year drops out of the home page's year chart, so its count disagrees with the other
// charts (SRC-058 said "Not reported", JP, 2026-12-20). Name it so someone fills in apaYear.
const undatedSrc = nodes.filter((n) => n.type === "SRC" && !/^\d{4}/.test(String(n.extras.apaYear ?? "")));
for (const n of undatedSrc) console.warn(`WARNING: ${n.id} has no publication year (apaYear: ${JSON.stringify(n.extras.apaYear ?? null)}); set it in ${n.filename}`);
if (preStart.length && !process.env.ALLOW_PRE_2023) {
  console.error(`ERROR: ${preStart.length} source(s) published before ${REVIEW_START_YEAR}, outside the review:`);
  for (const n of preStart) console.error(`  ${n.id}  ${n.extras.apaYear}  ${n.filename}`);
  console.error("Move them, and the EVD, CVT, CLM and QUE pages drawn only from them, to vault/sysrev/dgraph/archive/pre-2023/. Nothing was written.");
  process.exit(1);
}

fs.writeFileSync(OUT, JSON.stringify({ nodes, edges }, null, 2));
const sortedMap = Object.fromEntries(Object.entries(idMap).sort(([a], [b]) => a.localeCompare(b)));
fs.writeFileSync(ID_MAP, JSON.stringify(sortedMap, null, 2) + "\n");
console.log(`Wrote ${OUT}`);
console.log(`Wrote ${ID_MAP} (${Object.keys(idMap).length} pinned IDs)`);

// Quality signal row names: one file in the vault is the source of truth (JP, 2026-11-25).
// Copy it for the app; lib/qualityLabels.ts reads the copy.
const LABELS_SRC = path.join(VAULT, "pipeline", "templates", "quality-signal-labels.json");
if (fs.existsSync(LABELS_SRC)) {
  fs.writeFileSync(path.join(process.cwd(), "lib", "quality-labels.generated.json"), fs.readFileSync(LABELS_SRC, "utf8"));
  console.log("Copied quality-signal-labels.json to lib/quality-labels.generated.json");
}

// Quality signal detail (the side panel behind each row of the Quality signals
// table). The vault JSON is produced by the provenance pipeline; the app only
// needs a subset of it, plus the screenshots it points at. When the JSON or a
// screenshot is missing the build still succeeds and the panel shows no detail.
{
  const PROV_DIR = path.join(VAULT, "pipeline", "provenance");
  const DETAIL_SRC = path.join(PROV_DIR, "provenance-quality-signals.json");
  const DETAIL_OUT = path.join(process.cwd(), "lib", "quality-signal-detail.generated.json");
  const SHOT_SRC = path.join(PROV_DIR, "quality-signal-screenshots");
  const SHOT_OUT = path.join(process.cwd(), "public", "quality-signals");
  const SAFE = /^[A-Za-z0-9][A-Za-z0-9._-]*$/;
  const str = (v) => (typeof v === "string" ? v : "");

  let source = null;
  if (fs.existsSync(DETAIL_SRC)) {
    try {
      source = JSON.parse(fs.readFileSync(DETAIL_SRC, "utf8"));
    } catch (err) {
      console.warn(`WARNING: could not read ${DETAIL_SRC} (${err.message}); quality signal detail left empty.`);
    }
  }

  const papers = {};
  let shotsCopied = 0;
  let shotsMissing = 0;
  // Only papers that are a source in the graph: a paper moved to the archive (for example a pre-2023 source) keeps its provenance in the vault but not on the site (2026-12-20).
  const srcCitekeys = new Set(nodes.filter((n) => n.type === "SRC").map((n) => n.extras.citekey));
  for (const [key, p] of Object.entries(source?.papers ?? {})) {
    if (!SAFE.test(key) || !p || typeof p !== "object") continue;
    if (!srcCitekeys.has(key)) continue;
    const signals = {};
    for (const [sid, s] of Object.entries(p.signals ?? {})) {
      if (!s || typeof s !== "object") continue;
      signals[sid] = {
        id: sid,
        label: str(s.label),
        final: str(s.final),
        agreement: str(s.agreement),
        summary: str(s.summary),
        ratings: (s.ratings ?? []).map((r) => {
          let screenshot = null;
          const rel = str(r.screenshot);
          const [dir, file, ...extra] = rel.split("/");
          if (rel && !extra.length && dir === key && SAFE.test(file ?? "")) {
            const from = path.join(SHOT_SRC, dir, file);
            if (fs.existsSync(from)) {
              fs.mkdirSync(path.join(SHOT_OUT, dir), { recursive: true });
              fs.copyFileSync(from, path.join(SHOT_OUT, dir, file));
              screenshot = rel;
              shotsCopied++;
            } else {
              shotsMissing++;
            }
          }
          return {
            rater: str(r.rater),
            rating: str(r.rating),
            quote: str(r.quote),
            locator: str(r.locator),
            pdf_page: r.pdf_page ?? null,
            printed_page: r.printed_page == null ? null : String(r.printed_page),
            screenshot,
          };
        }),
        checks: (s.checks ?? []).map((c) => ({
          verifier: str(c.verifier),
          score: typeof c.score === "number" ? c.score : null,
          note: str(c.note),
        })),
        tool_checks: (s.tool_checks ?? []).filter((t) => typeof t === "string"),
        // TRIPOD-LLM items only: how the earlier, hand-curated table rated the same item.
        ...(typeof s.vault_value === "string" ? { vault_value: s.vault_value } : {}),
        ...(typeof s.matches_vault === "boolean" ? { matches_vault: s.matches_vault } : {}),
      };
    }
    papers[key] = {
      citekey: key,
      checked_utc: str(p.checked_utc),
      provenance: (p.provenance ?? []).map((t) => ({
        id: str(t.id),
        label: str(t.label),
        tool: str(t.tool),
        status: str(t.status),
        result: str(t.result),
        detail: str(t.detail),
        url: /^https?:\/\//.test(str(t.url)) ? t.url : "",
        checked_utc: str(t.checked_utc),
      })),
      signals,
      ...(p.tripod && typeof p.tripod === "object"
        ? {
            tripod: {
              fully: Number(p.tripod.fully) || 0,
              partial: Number(p.tripod.partial) || 0,
              "not-reported": Number(p.tripod["not-reported"]) || 0,
              "not-applicable": Number(p.tripod["not-applicable"]) || 0,
              applicable: Number(p.tripod.applicable) || 0,
              pct: Number(p.tripod.pct) || 0,
              level: str(p.tripod.level),
            },
          }
        : {}),
    };
  }

  // Screenshots that SRC pages link to, whether or not the JSON points at them.
  for (const rel of QS_LINKED) {
    const [dir, file] = rel.split("/");
    const from = path.join(SHOT_SRC, dir, file);
    if (fs.existsSync(from)) {
      fs.mkdirSync(path.join(SHOT_OUT, dir), { recursive: true });
      fs.copyFileSync(from, path.join(SHOT_OUT, dir, file));
      shotsCopied++;
    } else {
      shotsMissing++;
      console.warn(`WARNING: SRC page links to a missing quality-signal screenshot: ${rel}`);
    }
  }

  // Without the vault JSON, keep whatever lib file is already there (it is
  // committed, like graph-data.generated.json) and only create an empty one
  // when none exists, so the import in lib/qualitySignalDetail.ts always resolves.
  if (source || !fs.existsSync(DETAIL_OUT)) {
    fs.writeFileSync(DETAIL_OUT, JSON.stringify({ schema: 1, papers }, null, 1) + "\n");
    console.log(
      `Wrote lib/quality-signal-detail.generated.json (${Object.keys(papers).length} paper(s), ` +
        `${shotsCopied} screenshot(s) copied to public/quality-signals, ${shotsMissing} missing)`
    );
  }
}
