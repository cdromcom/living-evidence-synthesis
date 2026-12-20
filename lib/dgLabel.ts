/**
 * Quiet node labels (JP, 2026-12-20): readers see a node's words, not its machinery. The node ID
 * (EVD-490), the pipeline key (E-F1) and the Primary/Secondary tier are not shown, and links show
 * no hover preview at all ("Users can always click the links"). The hidden part stays in the DOM
 * for screen readers in a visually hidden `.dg-prefix`.
 */
const TIER = /^(Primary|Secondary|Tertiary):\s+/;

export function splitTier(title: string): { tier: string | null; text: string } {
  const m = TIER.exec(title);
  return m ? { tier: m[1], text: title.slice(m[0].length) } : { tier: null, text: title };
}

// "EVD E-F1 · Primary: ", "CLM C-C2a - ", "QUE Q-Q1 - ", "CVT V-V4 - " at the start of a link's text.
const LINK_PREFIX = /^((?:QUE|CLM|EVD|CVT) [A-Z]-[A-Z]\d+[a-z]?)(?: ·| -)\s+(?:(Primary|Secondary|Tertiary):\s+)?/;

/** Rewrites rendered node links and "Primary: …" bold items: prefix visually hidden, no title tooltip. */
export function quietNodeLabels(html: string): string {
  const links = html.replace(/<a href="(\/nodes\/[A-Z]{3}-\d{3})"([^>]*)>([^<]*)<\/a>/g, (_all, href, attrs: string, text: string) => {
    const rest = attrs.replace(/\s*title="[^"]*"/, "");
    const m = LINK_PREFIX.exec(text);
    if (!m) return `<a href="${href}"${rest}>${text}</a>`;
    return `<a href="${href}"${rest}><span class="dg-prefix">${m[0]}</span>${text.slice(m[0].length)}</a>`;
  });
  return links.replace(/<strong>(Primary|Secondary|Tertiary): /g, (_, tier) => `<strong><span class="dg-prefix">${tier}: </span>`);
}
