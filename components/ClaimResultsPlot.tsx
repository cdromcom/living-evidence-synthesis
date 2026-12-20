import Link from "next/link";
import type { KeyResult } from "@/lib/keyResult";

export type ClaimResultRow = { id: string; title: string; stance: "supports" | "refutes"; result: KeyResult };

const fmt = (n: number) => String(n).replace("-", "−");

/**
 * The claim's evidence as one dot plot (design review fix 6, 2026-12-20): CLM-096 listed 18 kappa
 * values (3 prompts × 6 bias domains) as bullets, a grid read as a list. Rows that share the most
 * common metric are drawn on one axis, with 95% intervals where the evidence reports them, so the
 * claim's case shows at a glance. Shown only when three or more rows share a metric.
 */
export default function ClaimResultsPlot({ rows }: { rows: ClaimResultRow[] }) {
  const byMetric = new Map<string, ClaimResultRow[]>();
  for (const r of rows) {
    const key = `${r.result.metric.toLowerCase()}|${r.result.percent}`;
    byMetric.set(key, [...(byMetric.get(key) ?? []), r]);
  }
  const shared = [...byMetric.values()].sort((a, b) => b.length - a.length)[0];
  if (!shared || shared.length < 3) return null;
  const percent = shared[0].result.percent;
  const values = shared.flatMap((r) => [r.result.value, r.result.ciLow ?? r.result.value, r.result.ciHigh ?? r.result.value]);
  const lo = percent ? 0 : Math.min(0, Math.floor(Math.min(...values) * 10) / 10);
  const hi = percent ? 100 : Math.max(1, Math.ceil(Math.max(...values) * 10) / 10);
  const x = (v: number) => `${((v - lo) / (hi - lo)) * 100}%`;
  const ticks = percent ? [0, 25, 50, 75, 100] : Array.from({ length: Math.round((hi - lo) / 0.25) + 1 }, (_, i) => +(lo + i * 0.25).toFixed(2));
  const sorted = [...shared].sort((a, b) => a.title.localeCompare(b.title));
  const others = rows.length - shared.length;

  return (
    <section className="mt-6 max-w-3xl" aria-labelledby="claim-results-heading">
      <h2 id="claim-results-heading" className="text-sm font-semibold">
        Results at a glance: {shared[0].result.metric}
        {percent ? " (%)" : ""}, {shared.length} evidence items
      </h2>
      <table className="mt-2 w-full border-collapse text-sm">
        <caption className="sr-only">
          {shared[0].result.metric} reported by each evidence item for this claim, with 95% intervals where reported
        </caption>
        <thead className="sr-only">
          <tr>
            <th scope="col">Evidence</th>
            <th scope="col">Value</th>
            <th scope="col">Plot</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((r) => (
            <tr key={r.id} className="border-t border-border/60">
              <th scope="row" className="w-[45%] py-1.5 pr-3 text-left font-normal">
                <Link href={`/nodes/${r.id}`} className="link-quiet line-clamp-1" title={r.title}>
                  {r.title}
                </Link>
              </th>
              <td className="w-16 py-1.5 pr-3 text-right tabular-nums">
                {r.result.display}
                {r.stance === "refutes" && <span className="sr-only"> (refutes)</span>}
              </td>
              <td className="py-1.5" aria-hidden>
                <div className="relative h-4">
                  <div className="absolute inset-x-0 top-1/2 h-px bg-border" />
                  {r.result.ciLow !== null && r.result.ciHigh !== null && (
                    <div
                      className="absolute top-1/2 h-[2px] -translate-y-1/2 bg-muted-ink/70"
                      style={{ left: x(r.result.ciLow), width: `calc(${x(r.result.ciHigh)} - ${x(r.result.ciLow)})` }}
                    />
                  )}
                  <div
                    className={`absolute top-1/2 h-2.5 w-2.5 -translate-x-1/2 -translate-y-1/2 rounded-full ${
                      r.stance === "refutes" ? "border-2 border-ink bg-paper" : "bg-ink"
                    }`}
                    style={{ left: x(r.result.value) }}
                  />
                </div>
              </td>
            </tr>
          ))}
          <tr aria-hidden>
            <td />
            <td />
            <td className="relative h-5">
              {ticks.map((t) => (
                <span key={t} className="absolute top-1 -translate-x-1/2 text-xs tabular-nums text-muted-ink" style={{ left: x(t) }}>
                  {fmt(t)}
                </span>
              ))}
            </td>
          </tr>
        </tbody>
      </table>
      <p className="mt-2 text-xs text-muted-ink">
        Filled dots support the claim, hollow dots refute it; lines are 95% intervals where the paper reports them.
        {others > 0 ? ` ${others} other evidence ${others === 1 ? "item reports" : "items report"} a different measure and ${others === 1 ? "is" : "are"} listed below.` : ""}
      </p>
    </section>
  );
}
