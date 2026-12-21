// Citation patterns shared by the page renderer (lib/markdown.ts) and the graph preview (components/GraphExplorer.tsx).
// Every citation on LIVES is a superscript number with the citation on hover; these patterns find the bracketed ones
// that still need converting (JP, 2026-12-21). No Node-only imports here: the graph preview runs in the browser.

const CIT_NAME = String.raw`(?!(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|January|February|March|April|June|July|August|September|October|November|December|Spring|Summer|Fall|Autumn|Winter)\b)(?:[A-Z][A-Za-z'’\-]+|[A-Z]{2,})`;
// "Smith, 2020", "Smith et al. 2020", "Smith & Lee, 2020": a bare "MIDL 2026" or "Jul 2026" is a venue or a date, not a citation.
const CIT = String.raw`(?:${CIT_NAME}(?: et al\.| (?:&|and) ${CIT_NAME}),?|${CIT_NAME},) (?:19|20)\d{2}[a-z]?(?:, [^()\n;]{1,80})?`;
// A locator in brackets is a citation too: "(Table 2, p. 4)", "(Section 3.1, p. 5)", "(p. 8)", "(Appendix E)".
const LOC = String.raw`(?:(?:Tables?|Figures?|Fig\.|Sections?|Sec\.|Appendix|Box|Supplementary (?:Table|Figure|Material|Appendix))\s[^()\n]{1,60}?|pp?\. \d+(?:[–-]\d+)?)`;
export const PAREN_CITE = new RegExp(String.raw`\s?\(((?:${CIT}|${LOC})(?:; (?:${CIT}|${LOC}))*)\)`, "g");
// A node link whose words end in a locator: the locator leaves the link and becomes a marker after it.
export const LINK_LOC = new RegExp(String.raw`\[([^\]\n]*?)\s\((${LOC})\)\](\(\/nodes\/[A-Z]{3}-\d+(?: "[^"\n]*")?\))`, "g");


/** Character ranges of a line that are not running text: link targets and titles, inline code, HTML tags, and the
 *  words inside a quotation (straight or curly quote marks), where brackets are the paper's own text. */
function protectedRanges(line: string): Array<[number, number]> {
  const out: Array<[number, number]> = [];
  const add = (re: RegExp) => { for (const m of line.matchAll(re)) out.push([m.index!, m.index! + m[0].length]); };
  add(/\]\([^()\s]*(?:\s+"(?:[^"\\\n]|\\.)*")?\)/g); // link targets, with any "title" (which may hold brackets)
  add(/\]\([^)\n]*\)/g);          // any other link target
  add(/`[^`\n]*`/g);                 // inline code
  add(/<[^>\n]*>/g);                 // HTML tags and their attributes (data-cite="...")
  // Quotations: mask the open parts first so a quote mark inside a link title or a tag isn't counted.
  const masked = [...line].map((ch, i) => (out.some(([x, y]) => i >= x && i < y) ? " " : ch)).join("");
  for (const m of masked.matchAll(/“[^”\n]*”/g)) out.push([m.index!, m.index! + m[0].length]);
  for (const m of masked.matchAll(/(^|[\s(\[*_>:])"[^"\n]{3,}?"(?=$|[\s).,;:!?\]*_<])/g)) {
    const start = m.index! + m[1].length;
    out.push([start, m.index! + m[0].length]);
  }
  return out;
}

/**
 * Citations are superscript numbers with the citation on hover, never "(Author et al. 2026, p. 5)" in the text
 * (JP, 2026-12-21). The vault often writes them in brackets, after a quote or after a framework name; this turns each
 * bracketed author-year citation outside headings, and outside the words of a quote, into the same <span class="cite">
 * the extraction writes, and then numbers every marker on the page in reading order.
 */
export function superscriptCitations(md: string): string {
  let n = Math.max(0, ...[...md.matchAll(/class="cite"[^>]*>(\d+)<\/span>/g)].map((m) => Number(m[1])));
  let fenced = false;
  let k = 0;
  return md
    .split("\n")
    .map((line) => {
      if (/^\s*(```|~~~)/.test(line)) { fenced = !fenced; return line; }
      if (fenced || /^\s*#/.test(line)) return line;
      line = line.replace(LINK_LOC, (_m: string, words: string, loc: string, target: string) => {
        n += 1;
        return `[${words}]${target}<span class="cite" data-cite="${loc.replace(/"/g, "&quot;")}">${n}</span>`;
      });
      const guard = protectedRanges(line);
      return line.replace(PAREN_CITE, (m: string, inner: string, at: number) => {
        const end = at + m.length;
        if (guard.some(([x, y]) => at < y && end > x)) return m;
        n += 1;
        return `<span class="cite" data-cite="${inner.replace(/"/g, "&quot;")}">${n}</span>`;
      });
    })
    .join("\n")
    .replace(/(<span class="cite"[^>]*>)\d+(<\/span>)/g, (_m: string, a: string, b: string) => `${a}${++k}${b}`);
}

