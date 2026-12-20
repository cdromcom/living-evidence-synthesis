import type { KeyResult } from "@/lib/keyResult";

/** The evidence node's headline number, set as a stat rather than left in the paragraph (design review fix 6, 2026-12-20). */
export default function KeyResultStat({ result }: { result: KeyResult }) {
  return (
    <div className="mt-4 inline-flex flex-wrap items-baseline gap-x-3 gap-y-1 rounded-lg border border-border bg-card px-4 py-3">
      <span className="font-heading text-[2rem] font-semibold leading-none tabular-nums">{result.display}</span>
      <span className="text-sm text-muted-ink">
        {result.metric}
        {result.ciLow !== null && result.ciHigh !== null && (
          <>
            {" "}
            · 95% CI <span className="tabular-nums">{fmt(result.ciLow)}</span> to <span className="tabular-nums">{fmt(result.ciHigh)}</span>
            {result.percent ? "%" : ""}
          </>
        )}
      </span>
    </div>
  );
}

const fmt = (n: number) => String(n).replace("-", "−");
