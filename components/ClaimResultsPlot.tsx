import Link from "next/link";
import type { KeyResult } from "@/lib/keyResult";
import { splitTier } from "@/lib/dgLabel";
import PlotMedia from "./PlotMedia";

export type ClaimResultRow = { id: string; title: string; stance: "supports" | "refutes"; result: KeyResult };

const fmt = (n: number) => String(n).replace("-", "−");

/** "Weighted kappa" -> "weighted kappa", "Accuracy" -> "accuracy"; names and acronyms keep their case (Cohen's kappa, F1, AUROC). */
const metricName = (m: string) =>
  (/^[A-Z][a-z]/.test(m) && !/^(Cohen|Fleiss|Spearman|Pearson|Krippendorff|Gwet|Kendall|Matthews)/.test(m) ? m[0].toLowerCase() + m.slice(1) : m)
    .replace(/\b(Kappa|Score|Accuracy|Agreement)\b/g, (w) => w.toLowerCase())
    .replace(/^f1\b/, "F1");

/** The value with its interval, for the hover card and screen readers. */
const valueText = (r: ClaimResultRow) =>
  `${r.result.display}${r.result.ciLow !== null && r.result.ciHigh !== null ? ` (95% CI ${fmt(r.result.ciLow)} to ${fmt(r.result.ciHigh)})` : ""}`;

/** About five or six round ticks between lo and hi. */
function niceTicks(lo: number, hi: number): number[] {
  const raw = (hi - lo) / 5 || 1;
  const mag = 10 ** Math.floor(Math.log10(raw));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= raw) ?? raw;
  const out: number[] = [];
  for (let t = Math.floor(lo / step) * step; t <= hi + step * 1e-6; t += step) out.push(+t.toFixed(6));
  if (out[out.length - 1] < hi) out.push(+(out[out.length - 1] + step).toFixed(6));
  return out;
}

/** Row labels: the full evidence statement without its Primary/Secondary tier (JP, 2026-12-20: no shortened labels). */
function fullLabels(rows: ClaimResultRow[]): Map<string, string> {
  return new Map(rows.map((r) => [r.id, splitTier(r.title).text]));
}

/**
 * Rows grouped by the condition their statements start with ("Maximal prompt: ...") when two or more
 * share it (JP, 2026-12-21: group by prompt type to shorten column 1). The shared prefix becomes a small
 * group heading and each row keeps only the rest. Rows with no shared prefix sit in one unnamed group.
 */
function groupRows(rows: ClaimResultRow[], labels: Map<string, string>) {
  const prefix = (r: ClaimResultRow) => {
    const t = labels.get(r.id) ?? "";
    const i = t.indexOf(": ");
    return i > 0 && i <= 40 ? t.slice(0, i) : "";
  };
  const count = new Map<string, number>();
  for (const r of rows) count.set(prefix(r), (count.get(prefix(r)) ?? 0) + 1);
  const groups = new Map<string, { row: ClaimResultRow; label: string }[]>();
  for (const r of rows) {
    const p = prefix(r);
    const key = p && (count.get(p) ?? 0) >= 2 ? p : "";
    const full = labels.get(r.id) ?? "";
    const label = key ? full.slice(key.length + 2) : full;
    groups.set(key, [...(groups.get(key) ?? []), { row: r, label: label.charAt(0).toUpperCase() + label.slice(1) }]);
  }
  return [...groups.entries()]
    .sort(([a], [b]) => (a === "" ? 1 : b === "" ? -1 : a.localeCompare(b)))
    .map(([name, items]) => ({ name, items: items.sort((p, q) => p.label.localeCompare(q.label)) }));
}

function Panel({ rows }: { rows: ClaimResultRow[] }) {
  const percent = rows[0].result.percent;
  const values = rows.flatMap((r) => [r.result.value, r.result.ciLow ?? r.result.value, r.result.ciHigh ?? r.result.value]);
  const lo = percent ? 0 : Math.min(0, ...values);
  const hi = percent ? 100 : Math.max(...values) <= 1 ? 1 : Math.max(...values);
  const ticks = niceTicks(lo, hi);
  const a = ticks[0];
  const b = ticks[ticks.length - 1];
  const x = (v: number) => `${((v - a) / (b - a)) * 100}%`;
  const labels = fullLabels(rows);
  const groups = groupRows(rows, labels);
  const metric = `${metricName(rows[0].result.metric)}${percent ? " (%)" : ""}`;
  // A short title above each plot, in lower case and upright, that names the metric and how rows are grouped
  // (JP, 2026-12-21: "brief, legible (non-italicized) titles in lowercase indicating the grouping rule/type").
  const named = groups.filter((g) => g.name);
  const lastWords = new Set(named.map((g) => g.name.trim().split(/\s+/).pop()!.toLowerCase()));
  const rule = named.length === 0 ? "" : lastWords.size === 1 ? `grouped by ${[...lastWords][0]}` : "grouped by condition";
  // Lower case except names and abbreviations: "Cohen's kappa", "F1 score", "weighted kappa" (JP, 2026-12-21).
  const title = rule ? `${metric}, ${rule}` : metric;

  return (
    <div className="mt-4">
      {/* PlotMedia shows a copy of this title in the toolbar row, level with the icons; this one stays for screen readers. */}
      <p data-plot-title className="sr-only">{title}</p>
      {/* Never a scroll bar (JP, 2026-12-20): the full statement stays on one line where there is room (lg),
          wraps where there isn't, and on a phone each row stacks the statement above its dot and interval. */}
      <div className="mt-1 pb-6">
      {/* A rule above the rows and one below them, no lines between rows; the scale sits under the bottom rule. No
          note or axis-label footer: the metric is in the title and in each dot's hover note (JP, 2026-12-21). */}
      <table className="plot-table w-full border-collapse text-sm">
        <caption className="sr-only">{metric} for each evidence item, with 95% intervals where reported</caption>
        <thead className="sr-only">
          <tr>
            <th scope="col">Evidence</th>
            <th scope="col">Result</th>
          </tr>
        </thead>
        <tbody className="border-y border-[var(--apa-rule)]">
          {groups.flatMap((g) => [
            g.name ? (
              <tr key={`g-${g.name}`}>
                <th scope="colgroup" colSpan={2} className="group-label pb-0.5 pt-3 text-left">
                  {g.name}
                </th>
              </tr>
            ) : null,
            ...g.items.map(({ row: r, label }) => (
            <tr key={r.id} className="max-sm:flex max-sm:flex-col">
              <th scope="row" className="py-1.5 pr-4 text-left align-middle font-normal leading-snug lg:whitespace-nowrap max-sm:block max-sm:pb-0">
                <Link href={`/nodes/${r.id}`} className="link-quiet">
                  {g.name ? <span className="sr-only">{g.name}: </span> : null}
                  {label}
                </Link>
              </th>
              <td className="w-full min-w-[9rem] py-1.5 align-middle max-sm:block">
                {/* No line across the row (JP, 2026-12-20: no moiré), only the dot and its interval.
                    Hover or focus shows the value, the stance and what the line means. */}
                <div tabIndex={0} className="group relative h-5 rounded outline-none focus-visible:ring-2 focus-visible:ring-forest">
                  <span className="sr-only">
                    {valueText(r)}, {r.stance === "refutes" ? "refutes" : "supports"} the claim
                  </span>
                  {r.result.ciLow !== null && r.result.ciHigh !== null && (
                    <div
                      aria-hidden
                      className="absolute top-1/2 h-[2px] -translate-y-1/2 bg-muted-ink/70"
                      style={{ left: x(r.result.ciLow), width: `calc(${x(r.result.ciHigh)} - ${x(r.result.ciLow)})` }}
                    />
                  )}
                  <div
                    aria-hidden
                    className={`absolute top-1/2 h-2.5 w-2.5 -translate-x-1/2 -translate-y-1/2 rounded-full ${
                      r.stance === "refutes" ? "border-2 border-ink bg-paper" : "bg-ink"
                    }`}
                    style={{ left: x(r.result.value) }}
                  />
                  <div
                    aria-hidden
                    className="pointer-events-none absolute top-full z-20 mt-1 hidden -translate-x-1/2 whitespace-nowrap rounded-md border border-border bg-card px-2.5 py-1.5 text-xs leading-snug text-ink shadow-sm group-hover:block group-focus-visible:block"
                    style={{ left: x(r.result.value) }}
                  >
                    {/* One fact per line (JP, 2026-12-21: stacked, not side by side). Practical Typography: true minus
                        signs, an en dash for the interval, tabular figures. */}
                    <span className="block font-semibold tabular-nums">{r.result.display.replace(/-/g, "−")}</span>
                    {r.result.ciLow !== null && r.result.ciHigh !== null && (
                      <span className="block tabular-nums text-muted-ink">
                        95% CI {fmt(r.result.ciLow)}–{fmt(r.result.ciHigh)}
                      </span>
                    )}
                    <span className="block text-muted-ink">{metric.charAt(0).toUpperCase() + metric.slice(1)}</span>
                    <span className="block text-muted-ink">{r.stance === "refutes" ? "○ Refutes" : "● Supports"} the claim</span>
                  </div>
                </div>
              </td>
            </tr>
            )),
          ])}
        </tbody>
        <tbody aria-hidden>
          <tr className="max-sm:flex max-sm:flex-col">
            <td className="max-sm:hidden" />
            <td className="relative h-5 max-sm:block">
              {ticks.map((t) => (
                <span key={t} className="absolute top-1 -translate-x-1/2 text-xs tabular-nums text-muted-ink" style={{ left: x(t) }}>
                  {fmt(t)}
                </span>
              ))}
            </td>
          </tr>
        </tbody>
      </table>
      </div>
    </div>
  );
}

/**
 * Synthesis plot (named "forest-and-trees" on 2026-12-20, renamed by JP on 2026-12-21): every evidence item's own result for the claim, one dot
 * each, so a reader sees the trees (each study's number and interval) and the forest (where they
 * fall together). Deliberately no pooled estimate: this is not a meta-analysis. Items that report
 * different metrics get one panel per metric on its own axis. Shown when three or more evidence
 * items report a number.
 */
export default function ClaimResultsPlot({ rows }: { rows: ClaimResultRow[] }) {
  if (rows.length < 3) return null;
  const byMetric = new Map<string, ClaimResultRow[]>();
  for (const r of rows) {
    const key = `${r.result.metric.toLowerCase()}|${r.result.percent}`;
    byMetric.set(key, [...(byMetric.get(key) ?? []), r]);
  }
  const panels = [...byMetric.values()].sort((a, b) => b.length - a.length);
  const single = panels.length === 1;
  const label = (g: ClaimResultRow[]) => `${metricName(g[0].result.metric)}${g[0].result.percent ? " (%)" : ""}`;

  return (
    <section className="mt-6" aria-labelledby="claim-results-heading">
      {/* No long heading, "Figure" label or note. The full name stays for screen readers only, as "Synthesis plot:
          k = N EVDs, metric"; each panel shows its own short lowercase title (JP, 2026-12-21). */}
      <h2 id="claim-results-heading" className="sr-only">
        Synthesis plot: k = {rows.length} EVDs, {single ? label(panels[0]) : `${panels.length} metrics`}
      </h2>
      {/* Copy, Download and Full screen, icons only, as on the page's tables and screenshots (JP, 2026-12-20). */}
      <PlotMedia>
        {panels.map((g) => (
          <Panel key={label(g)} rows={g} />
        ))}
      </PlotMedia>
    </section>
  );
}
