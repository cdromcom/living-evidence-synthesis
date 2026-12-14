// Server-only figures for the homepage.
// Everything here is counted from the graph build; nothing is typed in by hand.
import { ALL_NODES, getBestSupportedClaims, getCounts } from "@/lib/data";

// The project's overarching research question: the `overarchingRQ` frontmatter
// field on all 50 QUE files in the vault (sysrev/dgraph/questions/*.md). The
// graph build does not carry it, so it is copied here; update it if it changes.
export const OVERARCHING_RQ =
  "How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?";


/**
 * Sources per publication year (the APA year on each SRC node), split by
 * peer-review status. Years run without gaps from the first to the last, so the
 * area chart's x axis is even; sources with no year are counted separately.
 */
function sourcesByYear() {
  const rows = new Map<number, { reviewed: number; other: number }>();
  let undated = 0;
  for (const n of ALL_NODES) {
    if (n.type !== "SRC") continue;
    const y = Number(n.extras.apaYear);
    if (!Number.isInteger(y)) {
      undated++;
      continue;
    }
    const r = rows.get(y) ?? { reviewed: 0, other: 0 };
    if (n.extras.peerReviewStatus === "peer-reviewed") r.reviewed++;
    else r.other++;
    rows.set(y, r);
  }
  const years = [...rows.keys()];
  const first = Math.min(...years);
  const last = Math.max(...years);
  const series = Array.from({ length: last - first + 1 }, (_, i) => ({ year: first + i, ...(rows.get(first + i) ?? { reviewed: 0, other: 0 }) }));
  return { series, undated };
}

export function getHomeData() {
  return {
    counts: getCounts(),
    bestSupported: getBestSupportedClaims(6),
    sourcesByYear: sourcesByYear(),
  };
}

export type HomeData = ReturnType<typeof getHomeData>;

export const fmt = (n: number) => n.toLocaleString("en-US");
