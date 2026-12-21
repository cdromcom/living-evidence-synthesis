import { marked } from "marked";
import EVD_QUOTE_BLOCKS_JSON from "./evd-quote-blocks.json";
import { ROW_LABEL_TO_ID } from "./qualityLabels";
import katex from "katex";
import { sanitizeRenderedHtml } from "./sanitize";
import { quietNodeLabels } from "./dgLabel";
import { superscriptCitations } from "./citations";
import { getNodeById } from "./data";
export { superscriptCitations };
import { openSync, readSync, closeSync } from "node:fs";
import { join } from "node:path";

const EVD_QUOTE_BLOCKS: Record<string, string> = EVD_QUOTE_BLOCKS_JSON;

/** Pixel size of a synced PNG in public/vault-img (read from its header), so the img can reserve its space. */
function pngSize(filename: string): { width: number; height: number } | null {
  try {
    const fd = openSync(join(process.cwd(), "public", "vault-img", filename), "r");
    const buf = Buffer.alloc(24);
    readSync(fd, buf, 0, 24, 0);
    closeSync(fd);
    if (buf.toString("ascii", 1, 4) !== "PNG") return null;
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  } catch {
    return null;
  }
}

marked.setOptions({ gfm: true, breaks: false });

const CALLOUT_LABELS: Record<string, string> = {
  info: "Info",
  success: "Success",
  tip: "Tip",
  note: "Note",
  warning: "Warning",
  danger: "Danger",
  question: "Question",
  quote: "Quote",
  abstract: "Summary",
  example: "Example",
  grounding: "Grounding screenshot",
};

/**
 * Obsidian renders each callout type with a Lucide icon baked into its own
 * app chrome; that icon simply doesn't exist on the web (no equivalent
 * asset ships here), so callouts rendered flat text-only, title but no
 * glyph. These are small inline SVGs standing in for the missing icons,
 * one shape per type, colored via `currentColor` so each inherits its
 * callout's own `--callout-accent` (set in globals.css) automatically.
 */
const CALLOUT_ICONS: Record<string, string> = {
  info: '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/><circle cx="12" cy="8" r="0.75" fill="currentColor" stroke="none"/>',
  success: '<circle cx="12" cy="12" r="8.5"/><path d="M8 12.3l2.6 2.6L16.5 9"/>',
  tip: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5.9 1 .9 1.6v.5h5.2v-.5c0-.6.3-1.1.9-1.6A6 6 0 0 0 12 3Z"/>',
  note: '<path d="M5 4.5h11l3 3V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5.5a1 1 0 0 1 1-1Z"/><path d="M8 10h8M8 14h5"/>',
  warning: '<path d="M12 3.5 21 19.5H3Z"/><path d="M12 10v4.5"/><circle cx="12" cy="17.3" r="0.75" fill="currentColor" stroke="none"/>',
  danger: '<circle cx="12" cy="12" r="8.5"/><path d="M9 9l6 6M15 9l-6 6"/>',
  question: '<circle cx="12" cy="12" r="8.5"/><path d="M9.5 9.3c0-1.5 1.1-2.6 2.5-2.6s2.5 1 2.5 2.3c0 1.6-2.5 1.9-2.5 3.8"/><circle cx="12" cy="17" r="0.75" fill="currentColor" stroke="none"/>',
  quote: '<path d="M7 8.5c-1.7 0-3 1.3-3 3v1c0 1.7 1.3 3 3 3M7 8.5v7M17 8.5c-1.7 0-3 1.3-3 3v1c0 1.7 1.3 3 3 3M17 8.5v7"/>',
  abstract: '<path d="M6 4.5h9l3 3V19a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V5.5a1 1 0 0 1 1-1Z"/><path d="M8.5 9.5h7M8.5 13h7M8.5 16.5h4"/>',
  example: '<rect x="4" y="5.5" width="16" height="12" rx="1.5"/><path d="M4 9h16M9 9v8.5"/>',
  // a camera: the box opens a screenshot of the paper (JP, 2026-12-13)
  grounding: '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
};

function calloutIconSvg(type: string): string {
  const path = CALLOUT_ICONS[type] || CALLOUT_ICONS.note;
  return `<svg class="callout-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${path}</svg>`;
}

/**
 * The Critical-Appraisal and TRIPOD-LLM tables use emoji (🟢🟡🔴 and
 * ✅⚠️❌➖) as a 4-level good→bad status scale. Full-saturation rainbow
 * emoji read as loud/inconsistent next to the rest of the page's restrained
 * palette, and rely on hue alone (a real accessibility problem for
 * red/green color-blindness, ~8% of men). Swapped for one shared,
 * single-hue icon family (shape encodes the level, not color): solid dot =
 * good, half dot = partial/concern, ring = bad, dash = not applicable.
 * Applies to both emoji sets identically since they're the same underlying
 * 4-level scale under different glyphs, except inside the Quality
 * appraisal table, which is a risk-of-bias scale and so fills the circle
 * with the *risk*, not the compliance (see APPRAISAL_ICON_MAP).
 */
const STATUS_ICON_MAP: Record<string, { shape: string; level: string }> = {
  "🟢": { shape: "solid", level: "good" },
  "✅": { shape: "solid", level: "good" },
  "🟡": { shape: "half", level: "partial" },
  "⚠️": { shape: "half", level: "partial" },
  "🔴": { shape: "ring", level: "bad" },
  "❌": { shape: "ring", level: "bad" },
  "➖": { shape: "dash", level: "na" },
};

/**
 * Quality appraisal ratings are risk judgments, so the fill tracks risk:
 * empty ring = low risk, half dot = some risk, solid dot = high risk.
 * Also accepts the literal ●/◐/○ glyphs some source pages store directly,
 * read by shape (● = high risk).
 */
const APPRAISAL_ICON_MAP: Record<string, { shape: string; level: string }> = {
  "🟢": { shape: "ring", level: "low-risk" },
  "○": { shape: "ring", level: "low-risk" },
  "🟡": { shape: "half", level: "some-risk" },
  "◐": { shape: "half", level: "some-risk" },
  "🔴": { shape: "solid", level: "high-risk" },
  "●": { shape: "solid", level: "high-risk" },
  "➖": { shape: "dash", level: "na" },
};

const STATUS_SHAPE_SVG: Record<string, string> = {
  solid: '<circle cx="12" cy="12" r="7.5" fill="currentColor" stroke="none"/>',
  half: '<circle cx="12" cy="12" r="7.5" fill="none"/><path d="M12 4.5a7.5 7.5 0 0 1 0 15Z" fill="currentColor" stroke="none"/>',
  ring: '<circle cx="12" cy="12" r="7.5" fill="none"/>',
  dash: '<path d="M7 12h10"/>',
};

const STATUS_LEVEL_LABELS: Record<string, string> = {
  good: "Reported / low risk",
  partial: "Partial / some concerns",
  bad: "Not reported / high risk",
  na: "Not applicable",
  "low-risk": "Low risk",
  "some-risk": "Some risk",
  "high-risk": "High risk",
};

function statusIconSvg(shape: string, level: string): string {
  return (
    `<svg class="status-icon status-icon-${level}" width="19" height="19" viewBox="0 0 24 24" ` +
    `stroke="currentColor" stroke-width="2" aria-hidden="true">${STATUS_SHAPE_SVG[shape]}</svg>`
  );
}

/**
 * Replace a bare status emoji sitting alone in a table cell with the muted
 * icon. Only matches a cell whose *entire* trimmed content is one of the
 * known glyphs, so emoji used as regular prose elsewhere on the page are
 * left untouched.
 */
function muteStatusIcons(html: string): string {
  const replaceIcons = (text: string, map: Record<string, { shape: string; level: string }>) =>
    text.replace(/<td([^>]*)>\s*(🟢|🟡|🔴|✅|⚠️|❌|➖|●|◐|○)\s*<\/td>/g, (_m, attrs, glyph) => {
      const info = map[glyph];
      if (!info) return _m;
      // The visually hidden text carries the status for screen readers and for the Markdown export (textContent).
      const label = STATUS_LEVEL_LABELS[info.level];
      return `<td${attrs} class="status-icon-cell"><span title="${label}">${statusIconSvg(info.shape, info.level)}<span class="sr-only">${label}</span></span></td>`;
    });
  const section = html.match(/<h2[^>]*>\s*Quality appraisal\s*<\/h2>[\s\S]*?(?=<h2[\s>]|$)/i);
  if (!section) return replaceIcons(html, STATUS_ICON_MAP);
  const start = section.index!;
  const end = start + section[0].length;
  return (
    replaceIcons(html.slice(0, start), STATUS_ICON_MAP) +
    replaceIcons(section[0], APPRAISAL_ICON_MAP) +
    replaceIcons(html.slice(end), STATUS_ICON_MAP)
  );
}

/**
 * Pre-process Obsidian-style callouts (`> [!type] Title` blockquotes) into
 * raw HTML blocks (rendered via marked for their inner content), since
 * marked's default blockquote handling doesn't know about the `[!type]` marker.
 */
function transformCallouts(md: string): string {
  const lines = md.split("\n");
  const out: string[] = [];
  let i = 0;
  const calloutStart = /^>\s*\[!(\w+)\]([+-]?)\s*(.*)$/;

  while (i < lines.length) {
    const m = lines[i].match(calloutStart);
    if (!m) {
      out.push(lines[i]);
      i++;
      continue;
    }
    const [, rawType, marker, titleRest] = m;
    const type = rawType.toLowerCase();
    const label = CALLOUT_LABELS[type] || rawType;
    const title = titleRest.trim();
    const bodyLines: string[] = [];
    i++;
    while (i < lines.length && /^>(\s?)/.test(lines[i])) {
      bodyLines.push(lines[i].replace(/^>(\s?)/, ""));
      i++;
    }
    // allow a single blank line to continue the callout as blockquote
    // (already handled by the >? regex requiring '>' prefix)
    let innerHtml = marked.parse(bodyLines.join("\n").trim(), {
      async: false,
    }) as string;
    // A grounding screenshot sits inside its own foldable callout, so it must not also be folded as a figure embed.
    if (type === "grounding") innerHtml = innerHtml.replace(/<p>\s*(<img [^>]*>)\s*<\/p>/g, '<figure class="grounding-img">$1</figure>');
    // Titles can carry inline markdown (e.g. `> [!success] **TL;DR**`); parse
    // it instead of escaping, so it renders as `<strong>TL;DR</strong>`
    // rather than literal asterisks.
    const titleHtml = title ? (marked.parseInline(title.replace(/^🪏\s*/, ""), { async: false }) as string) : ""; // older pages had an emoji in the title; the page draws its own icon
    // An unfoldable info or note callout whose title is a sentence (four or more
    // words, e.g. "Claims this evidence supports (drafted from the paper; verify
    // before citing)") and whose body, if any, is plain text explains the section
    // it sits under. Five look-alike grey boxes on one page made the real notices
    // hard to spot (Dannaway pp. 46, 50), so these render as a muted line under
    // the heading. Boxes stay for warnings, foldable callouts and labels such as
    // "Papers" or "Quotes" that wrap content.
    if (
      (type === "info" || type === "note") &&
      !marker &&
      title.split(/\s+/).length >= 4 &&
      !/<(table|ul|ol|img|blockquote|pre|h\d)\b/.test(innerHtml)
    ) {
      out.push(`<div class="section-note">${expandTypeAbbreviations(`<p>${titleHtml}</p>${innerHtml}`)}</div>`);
      continue;
    }
    // A Source page's Summary box: a plain "Summary" label, no success icon, quiet style (JP, 2026-12-13).
    if (type === "success" && !marker && /^summary$/i.test(stripTags(titleHtml).trim())) {
      out.push(`<div class="callout callout-summary"><div class="callout-title"><span>Summary</span></div><div class="callout-body">${innerHtml}</div></div>`);
      continue;
    }
    const titleInner = `${calloutIconSvg(type)}<span>${type === "grounding" ? "" : escapeHtml(label) + (title ? ": " : "")}${titleHtml || (type === "grounding" ? escapeHtml(label) : "")}</span>`;
    // Obsidian's fold marker: `[!type]-` starts collapsed, `[!type]+` starts open, no marker is a plain box.
    // A foldable callout is a native <details>, so it opens and closes without script.
    if (marker === "-" || marker === "+") {
      out.push(
        `<details class="callout callout-${escapeAttr(type)} callout-foldable"${marker === "+" ? " open" : ""}>` +
          `<summary class="callout-title">${titleInner}</summary>` +
          `<div class="callout-body">${innerHtml}</div>` +
          `</details>`
      );
    } else {
      out.push(
        `<div class="callout callout-${escapeAttr(type)}">` +
          `<div class="callout-title">${titleInner}</div>` +
          `<div class="callout-body">${innerHtml}</div>` +
          `</div>`
      );
    }
  }
  return out.join("\n");
}

// Spell out bare node-type abbreviations in explanatory prose ("EVDs from the
// cited paper", "reported per EVD") (Dannaway p. 200). Text between tags only;
// ids such as EVD-222 (a hyphen and a digit follow) are left alone.
const TYPE_WORDS: Record<string, [string, string]> = {
  QUE: ["question", "question nodes"],
  CLM: ["claim", "claim nodes"],
  EVD: ["evidence", "evidence nodes"],
  CVT: ["caveat", "caveat nodes"],
  SRC: ["source", "source nodes"],
};
function expandTypeAbbreviations(html: string): string {
  return html.replace(/>([^<]*)</g, (_m, text: string) =>
    ">" +
    text.replace(/(^|[^\w-])(QUE|CLM|EVD|CVT|SRC)(s?)\b(?!-\d)/g, (_x: string, pre: string, code: string, plural: string, offset: number, whole: string) => {
      let word = TYPE_WORDS[code][plural ? 1 : 0];
      const before = whole.slice(0, offset + pre.length).trimEnd();
      if (before === "" || /[.:;!?]$/.test(before)) word = word.charAt(0).toUpperCase() + word.slice(1);
      return pre + word;
    }) +
    "<"
  );
}

function escapeHtml(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}
function escapeAttr(s: string): string {
  return s.replace(/[^a-z0-9-]/gi, "");
}

/**
 * `marked` emits fenced ```mermaid blocks as an inert, HTML-escaped
 * `<pre><code class="language-mermaid">`, so no diagram ever renders. Mermaid's
 * client-side runtime looks for `<div class="mermaid">` elements containing
 * the raw diagram source, so swap the wrapper; the code's HTML-entity
 * escaping is preserved (and still correct) since the browser decodes it
 * back to the original text when parsing this HTML.
 */
function activateMermaid(html: string): string {
  return html.replace(
    /<pre><code class="language-mermaid">([\s\S]*?)<\/code><\/pre>/g,
    (_m, escaped) => `<div class="mermaid">${escaped}</div>`
  );
}

function stripTags(html: string): string {
  return html.replace(/<[^>]+>/g, "");
}

/**
 * Renders `$…$` and `$$…$$` to HTML with KaTeX, at build time; no client-side
 * math runtime ships.
 *
 * The delimiter rule has to survive a corpus full of dollar amounts
 * ("$0.038 per paper versus o3 at $0.321"). Requiring that no whitespace sit
 * immediately inside the delimiters separates the two cleanly: real math like
 * `$\hat{p}_{i,g} = 1$` keeps its internal spaces, while a currency pair always
 * has a space before the closing `$`. Checked against every vault file: 40
 * matches, all genuine LaTeX, no false positives.
 *
 * Runs before marked so KaTeX's markup is emitted as raw HTML, and math
 * containing `_` or `*` never reaches the emphasis parser.
 */
function renderMath(md: string): string {
  const render = (tex: string, displayMode: boolean): string => {
    try {
      return katex.renderToString(tex, {
        displayMode,
        throwOnError: false,
        strict: false,
        output: "html",
      });
    } catch {
      // A malformed expression should show as its own source, not vanish.
      return `<code class="math-error">${escapeHtml(displayMode ? `$$${tex}$$` : `$${tex}$`)}</code>`;
    }
  };
  return md
    .replace(/\$\$([\s\S]+?)\$\$/g, (_m, tex) => render(tex.trim(), true))
    .replace(/(?<!\$)\$(?!\s)((?:[^$\n])+?)(?<!\s)\$(?!\d)/g, (_m, tex) => render(tex, false));
}

/**
 * A figure embed sits on its own line but usually directly under the quote it
 * illustrates, with no blank line between them, so marked folds the image into
 * the quote's paragraph. Give each image its own block (respecting any
 * blockquote prefix) so it can be lifted into a `<figure>` afterwards; a
 * `<details>` element is not valid inside a `<p>`.
 */
function isolateImageLines(md: string): string {
  const out: string[] = [];
  for (const line of md.split("\n")) {
    const m = line.match(/^((?:\s*>\s?)*)(.*)$/);
    const prefix = m ? m[1] : "";
    const rest = m ? m[2] : line;
    if (/^!\[/.test(rest.trim()) && out.length > 0) {
      const prevRest = out[out.length - 1].replace(/^(?:\s*>\s?)*/, "").trim();
      if (prevRest !== "") out.push(prefix.trimEnd());
    }
    out.push(line);
  }
  return out.join("\n");
}

/**
 * Turns a crop's filename into something a reader can place. The vault names
 * them `<citekey>-<what>-p<page>[-<n>].png`, so the page number and what was
 * cropped are both recoverable, which is exactly the caption a table or figure
 * lifted straight out of a paper needs in order not to be presented as ours.
 */
function describeCrop(filename: string): { label: string; page: string | null } {
  const stem = filename.replace(/\.[a-z0-9]+$/i, "");
  const pageMatch = stem.match(/-p(\d+)(?:[-_].*)?$/i);
  const page = pageMatch ? pageMatch[1] : null;
  let what = stem
    .replace(/-p\d+(?:[-_].*)?$/i, "")
    .replace(/^[a-z]+[A-Za-z]*\d{4}[a-z]?-?/, "") // drop the leading citekey
    .replace(/[-_]+/g, " ")
    .trim();
  what = what
    .replace(/\bfig(\d+)/gi, "Figure $1")
    .replace(/\btable(\d+)/gi, "Table $1")
    .replace(/\bevd\b/gi, "Evidence excerpt")
    .replace(/\bcombined\b/gi, "")
    .trim();
  const label = what ? what.charAt(0).toUpperCase() + what.slice(1) : "Figure";
  return { label, page };
}

function figureIconSvg(): string {
  return (
    '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" ' +
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 15l4.5-4 4 3.5 3.5-3 5 4.5"/>' +
    '<circle cx="9" cy="9.5" r="1.4"/></svg>'
  );
}

/**
 * Lifts each figure crop out of its paragraph into a collapsed `<details>`
 * carrying a caption that names the crop and its page in the source paper.
 *
 * Collapsed by default on purpose: an EVD typically embeds three or four
 * full-width screenshots, and inline they push the prose that cites them off
 * the screen. The summary says what the reader would be opening.
 */
function renderFigureEmbeds(html: string): string {
  return html.replace(
    /<p>\s*<img src="\/vault-img\/([^"]+)" alt="([^"]*)"\s*\/?>\s*<\/p>/g,
    (_m, src, alt: string) => {
      const filename = decodeURIComponent(src);
      const { label, page } = describeCrop(filename);
      // Never show a filename as alt text: fall back to the crop's caption.
      if (!alt.trim() || /\.(png|jpe?g|gif|webp|svg)$/i.test(alt.trim())) {
        alt = page ? `${label} from the source paper, p. ${page}` : `${label} from the source paper`;
      }
      const cite = page ? `${label}, reproduced from the source paper, p.&nbsp;${page}` : `${label}, reproduced from the source paper`;
      const summary = page ? `${label} · p.&nbsp;${page}` : label;
      return (
        `<details class="figure-embed">` +
        `<summary>${figureIconSvg()}<span>${summary}</span></summary>` +
        `<figure class="figure-embed-body">` +
        `<img src="/vault-img/${src}" alt="${escapeHtml(alt)}" loading="lazy"${(() => {
          const d = pngSize(filename);
          return d ? ` width="${d.width}" height="${d.height}"` : "";
        })()} />` +
        `<figcaption>${cite}</figcaption>` +
        `</figure></details>`
      );
    }
  );
}

/**
 * On a Question page, collapses the EVD list nested under each supporting Claim.
 *
 * The section answers "which claims address this question", but the evidence
 * nested beneath outnumbers the claims several times over (QUE-001: 8 claims,
 * 32 evidence items), so the claims (the actual answer) are buried. The claims
 * stay visible and each claim's evidence folds behind a count.
 */
function collapseNestedEvidence(html: string): string {
  const section = html.match(
    /<h3 id="[^"]*">\s*Supporting Claims[\s\S]*?<\/h3>([\s\S]*?)(?=<h[23] |$)/i
  );
  if (!section) return html;
  const [full, body] = section;

  const collapsed = body.replace(/<ul>([\s\S]*?)<\/ul>\s*<\/li>/g, (whole, inner) => {
    const count = (inner.match(/<li>/g) || []).length;
    if (count === 0) return whole;
    const label = count === 1 ? "1 supporting evidence node" : `${count} supporting evidence nodes`;
    return (
      `<details class="evd-nest"><summary>${label}</summary>` +
      `<ul>${inner}</ul></details></li>`
    );
  });

  return html.replace(full, full.replace(body, collapsed));
}

/**
 * Collapses the long verbatim quotes inside Methods Context.
 *
 * These run to a median of ~336 characters and there are several per subsection,
 * so they crowd out the curator's own summary of the method, which is the part
 * a reader is usually there for. Collapsed, each shows its opening words and its
 * citation, and expands on click. Only quotes past `MIN` collapse; a short one
 * costs nothing to leave in place.
 *
 * Scoped to Methods Context deliberately: a quote in Description is doing
 * different work (it *is* the evidence) and should stay visible.
 */
function collapseLongQuotes(html: string): string {
  const MIN = 200;
  const section = html.match(
    /<h2 id="[^"]*">\s*Methods Context\s*<\/h2>([\s\S]*?)(?=<h2 |$)/i
  );
  if (!section) return html;
  const [full, body] = section;

  const collapsed = body.replace(/<p>(&quot;|“)([\s\S]*?)<\/p>/g, (whole, openQuote, rest) => {
    const plain = stripTags(`${openQuote}${rest}`).replace(/&quot;/g, '"').trim();
    if (plain.length < MIN) return whole;
    // Split the trailing attribution, "(Author, Year, p. N)", off the preview,
    // so the summary says who is being quoted without opening the quote.
    const citeMatch = plain.match(/(\([^()]*\d{4}[^()]*\))\s*$/);
    const cite = citeMatch ? citeMatch[1] : "";
    const words = plain.slice(0, 90).replace(/\s+\S*$/, "");
    return (
      `<details class="quote-collapse">` +
      `<summary><span class="quote-preview">${escapeHtml(words)}…</span>` +
      (cite ? `<span class="quote-cite">${escapeHtml(cite)}</span>` : "") +
      `</summary>` +
      `<div class="quote-collapse-body">${whole}</div>` +
      `</details>`
    );
  });

  return html.replace(full, full.replace(body, collapsed));
}

/**
 * Promotes an italic line sitting directly above a table into that table's
 * `<caption>`.
 *
 * A table lifted out of a paper has to say so; otherwise the site presents
 * someone else's numbers as if we assembled them. Writing the attribution as a
 * plain italic line keeps the vault file readable in Obsidian, where `<caption>`
 * would not render at all; the convention is `*Table N, Author Year, p. N*`
 * immediately before the table, with no blank line between.
 */
function promoteTableCaptions(html: string): string {
  return html.replace(
    /<p><em>([\s\S]*?)<\/em><\/p>\s*<table>/g,
    (_m, caption) => `<table><caption class="table-source">${caption}</caption>`
  );
}

/**
 * A run of `**Label:** value` paragraphs is a field list written as prose.
 * Obsidian stacks them as separate paragraphs, which reads as an undifferentiated
 * wall inside the Methods Context subsections; as a description list the labels
 * line up and the values become scannable.
 */
function renderFieldLists(html: string): string {
  // `(?!</p>)` matters more than it looks: with a plain lazy `[\s\S]*?` the
  // engine backtracks across paragraph boundaries to satisfy the {2,}, so a run
  // starting at one label swallows every paragraph up to the *next* label,
  // including quotes and figures, and rebuilding from the label pairs alone
  // then drops them. Confining each item to a single paragraph keeps the
  // transform incapable of losing content.
  // Two label conventions live in the vault: EVD Methods Context writes
  // `**Tools:**` and SRC structured abstracts write `**Tools.**`. Both are field
  // labels; accept either terminator. Capped at 60 characters and required to
  // contain no sentence punctuation of its own, so an ordinary bolded sentence
  // ending in a period is not mistaken for a label.
  const CELL = String.raw`<p><strong>([^<.:!?]{1,60}?)[.:]<\/strong>((?:(?!<\/p>)[\s\S])*)<\/p>`;
  const item = new RegExp(CELL, "g");
  const run = new RegExp(`(?:${CELL}\\s*){2,}`, "g");
  return html.replace(run, (matched) => {
    const rows: string[] = [];
    for (const m of matched.matchAll(item)) {
      rows.push(`<dt>${m[1]}</dt><dd>${m[2].trim()}</dd>`);
    }
    return rows.length >= 2 ? `<dl class="field-list">${rows.join("")}</dl>` : matched;
  });
}

function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

// Maps a Quality Appraisal table row's bolded domain label to the same
// slug used by its corresponding top-of-page trust-signal chip (matching
// the `rigor/<slug>/*` frontmatter tag namespace), so a chip can link
// straight to `#qa-<slug>` and land on its row.
const APPRAISAL_ROW_SLUGS: Record<string, string> = {
  "construct validity": "construct-validity",
  "internal validity": "internal-validity",
  "external validity": "external-validity",
  "statistical conclusion validity": "statistical-rigor",
  reproducibility: "reproducibility",
  "data leakage": "data-leakage",
  "baseline adequacy": "baseline-adequacy",
  "train/dev/test hygiene": "train-dev-test",
  "multiple-comparisons correction": "multiple-comparisons",
  "human-baseline comparability": "human-baseline",
  "statistical power": "statistical-power",
  "confidence intervals": "confidence-intervals",
  "chance-corrected metrics": "chance-corrected-metrics",
  "statistic accuracy": "statistic-accuracy",
  "ablation experiment(s)": "ablation-experiments",
  "ai writing check": "ai-writing-check",
  "code quality": "code-quality-fair",
  "data quality": "data-quality-fair",
};
// Current and old row names from the vault registry are added to the map above (lib/qualityLabels.ts).
Object.assign(APPRAISAL_ROW_SLUGS, ROW_LABEL_TO_ID);

/**
 * Tags each row of the "## Quality appraisal" table with a stable
 * `id="qa-<slug>"` so a top-of-page trust-signal chip can link directly to
 * its row (`components/TopBadges.tsx`'s badges use the same slugs).
 */
function tagAppraisalRows(html: string): string {
  const section = html.match(/<h2 id="[^"]*">\s*Quality appraisal\s*<\/h2>([\s\S]*?)(?=<h2 |$)/i);
  if (!section) return html;
  const [full, body] = section;
  const taggedBody = body.replace(/<tr>\s*<td>\s*<strong>([^<]+)<\/strong>/g, (rowMatch, label) => {
    const slug = APPRAISAL_ROW_SLUGS[label.trim().toLowerCase()];
    return slug ? rowMatch.replace("<tr>", `<tr id="qa-${slug}">`) : rowMatch;
  });
  return html.replace(full, full.replace(body, taggedBody));
}

/**
 * Tags each row of the "## TRIPOD-LLM reporting" table with a
 * stable `id="tripod-<item>"` (e.g. `tripod-14d`, `tripod-9a`) so a
 * top-of-page trust-signal chip (Registration, Protocol, Data/Code Repo
 * Check, Ethical Approval, Funding, COI, Prompt Engineering) can link
 * straight to its own checklist row instead of just the table's heading.
 */
function tagTripodRows(html: string): string {
  const section = html.match(/<h2 id="[^"]*">\s*TRIPOD-LLM reporting\s*<\/h2>([\s\S]*?)(?=<h2 |$)/i);
  if (!section) return html;
  const [full, body] = section;
  const taggedBody = body.replace(/<tr>\s*<td>\s*<strong>([^<]+)<\/strong>/g, (rowMatch, item) => {
    const slug = item.trim().toLowerCase();
    return rowMatch.replace("<tr>", `<tr id="tripod-${slug}">`);
  });
  return html.replace(full, full.replace(body, taggedBody));
}

/**
 * Wraps every H3 subsection (e.g. Methods Context's What?/How?/Who?) in its
 * own collapsible <details>, nested inside its parent H2's accordion body.
 */
function wrapH3Subsections(html: string, isOpen: (text: string, level: 2 | 3) => boolean): string {
  const h3Regex = /<h3 id="[^"]*">[\s\S]*?<\/h3>/g;
  const matches = [...html.matchAll(h3Regex)];
  if (matches.length === 0) return html;
  let result = html.slice(0, matches[0].index);
  for (let i = 0; i < matches.length; i++) {
    const heading = matches[i][0];
    const start = matches[i].index! + heading.length;
    const end = i + 1 < matches.length ? matches[i + 1].index! : html.length;
    const body = html.slice(start, end);
    const open = isOpen(stripTags(heading).trim(), 3) ? " open" : "";
    result += `<details class="accordion-section"${open}><summary>${heading}</summary><div class="accordion-body">${body}</div></details>`;
  }
  return result;
}

/**
 * Wraps every top-level (H2) section in a collapsible <details>, so long
 * bodies (Description, Methods Context, Other Notes, Caveats, Supports
 * Claim(s), ...) can be collapsed independently, and wraps each H2
 * section's own H3 subsections (e.g. Methods Context's What?/How?/Who?) the
 * same way. The "Source" section is left alone; it's just the citation
 * link, not worth collapsing, and users expect it visible immediately.
 * Sections start open so nothing looks different from before until a reader
 * chooses to collapse one; the native <details> element also means an
 * in-page anchor (from the TOC or a chip link) auto-expands a closed
 * section on navigation, no JS required.
 */
function wrapAccordionSections(
  html: string,
  isOpen: (text: string, level: 2 | 3) => boolean,
  opts: { dropSectionMatching?: { heading: string; text: string } } = {}
): string {
  const h2Regex = /<h2 id="[^"]*">[\s\S]*?<\/h2>/g;
  const matches = [...html.matchAll(h2Regex)];
  if (matches.length === 0) return html;
  let result = html.slice(0, matches[0].index);
  for (let i = 0; i < matches.length; i++) {
    const heading = matches[i][0];
    const start = matches[i].index! + heading.length;
    const end = i + 1 < matches.length ? matches[i + 1].index! : html.length;
    const rawBody = html.slice(start, end);
    const headingText = stripTags(heading).trim();
    // A Claim page's "Claim" section that only repeats the page title word for word.
    const drop = opts.dropSectionMatching;
    if (drop && headingText.toLowerCase() === drop.heading && sameText(stripTags(rawBody), drop.text)) continue;
    const body = wrapH3Subsections(rawBody, isOpen);
    if (headingText.toLowerCase() === "source") {
      result += heading + body;
    } else {
      const open = isOpen(headingText, 2) ? " open" : "";
      result += `<details class="accordion-section"${open}><summary>${heading}</summary><div class="accordion-body">${body}</div></details>`;
    }
  }
  return result;
}

function decodeEntities(s: string): string {
  return s.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
}

function sameText(a: string, b: string): boolean {
  const norm = (s: string) => decodeEntities(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\s+/g, " ").trim();
  return norm(a) === norm(b);
}

/**
 * An Evidence section's statement, quote and grounding screenshot(s) become
 * three panels of one switch (JP, 2026-12-13): Evidence (default) | Quote |
 * Screenshot. The tab buttons are added in the browser by
 * components/NodeArticle.tsx (the sanitiser allows no buttons); until then CSS
 * shows only the first panel. A panel with nothing in it is left out.
 */
function evidenceSwitch(html: string): string {
  const section = html.match(/(<h2 id="evidence">[\s\S]*?<\/h2>)([\s\S]*?)(?=<h2 |$)/);
  if (!section) return html;
  const [full, , body] = section;
  const quotes: string[] = [];
  const shots: string[] = [];
  let statement = body.replace(/<blockquote>[\s\S]*?<\/blockquote>/g, (m) => {
    quotes.push(m);
    return "";
  });
  statement = takeGroundingShots(statement, shots);
  // A quote screenshot that already shows its whole table or figure (lib/evd-quote-blocks.json, written by
  // pipeline/scripts/evd_block_crops.py) makes the separate screenshot of that same table or figure a duplicate.
  const blockLabels = new Set(
    shots.map((sh) => EVD_QUOTE_BLOCKS[(sh.match(/\/vault-img\/([^"?]+)/) || [])[1] ?? ""]).filter((l): l is string => !!l)
  );
  if (blockLabels.size) {
    for (let i = shots.length - 1; i >= 0; i--) {
      const label = decodeEntities((shots[i].match(/data-shot-label="([^"]*)"/) || [])[1] ?? "");
      if (blockLabels.has(label)) shots.splice(i, 1);
    }
  }
  return html.replace(full, () => provenanceSection(statement, quotes, shots));
}

/** A torn photograph, drawn for LIVES (no outside artwork): two halves of a picture frame, a sun and hills, split by a
 *  jagged tear. It takes the text colour, so it works in light and dark mode. */
const MISSING_SHOT_SVG =
  '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">' +
  '<g transform="rotate(-6 18 32)"><path d="M6 14h22l-4 8 5 6-5 7 4 8-3 7H6z"/><circle cx="14" cy="23" r="3"/><path d="M8 44l7-9 6 6"/></g>' +
  '<g transform="translate(4 2) rotate(5 46 32)"><path d="M31 14h27v36H30l3-7-4-8 5-7-5-6z"/><path d="M33 45l9-11 12 14"/></g>' +
  "</svg>";

/** A question with no claim shows an empty claim card with a dashed card behind it, in the same line style as the
 * missing screenshot (JP, 2026-12-21, option D; drawn for LIVES, no license needed). */
const NO_CLAIM_SVG =
  '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">' +
  '<rect x="18" y="6" width="36" height="44" rx="3" transform="rotate(7 36 28)"/>' +
  '<rect x="10" y="13" width="36" height="44" rx="3" fill="var(--color-card)"/>' +
  '<path d="M22.5 29a5.5 5.5 0 1 1 7.8 5c-1.5.7-2.3 1.9-2.3 3.4V39"/><path d="M28 45.5v.1"/></svg>';

const PAPER_ICON =
  '<svg viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true">' +
  '<path d="M3.5 1.75h6l3 3v9.5h-9z"/><path d="M6 7.5h4.5M6 10h4.5M6 12.5h3"/></svg>';

/** The journal or server name without volume, issue and page numbers ("Journal of Clinical Epidemiology 175 (2024)"). */
function venueName(container: string): string {
  return container.replace(/,?\s*(?:Vol\.|Volume)\s.*$/, "").replace(/\s+\d+\s*\(\d{4}\).*$/, "").trim();
}

/**
 * Paper tiles (JP, 2026-12-21, design B): each linked SRC becomes a tile with the paper's year, its title, the link's
 * own words (author and year) and the venue, all from the source node; no other words are added. Returns "" when
 * the text holds no source link.
 */
function paperTiles(text: string): string {
  const links = [...text.matchAll(/\[([^\]\n]+)\]\(\/nodes\/(SRC-\d+)(?: "[^"\n]*")?\)/g)];
  if (!links.length) return "";
  const tiles = links.map(([, label, id]) => {
    const src = getNodeById(id);
    const ex = (src?.extras ?? {}) as Record<string, unknown>;
    const title = String(ex.apaTitle || src?.title || label);
    const year = String(ex.apaYear ?? "").trim();
    const venue = venueName(String(ex.apaContainer ?? ""));
    return (
      `<a class="paper-tile" href="/nodes/${id}">` +
      `<span class="paper-tile-top"><span class="paper-tile-icon">${PAPER_ICON}</span>${year ? `<span class="paper-tile-year">${escapeHtml(year)}</span>` : ""}</span>` +
      `<span class="paper-tile-title">${escapeHtml(title)}</span>` +
      `<span class="paper-tile-cite">${escapeHtml(label)}</span>` +
      (venue ? `<span class="paper-tile-venue">${escapeHtml(venue)}</span>` : "") +
      `</a>`
    );
  });
  return `<div class="paper-tiles">${tiles.join("")}</div>`;
}

function switchPanel(name: string, inner: string): string {
  return `<div class="evd-panel" data-evd-tab="${name}">${inner}</div>`;
}

/**
 * The one provenance section every node type uses (JP, 2026-12-14): heading "Provenance" (JP renamed it from "Provenance: Quotes" on 2026-12-14) and always
 * three tabs, Paraphrased Quote | Original Quote | Original Screenshot. A tab with nothing recorded says so.
 */
function provenanceSection(paraphrase: string, quotes: string[], shots: string[], heading = "Provenance", id = "provenance"): string {
  const none = (what: string) => `<p class="evd-empty">No ${what} recorded for this node.</p>`;
  // A missing screenshot gets a drawn placeholder, larger than the other empty notes (JP, 2026-12-21).
  const noShot = `<div class="evd-missing-shot" role="img" aria-label="Missing screenshot">${MISSING_SHOT_SVG}<span aria-hidden="true">missing screenshot</span></div>`;
  return (
    `<h2 id="${id}">${heading}</h2><div class="evd-switch">` +
    switchPanel("Paraphrased Quote", paraphrase.trim() || none("paraphrase")) +
    switchPanel("Original Quote", quotes.join("") || none("quote")) +
    switchPanel("Original Screenshot", shots.join("") || noShot) +
    `</div>`
  );
}

/** Cuts each foldable grounding-screenshot callout out of `html` and adds it to `shots` as a labelled figure. */
function takeGroundingShots(html: string, shots: string[]): string {
  return html.replace(
    /<details class="callout callout-grounding callout-foldable"><summary class="callout-title">([\s\S]*?)<\/summary><div class="callout-body">([\s\S]*?)<\/div><\/details>/g,
    (_m, summary: string, inner: string) => {
      const label = decodeEntities(stripTags(summary)).replace(/^Grounding screenshot:?\s*/i, "").trim();
      const img = (inner.match(/<figure class="grounding-img">([\s\S]*?)<\/figure>/) || [])[1] || "";
      const pretty = label ? label.charAt(0).toUpperCase() + label.slice(1) : "Screenshot";
      shots.push(
        // No label ("Quote, p. 14") and no caption under the screenshot (JP, 2026-12-14); the label stays as an attribute so a duplicate table screenshot can be found.
        `<figure class="evd-shot callout-grounding" data-shot-label="${escapeHtml(pretty)}">${img}</figure>`
      );
      return "";
    }
  );
}

/** Cuts each "Quotes" info callout out of `html` and adds its quotes to `quotes` as a plain blockquote. */
function takeQuoteCallouts(html: string, quotes: string[]): string {
  return html.replace(
    /<div class="callout callout-info"><div class="callout-title">(?:(?!<\/div>)[\s\S])*?<span>Info: Quotes<\/span><\/div><div class="callout-body">([\s\S]*?)<\/div><\/div>/g,
    (_m, inner: string) => {
      quotes.push(`<blockquote>${inner.trim()}</blockquote>`);
      return "";
    }
  );
}

/**
 * Question pages (JP, 2026-12-13): fewer subsections. Drops the "Overarching
 * Question" subsection and the "Claims that support this question..." notes,
 * moves the "Snippet: Quote(s) & Screenshots" quotes and screenshots up into
 * the Question section (questionSwitches then puts them in tabs), and keeps
 * only the node link in each Supported By / Refuted By entry: the reason
 * written after it is dropped, except the word "(refutes)" on an evidence item
 * that refutes its claim. The vault files are not changed.
 */
/**
 * A question page lists its claims under "## Supported By" and "## Refuted By". When one of
 * the two has claims and the other says only "None recorded", the empty one is dropped, so a
 * reader never sees "Supported By: None recorded" above three claims that answer the question
 * (design review fix 2, 2026-12-20). When neither has a claim, one plain line says so.
 */
function dropEmptyStanceSections(md: string): string {
  // Each paper on a shared question page has its own pair: "## Supported By" / "## Refuted By" for
  // the first paper and "#### Supported By (Author 2025)" / "#### Refuted By (Author 2025)" for the
  // papers under "### Also asked in". A block runs to the next H1 to H3, the next paper's Supported By or Refuted By,
  // or the AI-use note: the small "#### Label" group headings group_lists.py puts inside a long list stay in the
  // block (JP, 2026-12-21), so a grouped list is not taken for an empty one.
  const re = /^(##|####) (Supported|Refuted) By( \([^)\n]*\))?[ \t]*\n([\s\S]*?)(?=^#{1,3} |^#### (?:Supported|Refuted) By|^#### Also stated as|^> \[!info\]- AI use|$(?![\s\S]))/gm;
  type Block = { full: string; kind: string; level: string; suffix: string; has: boolean };
  const pairs = new Map<string, Block[]>();
  for (const m of md.matchAll(re)) {
    const blk: Block = { full: m[0], level: m[1], kind: m[2], suffix: m[3] ?? "", has: /\]\(\/nodes\/CLM-\d+/.test(m[4]) };
    const key = `${m[1]}${m[3] ?? ""}`;
    pairs.set(key, [...(pairs.get(key) ?? []), blk]);
  }
  let out = md;
  for (const blocks of pairs.values()) {
    const sup = blocks.find((x) => x.kind === "Supported");
    const ref = blocks.find((x) => x.kind === "Refuted");
    if (sup && ref && !sup.has && ref.has) out = out.replace(sup.full, "");
    else if (sup && ref && sup.has && !ref.has) out = out.replace(ref.full, "");
    else if (sup && ref && !sup.has && !ref.has) {
      out = out.replace(ref.full, "").replace(sup.full, `${sup.level} Supported By${sup.suffix}\n\nNo claim answers this question yet.\n\n`);
    } else if (sup && !ref && !sup.has) {
      out = out.replace(sup.full, `${sup.level} Supported By${sup.suffix}\n\nNo claim answers this question yet.\n\n`);
    } else if (ref && !sup && !ref.has) out = out.replace(ref.full, "");
  }
  return out;
}

function simplifyQuestionMarkdown(md: string): string {
  md = dropEmptyStanceSections(md);
  const lines = md.split("\n");
  // An H3 block runs to the next H2 or H3; its H4s ("Also stated as: ...") go with it.
  const cut = (re: RegExp): string[] => {
    const start = lines.findIndex((l) => re.test(l));
    if (start < 0) return [];
    let end = start + 1;
    while (end < lines.length && !/^#{2,3}\s/.test(lines[end])) end++;
    return lines.splice(start, end - start).slice(1);
  };
  cut(/^###\s+Overarching Question\s*$/);
  const snippet = cut(/^###\s+Snippet:/);
  const q = lines.findIndex((l) => /^##\s+Question\s*$/.test(l));
  if (q >= 0 && snippet.length) {
    let at = q + 1;
    while (at < lines.length && !/^#{2,3}\s/.test(lines[at])) at++;
    lines.splice(at, 0, ...snippet, "");
  }
  return lines
    .join("\n")
    // Key Papers Asking Question: one list item per paper so the box can show them in columns (JP, 2026-12-14).
    .replace(/^(> ?\[!info\] Papers\n(?:>\s*\n)?)((?:> ?\[[^\]\n]*\]\(\/nodes\/SRC-\d+\)\s*\n?)+)/gm,
      (_m, head: string, links: string) => head + links.replace(/^> ?(\[)/gm, "> - $1"))
    .replace(/^> ?\[!info\] Claims that (?:support|refute|answer) this question\b[^\n]*\n(?:>[^\n]*(?:\n|$))*/gm, "")
    .replace(/ ?The extraction does not yet say whether an evidence item supports or refutes a claim\./g, "")
    .replace(
      /^(\s*- \[[^\]\n]*\]\(\/nodes\/(?:CLM|EVD)-\d+(?: "[^"\n]*")?\))(.*)$/gm,
      (_m, link: string) => link   // links only, with no "(refutes)" or reason after them (JP, 2026-12-14)
    );
}

/**
 * Caveat pages (JP, 2026-12-14): the "Supporting Quote" subsection joins the
 * Caveat section (caveatSwitches then puts it in tabs), and each Applies To
 * entry keeps only its evidence link: the reason written after it is dropped.
 * The vault files are not changed.
 */
function simplifyCaveatMarkdown(md: string): string {
  return md
    .replace(/^###\s+Supporting Quote\s*\n/m, "")
    .replace(/^(\s*- \[[^\]\n]*\]\(\/nodes\/EVD-\d+(?: "[^"\n]*")?\)).*$/gm, "$1");
}

/**
 * Evidence, Claim and Caveat pages (JP, 2026-12-14): a list entry that starts with a link to a question, claim,
 * evidence or caveat node keeps only that link; the one-line reason written after it is dropped. Evidence pages
 * also drop the Other Notes section (a table of numbers that adds nothing for readers). Grounding screenshots on
 * every node page drop their "Caption:" line. The vault files are not changed; write_nodes.py no longer writes the reasons.
 */
/**
 * One list entry per linked node within a section (JP, 2026-12-20). Two local questions that were
 * merged into one QUE page used to show twice under "Refutes Question(s)" on CLM-096. A later item
 * that links a node already linked in the same section is dropped.
 */
export function dedupeNodeLinks(md: string): string {
  let seen = new Set<string>();
  return md
    .split("\n")
    .filter((line) => {
      if (/^#{1,6}\s/.test(line)) {
        seen = new Set();
        return true;
      }
      const m = /^\s*- \[[^\]\n]*\]\(\/nodes\/((?:QUE|CLM|EVD|CVT|SRC)-\d+)/.exec(line);
      if (!m) return true;
      if (seen.has(m[1])) return false;
      seen.add(m[1]);
      return true;
    })
    .join("\n");
}

function linksOnly(md: string): string {
  return md.replace(/^(\s*- \[[^\]\n]*\]\(\/nodes\/(?:QUE|CLM|EVD|CVT)-\d+(?: "[^"\n]*")?\)).*$/gm, "$1");
}

function dropSection(md: string, heading: RegExp): string {
  const lines = md.split("\n");
  const start = lines.findIndex((l) => heading.test(l));
  if (start < 0) return md;
  const level = (lines[start].match(/^#+/) || [""])[0].length;
  let end = start + 1;
  while (end < lines.length && !(new RegExp(`^#{1,${level}}\\s`).test(lines[end]) || /^> \[!info\]- AI use/.test(lines[end]))) end++;
  lines.splice(start, end - start);
  return lines.join("\n");
}

function dropGroundingCaptions(md: string): string {
  return md.replace(/^> ?\*\*Caption:\*\*[^\n]*\n(?:>\s*\n)?/gm, "");
}

/** Caveat pages: the Caveat section becomes Statement | Original Quote | Original Screenshot, like Evidence pages. */
function caveatSwitches(html: string): string {
  return html.replace(/<h2 id="caveat">[\s\S]*?<\/h2>([\s\S]*?)(?=<h2 |$)/, (_full, body: string) => {
    const quotes: string[] = [];
    const shots: string[] = [];
    const statement = takeGroundingShots(takeQuoteCallouts(body, quotes), shots);
    return provenanceSection(statement, quotes, shots);
  });
}

/**
 * Question pages: the Question section becomes a switch like the Evidence
 * one, Reworded Question | Original Quote | Original Screenshot, and each "Also asked
 * in ..." section's quotes and screenshots become Original Quote | Original
 * Screenshot. The "Also stated as: ..." wordings stay with the question text.
 */
function questionSwitches(html: string): string {
  let mainQuestion = "";
  return html.replace(/(<h2 id="([^"]+)">[\s\S]*?<\/h2>)([\s\S]*?)(?=<h2 |$)/g, (full, heading: string, id: string, body: string) => {
    const quotes: string[] = [];
    const shots: string[] = [];
    if (id === "question") {
      // A quote under an "Also stated as: ..." wording keeps that wording as its label in the Original Quote tab.
      const parts = body.split(/(?=<h4>)/);
      // The Paraphrased Quote tab shows the question once (JP, 2026-12-21: "Also stated as" lines were
      // redundant). Each other wording stays as the label of its own quote in the Original Quote tab, and a
      // wording that only repeats the question gets no label at all.
      const firstP = parts[0]?.match(/<p>([\s\S]*?)<\/p>/);
      const same = (a: string, b: string) => {
        const n = (t: string) => decodeEntities(stripTags(t)).replace(/^Also stated as:\s*/i, "").replace(/[^a-z0-9]+/gi, " ").trim().toLowerCase();
        return n(a) === n(b);
      };
      const question = parts
        .map((part) => {
          const wording = part.match(/^<h4>([\s\S]*?)<\/h4>/);
          const before = quotes.length;
          const rest = takeGroundingShots(takeQuoteCallouts(part, quotes), shots);
          if (wording && quotes.length > before && !(firstP && same(wording[1], firstP[1])))
            quotes[before] = `<div class="evd-shot-label">${wording[1]}</div>${quotes[before]}`;
          return wording ? rest.replace(wording[0], "") : rest;
        })
        .join("");
      mainQuestion = question;
      return provenanceSection(question, quotes, shots);
    }
    if (!id.startsWith("also-asked-in-")) return full;
    const split = body.search(/<h4\b/);
    const lead = split < 0 ? body : body.slice(0, split);
    const rest = takeGroundingShots(takeQuoteCallouts(lead, quotes), shots);
    // "Provenance: Jiang et al. 2025": the same section, for the other paper that asks this question.
    const paper = stripTags(heading).replace(/^Also asked in\s*/i, "").trim();
    return provenanceSection(mainQuestion, quotes, shots, `Provenance: ${escapeHtml(decodeEntities(paper))}`, id) + `${rest.trim()}${split < 0 ? "" : body.slice(split)}`;
  });
}

/**
 * Claim pages (JP, 2026-12-14): the "Snippet: Quote(s) & Screenshots" section
 * becomes "Provenance" with the same switch as Evidence pages,
 * Original Quote | Original Screenshot, in place of the Quotes info box and its
 * camera button.
 */
function claimSwitches(html: string, title: string): string {
  // The claim's own wording moves into the Paraphrased Quote tab; its separate Claim section goes.
  let claim = "";
  html = html.replace(/<h2 id="claim">[\s\S]*?<\/h2>([\s\S]*?)(?=<h2 |$)/, (_m, body: string) => {
    claim = body.replace(/<div class="callout[\s\S]*$/, "").trim();
    return "";
  });
  if (!claim && title) claim = `<p>${escapeHtml(title)}</p>`;
  let done = false;
  html = html.replace(/<h2 id="(snippet[^"]*)">[\s\S]*?<\/h2>([\s\S]*?)(?=<h2 |$)/, (_full, _id: string, body: string) => {
    const quotes: string[] = [];
    const shots: string[] = [];
    const rest = takeGroundingShots(takeQuoteCallouts(body, quotes), shots);
    done = true;
    return provenanceSection(claim, quotes, shots) + rest.trim();
  });
  return done ? html : provenanceSection(claim, [], []) + html;
}

/**
 * Only Evidence pages have real subsections (Methods Context's What?/How?...).
 * On the other node types every H3 is a whole section (a Source page's
 * Questions, Methods...; a Claim page's Key Papers, Supporting Evidence...; a
 * Caveat page's Caveat, Applies To; a Question page's "Also asked in..."), so
 * they become H2s and each gets its own chevron. Before, the lead "Claim" or
 * "Question" chevron closed several look-alike sections at once.
 */
function promoteSectionH3s(html: string): string {
  return html.replace(/<h3( id="[^"]*")>([\s\S]*?)<\/h3>/g, "<h2$1>$2</h2>");
}

export type TocItem = { id: string; level: 2 | 3; text: string };

/**
 * H3s that are whole sections (before any H2 on Source pages, or inside the
 * lead Claim/Question section) are listed at the H2 level in the table of
 * contents, matching how they are styled on the page.
 */
function flattenSectionToc(toc: TocItem[]): TocItem[] {
  let parent: string | null = null;
  return toc.map((item) => {
    if (item.level === 2) {
      parent = item.text;
      return item;
    }
    return parent === null || /^(claim|question)$/i.test(parent) ? { ...item, level: 2 } : item;
  });
}

/** The H2/H3 outline of finished HTML, for the "On this page" list. */
function tocFromHtml(html: string): TocItem[] {
  return [...html.matchAll(/<h([23]) id="([^"]+)">([\s\S]*?)<\/h\1>/g)].map((m) => ({
    id: m[2],
    level: Number(m[1]) as 2 | 3,
    text: decodeEntities(stripTags(m[3])).trim(),
  }));
}

/** Tags every H2/H3 with a stable id and returns a flat outline for a TOC. */
function injectHeadingIds(html: string): { html: string; toc: TocItem[] } {
  const toc: TocItem[] = [];
  const usedSlugs = new Map<string, number>();
  const tagged = html.replace(/<h([23])>([\s\S]*?)<\/h\1>/g, (_match, lvl, inner) => {
    // No emoji in headings or in the table of contents (JP, 2026-12-07).
    inner = inner.replace(/\p{Extended_Pictographic}\uFE0F?\s*/gu, "").trim();
    const text = stripTags(inner).trim().replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
    let slug = slugify(text) || "section";
    const seen = usedSlugs.get(slug) ?? 0;
    usedSlugs.set(slug, seen + 1);
    if (seen > 0) slug = `${slug}-${seen + 1}`;
    toc.push({ id: slug, level: Number(lvl) as 2 | 3, text });
    return `<h${lvl} id="${slug}">${inner}</h${lvl}>`;
  });
  return { html: tagged, toc };
}

/**
 * Which sections start expanded (JP, 2026-12-13): only the node's main
 * finding. "open" (the pipeline page) keeps every section open.
 */
export type AccordionPolicy = "open" | "EVD" | "CLM" | "QUE" | "CVT" | "SRC";

const OPEN_SECTIONS: Record<Exclude<AccordionPolicy, "open">, string[]> = {
  EVD: ["provenance"],
  CLM: ["provenance", "supporting evidence", "refuting evidence"],
  QUE: ["provenance", "supported by"],
  CVT: ["provenance", "applies to"],
  SRC: [],
};

/**
 * Drops a block of ready-made HTML immediately after the Procedure entry in
 * Methods Context.
 *
 * The prompts belong next to the procedure they were part of, not stacked at
 * the top of the page above the abstract, where a reader meets "Claude was prompted
 * once with the Appendix-A instruction" and the prompt itself should be right
 * there. Falls back to the end of Methods Context when a node writes its
 * procedure without that label, and returns the page unchanged when there is no
 * Methods Context at all, so a node type that has none is never altered.
 */
function insertAfterProcedure(html: string, block: string): string {
  if (!block) return html;
  const section = html.match(
    /<h2 id="[^"]*">\s*Methods Context\s*<\/h2>([\s\S]*?)(?=<h2 |$)/i
  );
  if (!section) return html;
  const [full, body] = section;

  // The field list renders Procedure as <dt>Procedure</dt><dd>…</dd>; put the
  // block after the whole list so it does not break the dl's structure.
  const dl = body.match(/<dl class="field-list">[\s\S]*?<dt>Procedure<\/dt>[\s\S]*?<\/dl>/i);
  const next = dl
    ? body.replace(dl[0], `${dl[0]}${block}`)
    : `${body}${block}`;
  return html.replace(full, full.replace(body, next));
}

/**
 * Drops a block of ready-made HTML into a source's Methods field list, as
 * its own `<dt>Prompt</dt><dd>…</dd>` entry immediately before "At a
 * glance" (the entry whose dd holds the flowchart diagram, nested there by
 * nestAtAGlanceDiagram above).
 *
 * The prompt belongs right where the diagram it fed shows the prompt-template
 * step, not stacked at the top of the page above the abstract, where a reader
 * meeting the flowchart's "Prompt template" node should be able to see the
 * actual prompt without scrolling back up. Wrapping it in a "Prompt" dt gives
 * it the same bold-label treatment as Design/Tools/Procedure/Sample, and
 * keeps it a normal dt/dd pair in the field list's grid rather than a
 * foreign child that would throw off the dt/dd column auto-placement (see
 * globals.css's `.field-list`).
 *
 * Falls back to the end of the field list when a source writes "At a
 * glance" without it collapsing into that list (field-list detection
 * requires 2+ consecutive `**Label.**` paragraphs), then to the end of the
 * Methods section when there is no field list at all, and returns the page
 * unchanged when there is no Methods section. A source without an "At a
 * glance" diagram is never altered; it keeps its prompt block at the top of
 * the page instead (see app/nodes/[id]/page.tsx).
 */
function insertBeforeAtAGlance(html: string, block: string): string {
  if (!block) return html;
  const section = html.match(/<h3 id="[^"]*">\s*Methods\s*<\/h3>([\s\S]*?)(?=<h[23] |$)/i);
  if (!section) return html;
  const [full, body] = section;
  const wrapped = `<dt>Prompt</dt><dd>${block}</dd>`;

  const dl = body.match(/<dl class="field-list">([\s\S]*?)<\/dl>/i);
  if (!dl) return html.replace(full, full.replace(body, `${body}${wrapped}`));
  const [dlFull, dlInner] = dl;

  const at = dlInner.match(/<dt>At a glance<\/dt>/i);
  const newInner = at ? dlInner.replace(at[0], `${wrapped}${at[0]}`) : `${dlInner}${wrapped}`;
  return html.replace(full, full.replace(body, body.replace(dlFull, `<dl class="field-list">${newInner}</dl>`)));
}

/**
 * Moves the mermaid diagram that follows an empty "At a glance" `<dd>` into
 * that `<dd>`.
 *
 * renderFieldLists only folds `**Label.**` paragraphs into the field list;
 * a fenced ```mermaid block is its own following sibling, outside the `<dl>`
 * entirely, so it (and anything injected before it) sat flush with the
 * field list's own left edge instead of the value column every other entry
 * (including the injected Prompt box) lines up in. Nesting it in the dd
 * puts it in that same grid cell, so its left edge matches automatically;
 * no measurement, no duplicated width value to keep in sync.
 *
 * "At a glance" is always the field list's last entry in the corpus today,
 * so the diagram actually sits past the list's own closing `</dl>`, not
 * directly after the empty dd; that closing tag is optional here (matched
 * and put back immediately after the now-filled dd) so this still works if
 * a future entry ever follows "At a glance" instead.
 */
function nestAtAGlanceDiagram(html: string): string {
  return html.replace(
    /<dt>At a glance<\/dt><dd><\/dd>(<\/dl>)?(<div class="mermaid">[\s\S]*?<\/div>)/i,
    (_m, closeDl, diagram) => `<dt>At a glance</dt><dd>${diagram}</dd>${closeDl || ""}`
  );
}

function openPredicate(policy: AccordionPolicy) {
  if (policy === "open") return () => true;
  const open = OPEN_SECTIONS[policy];
  // H3 subsections (Methods Context's What?/How?...) open with their section.
  return (text: string, level: 2 | 3) => level === 3 || open.includes(decodeEntities(text).trim().toLowerCase());
}

export type Disclosure = { summary: string; html: string };

/**
 * Lifts the "AI use" and "Properties" disclosures off the end of a node body.
 * The node page shows them in its one-line "About this node" footer instead
 * of as a callout and a disclosure inside the last section.
 */
function extractAboutBlocks(html: string): { html: string; aiUse: Disclosure | null; properties: Disclosure | null } {
  let aiUse: Disclosure | null = null;
  let properties: Disclosure | null = null;
  // Evidence, Claim, Question and Caveat pages: a foldable `[!info]- AI use: ...` callout.
  html = html.replace(
    /<details class="callout callout-info callout-foldable"><summary class="callout-title">([\s\S]*?)<\/summary><div class="callout-body">([\s\S]*?)<\/div><\/details>/g,
    (m, summary: string, body: string) => {
      const text = decodeEntities(stripTags(summary)).trim();
      if (aiUse || !/^Info: AI use:/.test(text)) return m;
      aiUse = { summary: text.replace(/^Info: AI use:\s*/, ""), html: body };
      return "";
    }
  );
  // Raw `<details class="provenance-quiet">` blocks: Properties on every type, AI use on Source pages.
  html = html.replace(
    /<details class="provenance-quiet">\s*<summary>([\s\S]*?)<\/summary>([\s\S]*?)<\/details>/g,
    (m, summary: string, body: string) => {
      const text = decodeEntities(stripTags(summary)).trim();
      if (!aiUse && /^AI use:/.test(text)) {
        aiUse = { summary: text.replace(/^AI use:\s*/, ""), html: body };
        return "";
      }
      if (!properties && /^Properties\b/.test(text)) {
        properties = { summary: text, html: body };
        return "";
      }
      return m;
    }
  );
  html = html.replace(/<!-- properties-table -->/g, "");
  return { html, aiUse, properties };
}

/**
 * Renders vault markdown to HTML and sanitises the result: the output goes
 * straight into dangerouslySetInnerHTML, and vault pages (and contributed
 * nodes) may contain raw HTML.
 */
export type RenderedNode = {
  html: string;
  toc: TocItem[];
  aiUse: Disclosure | null;
  properties: Disclosure | null;
};

export function renderMarkdown(
  md: string,
  policy: AccordionPolicy = "open",
  procedureBlock = "",
  atAGlanceBlock = "",
  /** The page title; a Claim section that only repeats it is dropped. */
  title = ""
): RenderedNode {
  const out = renderMarkdownUnsanitized(md, policy, procedureBlock, atAGlanceBlock, title);
  const clean = (d: Disclosure | null) => (d ? { summary: d.summary, html: sanitizeRenderedHtml(d.html) } : null);
  return { html: sanitizeRenderedHtml(out.html), toc: out.toc, aiUse: clean(out.aiUse), properties: clean(out.properties) };
}

/** The renderer without the sanitising step; exported only for scripts/check-sanitize.ts. */
/**
 * Section names as readers see them (JP, 2026-12-21: "Papers Claiming", "Refutes Questions", and the same pattern
 * for the rest). The vault keeps its own headings, because build-graph.mjs, reverse_links.py, check_links.py and
 * vault_to_gsheet.py find sections by those names; only the page text changes. Heading ids stay as they were.
 */
export const SECTION_DISPLAY_NAMES: [RegExp, string][] = [
  [/^(?:Key )?Papers Making This Claim$/i, "Papers Claiming"],
  [/^(?:Key )?Papers Asking (?:this )?Question$/i, "Papers Asking"],
  [/^Supports Question\(s\)$/i, "Support Questions"],
  [/^Refutes Question\(s\)$/i, "Refutes Questions"],
  [/^Answers Question\(s\)$/i, "Answers Questions"],
  [/^Supports Claim\(s\)$/i, "Supports Claims"],
  [/^Refutes Claim\(s\)$/i, "Refute Claims"],
];

/** Names that apply on one node type only: an EVD page's "Source" reads "Paper Showing" (JP, 2026-12-21). */
const SECTION_DISPLAY_NAMES_BY_TYPE: Partial<Record<AccordionPolicy, [RegExp, string][]>> = {
  EVD: [[/^Source$/i, "Paper Showing"]],
  // A claim page's "Refutes Question(s)" reads "Answers Questions" (JP, 2026-12-21).
  CLM: [[/^Refutes Question\(s\)$/i, "Answers Questions"]],
};

function displaySectionNames(html: string, policy: AccordionPolicy = "open"): string {
  const names = [...(SECTION_DISPLAY_NAMES_BY_TYPE[policy] ?? []), ...SECTION_DISPLAY_NAMES];
  return html.replace(/(<h([2-4])(?: [^>]*)?>)([\s\S]*?)(<\/h\2>)/g, (m, open: string, _l: string, inner: string, close: string) => {
    const text = stripTags(inner).trim();
    const hit = names.find(([re]) => re.test(text));
    return hit ? `${open}${hit[1]}${close}` : m;
  });
}

export function renderMarkdownUnsanitized(
  md: string,
  policy: AccordionPolicy = "open",
  /** Optional HTML dropped in after the Procedure entry (see insertAfterProcedure). */
  procedureBlock = "",
  /** Optional HTML dropped in before "Methods at a glance" (see insertBeforeAtAGlance). */
  atAGlanceBlock = "",
  title = ""
): RenderedNode {
  if (policy !== "open") md = superscriptCitations(dedupeNodeLinks(md));
  // Papers Claiming, Papers Asking and Paper Showing: one tile per paper, in a grid (JP, 2026-12-21, design B), with
  // no Info box around them.
  if (policy === "CLM" || policy === "QUE")
    md = md.replace(
      /^(#{2,3} (?:Key )?Papers (?:Making This Claim|Asking (?:this )?Question)[^\n]*\n\n?)> ?\[!info\] Papers[^\n]*\n((?:>[^\n]*(?:\n|$))+)/gim,
      (whole: string, head: string, body: string) => {
        const tiles = paperTiles(body);
        return tiles ? head + tiles + "\n\n" : whole;
      }
    );
  // Caveat pages keep their "Source" heading, with the same tiles (JP, 2026-12-21).
  if (policy === "EVD" || policy === "CVT")
    md = md.replace(/^(## Source\n\n)((?:\[[^\]\n]+\]\(\/nodes\/SRC-\d+(?: "[^"\n]*")?\)[ \t]*\n?)+)/m, (whole: string, head: string, body: string) => {
      const tiles = paperTiles(body);
      return tiles ? head + tiles + "\n\n" : whole;
    });
  // Source pages: no horizontal rule after the Caveats section (JP, 2026-12-21: "IT'S UGLY!").
  if (policy === "SRC") md = md.replace(/(^#{2,3} [^\n]*Caveats[^\n]*\n(?:(?!^#{1,2} )[\s\S])*?)^---[ \t]*\n/m, "$1");
  if (policy === "QUE") md = simplifyQuestionMarkdown(md);
  if (policy === "CVT") md = simplifyCaveatMarkdown(md);
  if (policy === "EVD" || policy === "CLM" || policy === "CVT") md = linksOnly(md);
  // Claim pages: no explainer note under Supporting Evidence, Refuting Evidence or Caveats (JP, 2026-12-14).
  if (policy === "CLM") md = md.replace(/^> ?\[!info\] (?:EVDs from the cited paper|Caveats that apply to the evidence under this claim)[^\n]*\n(?:>[^\n]*\n)*\n?/gm, "");
  if (policy === "EVD") {
    md = dropSection(md, /^##\s+Other Notes\s*$/);
    // No explainer notes under Methods, Caveats or Supports Claim(s) (JP, 2026-12-14). The "Methods Context" heading reads
    // "Methods" on the page; it is renamed after rendering because vault_to_gsheet.py and collapseLongQuotes use the vault name.
    md = md
      .replace(/^> ?\[!info\] (?:From the extraction card|Caveats applying to this evidence|Claims this evidence supports)[^\n]*\n(?:>[^\n]*\n)*\n?/gm, "");
  }
  if (policy !== "open") md = dropGroundingCaptions(md);
  const withCallouts = transformCallouts(renderMath(isolateImageLines(md)));
  const parsed = marked.parse(withCallouts, { async: false }) as string;
  // Node pages show AI use and Properties in their footer line; the pipeline page keeps them inline.
  const about = policy === "open" ? { html: parsed, aiUse: null, properties: null } : extractAboutBlocks(parsed);
  const rawHtml = about.html;
  const withMermaid = activateMermaid(rawHtml);
  const withMutedIcons = muteStatusIcons(withMermaid);
  const withFigures = renderFigureEmbeds(withMutedIcons);
  const withCaptions = promoteTableCaptions(withFigures);
  const withFieldLists = nestAtAGlanceDiagram(renderFieldLists(withCaptions));
  const { html, toc } = injectHeadingIds(withFieldLists);
  const withQuotes = insertBeforeAtAGlance(
    insertAfterProcedure(collapseNestedEvidence(collapseLongQuotes(html)), procedureBlock),
    atAGlanceBlock
  );
  const tagged = tagTripodRows(tagAppraisalRows(policy === "open" ? withQuotes : quietNodeLabels(withQuotes)));
  const sectioned =
    policy === "open"
      ? tagged
      : policy === "EVD"
        ? evidenceSwitch(tagged).replace(/(<h2 id="[^"]*">)\s*Methods Context\s*(<\/h2>)/, "$1Methods$2")
        : policy === "QUE"
          ? questionSwitches(promoteSectionH3s(tagged)).replace(
              // Key Papers Asking Question: the papers in columns (JP, 2026-12-14).
              /(<span>Info: Papers<\/span><\/div><div class="callout-body">\s*)<ul>/g,
              '$1<ul class="key-papers">'
            ).replace(
              /<p>No claim answers this question yet\.<\/p>/g,
              `<div class="evd-missing-shot que-no-claim" role="img" aria-label="No claim answers this question yet">${NO_CLAIM_SVG}<span aria-hidden="true">No claim answers this question yet</span></div>`
            )
          : policy === "CLM"
            ? claimSwitches(promoteSectionH3s(tagged), title)
            : policy === "CVT"
              ? caveatSwitches(promoteSectionH3s(tagged))
              : promoteSectionH3s(tagged);
  // Group headings that group_lists.py puts inside long lists (JP, 2026-12-21) get their own small style.
  // On a question page the other papers' "Supported By (Author 2025)" and "Refuted By" H4s keep the heading style.
  const grouped =
    policy === "open"
      ? sectioned
      : sectioned.replace(/<h4([^>]*)>((?:(?!<\/h4>)[\s\S])*)<\/h4>(?=\s*<ul>\s*<li>\s*(?:<p>\s*)?(?:<a [^>]*href="\/nodes\/|<strong>))/g,
          (m, attrs: string, inner: string) =>
            policy === "QUE" && /^\s*(?:Supported By|Refuted By|Also stated as)/.test(inner)
              ? m
              : `<h4${attrs} class="list-group">${inner}</h4>`);
  const wrapped = displaySectionNames(wrapAccordionSections(grouped, openPredicate(policy), {
  }), policy);
  return {
    html: wrapped,
    // Node pages read the outline off the final page, after H3 promotion and the dropped Claim section.
    toc: policy === "open" ? flattenSectionToc(toc) : tocFromHtml(wrapped),
    aiUse: about.aiUse,
    properties: about.properties,
  };
}

/** The three appraisal tables that live in the right sidebar instead of the article (JP, 2026-12-13). */
export const RAIL_TABLE_IDS = ["quality-signals", "quality-appraisal", "tripod-llm-reporting"];

export type RailTable = { id: string; title: string; html: string };

/**
 * Cuts the "Quality signals", "Quality appraisal" and "TRIPOD-LLM reporting"
 * sections out of a rendered Source page and returns them separately, so the
 * page can show them in the right sidebar. Works on wrapAccordionSections'
 * output and counts nested <details> to find each section's end.
 */
export function splitRailTables(html: string): { html: string; tables: RailTable[] } {
  const tables: RailTable[] = [];
  let out = html;
  for (const id of RAIL_TABLE_IDS) {
    const head = new RegExp(`<details class="accordion-section"(?: open)?><summary><h2 id="${id}">([\\s\\S]*?)</h2></summary><div class="accordion-body">`);
    const m = head.exec(out);
    if (!m) continue;
    const start = m.index;
    const tag = /<details\b|<\/details>/g;
    tag.lastIndex = start + 1;
    let depth = 1;
    let end = -1;
    for (let t = tag.exec(out); t; t = tag.exec(out)) {
      depth += t[0] === "</details>" ? -1 : 1;
      if (depth === 0) {
        end = t.index + "</details>".length;
        break;
      }
    }
    if (end < 0) continue;
    const body = out.slice(start + m[0].length, end - "</div></details>".length);
    tables.push({ id, title: stripTags(m[1]).trim(), html: body });
    out = out.slice(0, start) + out.slice(end);
  }
  return { html: out, tables };
}
