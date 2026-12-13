import { getCurationStatusMatrix, NODE_TYPE_ORDER } from "@/lib/data";
import { NODE_TYPE_BG_CLASS, VERDICT_VOCAB } from "@/lib/ui";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import LiveReviewPanel from "@/components/LiveReviewPanel";

export const metadata = {
  title: "Review — Living Evidence Synthesis",
  description:
    "Curation status across the corpus and live reviewer verdicts on node accuracy, selection relevancy, fidelity, grounding and error types.",
};

export default function ReviewPage() {
  const matrix = getCurationStatusMatrix();
  // One shared scale for every bar, so 410 is drawn longer than 50.
  const maxCount = Math.max(1, ...NODE_TYPE_ORDER.flatMap((t) => Object.values(matrix[t])));
  const allStatuses = Array.from(
    new Set(NODE_TYPE_ORDER.flatMap((t) => Object.keys(matrix[t])))
  ).sort();

  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-5xl px-4 py-10 sm:px-6">
      <h1 className="text-2xl font-semibold">Review status</h1>
      <p className="mt-1 max-w-[65ch] text-sm text-muted-ink">
        Curation status across the corpus (frozen at the last vault export),
        plus live, sign-in-gated accuracy verdicts submitted by reviewers.
      </p>

      <section className="mt-8">
        <h2 className="text-sm font-semibold text-muted-ink">
          Live review submissions
        </h2>
        <LiveReviewPanel />
      </section>

      <section className="mt-10">
        <h2 className="text-sm font-semibold text-muted-ink">
          Curation status by node type
        </h2>
        <div className="mt-3 overflow-x-auto rounded-lg border border-border" tabIndex={0} role="region" aria-label="Curation status table">
          <table className="w-full min-w-[560px] border-collapse text-sm">
            <caption className="sr-only">Number of nodes by type and curation status</caption>
            <thead>
              <tr className="bg-muted-surface">
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Type
                </th>
                {allStatuses.map((s) => (
                  <th
                    scope="col"
                    key={s}
                    className="p-3 text-left text-xs font-semibold text-muted-ink"
                  >
                    {s}
                  </th>
                ))}
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Total
                </th>
              </tr>
            </thead>
            <tbody>
              {NODE_TYPE_ORDER.map((t) => {
                const row = matrix[t];
                const total = Object.values(row).reduce((a, b) => a + b, 0);
                return (
                  <tr key={t} className="border-t border-border">
                    <th scope="row" className="p-3 text-left font-normal">
                      <NodeTypeBadge type={t} />
                    </th>
                    {allStatuses.map((s) => {
                      const count = row[s] || 0;
                      const pct = (count / maxCount) * 100;
                      return (
                        <td key={s} className="p-3">
                          {count > 0 ? (
                            <div className="flex items-center gap-2">
                              <div className="mono w-6 text-right text-xs">
                                {count}
                              </div>
                              <div className="h-2 w-40 overflow-hidden rounded-full bg-muted-surface">
                                <div
                                  className={`h-full ${NODE_TYPE_BG_CLASS[t]}`}
                                  style={{ width: `${pct}%` }}
                                />
                              </div>
                            </div>
                          ) : (
                            <span className="text-xs text-muted-ink">—</span>
                          )}
                        </td>
                      );
                    })}
                    <td className="mono p-3 text-sm font-semibold">{total}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </section>

      <section className="mt-10">
        <h2 className="text-sm font-semibold text-muted-ink">
          Review verdict vocabulary
        </h2>
        <p className="mt-1 max-w-[65ch] text-sm text-muted-ink">
          The spec’s five-state vocabulary for human review of
          AI-proposed discourse-node content — extended with two
          severity-graded Edit states — the same options offered on each
          node’s review form above. The form also offers the accuracy
          review categories: selection relevancy, fidelity, quote grounding,
          table or figure grounding, and seven error types.
        </p>
        <ul className="mt-4 space-y-2">
          {VERDICT_VOCAB.map((v) => (
            <li
              key={v.key}
              className="flex items-start gap-3 rounded-lg border border-border bg-card p-3.5"
            >
              <span
                className="mono flex h-7 w-7 shrink-0 items-center justify-center rounded-full text-sm font-semibold"
                aria-hidden
                style={{ backgroundColor: v.color, color: v.textColor }}
              >
                {v.symbol}
              </span>
              <div>
                <div className="text-sm font-semibold">{v.label}</div>
                <div className="text-sm text-muted-ink">{v.description}</div>
              </div>
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}
