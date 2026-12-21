import Link from "next/link";
import type { KeyResult } from "@/lib/keyResult";
import { splitTier } from "@/lib/dgLabel";
import PlotMedia from "./PlotMedia";

export type ClaimResultRow = { id: string; title: string; stance: "supports" | "refutes"; result: KeyResult };

const fmt = (n: number) => String(n).replace("-", "−");

/** "Weighted kappa" -> "weighted kappa", "Accuracy" -> "accuracy"; names and acronyms keep their case (Cohen's kappa, F1, AUROC). */
const metricName = (m: string) => (/^[A-Z][a-z]/.test(m) && !/^(Cohen|Fleiss|Spearman|Pearson)/.test(m) ? m[0].toLowerCase() + m.slice(1) : m);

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

function Panel({ rows, heading }: { rows: ClaimResultRow[]; heading: string | null }) {
  const percent = rows[0].result.percent;
  const values = rows.flatMap((r) => [r.result.value, r.result.ciLow ?? r.result.value, r.result.ciHigh ?? r.result.value]);
  const lo = percent ? 0 : Math.min(0, ...values);
  const hi = percent ? 100 : Math.max(...values) <= 1 ? 1 : Math.max(...values);
  const ticks = niceTicks(lo, hi);
  const a = ticks[0];
  const b = ticks[ticks.length - 1];
  const x = (v: number) => `${((v - a) / (b - a)) * 100}%`;
  const labels = fullLabels(rows);
  const sorted = [...rows].sort((p, q) => (labels.get(p.id) ?? "").localeCompare(labels.get(q.id) ?? ""));
  const metric = `${metricName(rows[0].result.metric)}${percent ? " (%)" : ""}`;

  return (
    <div className="mt-3">
      {heading && (
        <p className="text-xs font-semibold text-muted-ink">
          {heading} · k = {rows.length}
        </p>
      )}
      {/* Never a scroll bar (JP, 2026-12-20): the full statement stays on one line where there is room (lg),
          wraps where there isn't, and on a phone each row stacks the statement above its dot and interval. */}
      <div className="mt-1 pb-6">
      <table className="w-full border-collapse text-sm">
        <caption className="sr-only">{metric} for each evidence item, with 95% intervals where reported</caption>
        <thead className="sr-only">
          <tr>
            <th scope="col">Evidence</th>
            <th scope="col">Result</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((r) => (
            <tr key={r.id} className="border-t border-border/60 max-sm:flex max-sm:flex-col">
              <th scope="row" className="py-1.5 pr-4 text-left align-middle font-normal leading-snug lg:whitespace-nowrap max-sm:block max-sm:pb-0">
                <Link href={`/nodes/${r.id}`} className="link-quiet">
                  {labels.get(r.id)}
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
                    className="pointer-events-none absolute top-full z-20 mt-1 hidden -translate-x-1/2 whitespace-nowrap rounded-md border border-border bg-card px-2 py-1 text-xs text-ink shadow-sm group-hover:block group-focus-visible:block"
                    style={{ left: x(r.result.value) }}
                  >
                    <span className="font-semibold tabular-nums">{valueText(r)}</span>
                    <span className="text-muted-ink">
                      {" "}· {r.stance === "refutes" ? "○ refutes" : "● supports"} the claim
                      {r.result.ciLow !== null ? " · line: 95% CI" : ""}
                    </span>
                  </div>
                </div>
              </td>
            </tr>
          ))}
          <tr aria-hidden className="max-sm:flex max-sm:flex-col">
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
 * Forest-and-trees plot (JP, 2026-12-20): every evidence item's own result for the claim, one dot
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
      <h2 id="claim-results-heading" className="text-sm font-semibold">
        Forest-and-trees plot (k = {rows.length} EVDs, {single ? label(panels[0]) : `${panels.length} metrics`})
      </h2>
      {/* Copy, Download and Full screen, icons only, as on the page's tables and screenshots (JP, 2026-12-20). */}
      <PlotMedia>
        {panels.map((g) => (
          <Panel key={label(g)} rows={g} heading={single ? null : label(g)} />
        ))}
      </PlotMedia>
    </section>
  );
}
