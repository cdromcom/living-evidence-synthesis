import ScaleTooltip from "@/components/ScaleTooltip";
import { TRUTH_VALUE_SCALE } from "@/lib/scales";

const TONE = {
  high: "border-emerald-600 text-emerald-700 dark:text-dark-success",
  medium: "border-amber-500 text-amber-700 dark:text-dark-attention",
  low: "border-red-600 text-red-700 dark:text-dark-danger",
} as const;

const BAR_COLOR = {
  high: "bg-emerald-600",
  medium: "bg-amber-500",
  low: "bg-red-600",
} as const;

function bandFor(v: number): keyof typeof TONE {
  if (v >= 0.66) return "high";
  if (v >= 0.33) return "medium";
  return "low";
}

/**
 * Weighted Evidence for a claim (the TruthValue property). Every claim starts at 0.5, which is
 * a default, not a measurement, so until a person rates the claim (TruthValueRatedBy is set)
 * the page shows a grey "Not rated yet" pill instead of a 50% bar (design review fix 5, 2026-12-20).
 */
export default function ClaimTruthValue({ value, ratedBy }: { value: number | null; ratedBy: string | null }) {
  if (value === null || !ratedBy) {
    return (
      <ScaleTooltip
        scale={TRUTH_VALUE_SCALE}
        current=""
        hideSteps
        description="Weighted Evidence: how well the cited evidence supports this claim. A person sets it after reading the evidence; no one has rated this claim yet."
      >
        <span className="inline-flex items-center gap-2 rounded-full border border-border bg-card px-3 py-1 text-xs text-muted-ink">
          <span className="font-semibold">Weighted Evidence: not rated yet</span>
        </span>
      </ScaleTooltip>
    );
  }
  const pct = Math.round(value * 100);
  const band = bandFor(value);
  return (
    <ScaleTooltip
      scale={TRUTH_VALUE_SCALE}
      current={band}
      hideSteps
      description={`Weighted Evidence ${pct}%: how well the cited evidence supports this claim, rated by ${ratedBy}.`}
    >
      <span className={`inline-flex items-center gap-2 rounded-full border bg-card px-3 py-1 text-xs ${TONE[band]}`}>
        <span className="font-semibold">Weighted Evidence {pct}%</span>
        <span className="h-1.5 w-16 overflow-hidden rounded-full bg-muted-surface">
          <span
            className={`block h-full rounded-full ${BAR_COLOR[band]}`}
            style={{ width: `${pct}%` }}
          />
        </span>
      </span>
    </ScaleTooltip>
  );
}
