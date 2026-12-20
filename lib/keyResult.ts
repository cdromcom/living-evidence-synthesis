/**
 * The headline number of an evidence node, read from its "## Evidence" paragraph (design review
 * fix 6, 2026-12-20): results such as "weighted kappa = 0.17; 95% CI: 0.02 to 0.32" were buried in
 * prose. The pipeline writes the first sentence of the Evidence section in the form
 * "<metric> = <value> (95% CI <low> to <high>)" (Skill.md, "Evidence: state the effect size first"),
 * so this finds it; an EVD without a recognisable number simply shows no stat.
 */
export type KeyResult = {
  metric: string;
  value: number;
  display: string;
  percent: boolean;
  ciLow: number | null;
  ciHigh: number | null;
};

const NUM = String.raw`[-−–]?\d+(?:\.\d+)?`;
const METRIC = String.raw`(weighted kappa|Cohen[’']s kappa|Fleiss[’'] kappa|kappa|κ|balanced accuracy|accuracy|macro[- ]F1|micro[- ]F1|F1(?:[- ]score)?|AUROC|AUC|sensitivity|specificity|precision|recall|ICC|Spearman[’']s ρ|Pearson[’']s r|correlation|percent agreement|agreement)`;
const PATTERN = new RegExp(
  `${METRIC}(?:\\s*\\([^)]{0,30}\\))?\\s*(?:=|of|was|reached|:)\\s*(${NUM})(%?)(?:[^.]{0,40}?95%\\s*CI[:,]?\\s*(${NUM})%?\\s*(?:to|–|-|,)\\s*(${NUM})%?)?`,
  "i"
);

const toNum = (s: string) => parseFloat(s.replace(/[−–]/g, "-"));

function evidenceSection(body: string): string {
  const i = body.indexOf("## Evidence");
  if (i < 0) return "";
  const j = body.indexOf("\n## ", i + 5);
  return body
    .slice(i, j > 0 ? j : undefined)
    .replace(/^>.*$/gm, "") // quotes and callouts are the paper's words, not the node's result
    .replace(/<[^>]+>/g, "");
}

export function extractKeyResult(bodyMarkdown: string): KeyResult | null {
  const m = PATTERN.exec(evidenceSection(bodyMarkdown));
  if (!m) return null;
  const [, rawMetric, rawValue, pct, lo, hi] = m;
  const metric = rawMetric.replace(/’/g, "'");
  // "agreement" alone is only a result when it is a percentage.
  if (/^(percent )?agreement$/i.test(metric) && !pct) return null;
  const value = toNum(rawValue);
  if (!Number.isFinite(value)) return null;
  return {
    metric: metric.charAt(0).toUpperCase() + metric.slice(1),
    value,
    display: `${rawValue.replace(/[−–]/g, "−")}${pct}`,
    percent: pct === "%",
    ciLow: lo !== undefined ? toNum(lo) : null,
    ciHigh: hi !== undefined ? toNum(hi) : null,
  };
}
