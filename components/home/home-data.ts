// Server-only figures for the homepage.
// Everything here is counted from the graph build; nothing is typed in by hand.
import { ALL_EDGES, ALL_NODES, getBestSupportedClaims, getCounts, getNodeById, type NodeType } from "@/lib/data";

// The project's overarching research question: the `overarchingRQ` frontmatter
// field on all 50 QUE files in the vault (sysrev/dgraph/questions/*.md). The
// graph build does not carry it, so it is copied here; update it if it changes.
export const OVERARCHING_RQ =
  "How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?";

export type LinkCounts = { supports: number; qualifies: number; derivedFrom: number };

function countLinks(from: NodeType, type: string, to: NodeType): number {
  let n = 0;
  for (const e of ALL_EDGES) {
    if (e.type === type && getNodeById(e.from)?.type === from && getNodeById(e.to)?.type === to) n++;
  }
  return n;
}

/** Sources by publication year (the APA year on each SRC node). */
function sourcesByYear(): { year: string; sources: number }[] {
  const byYear = new Map<string, number>();
  for (const n of ALL_NODES) {
    if (n.type !== "SRC") continue;
    const y = String(n.extras.apaYear ?? "Not reported");
    byYear.set(y, (byYear.get(y) ?? 0) + 1);
  }
  return Array.from(byYear.entries())
    .map(([year, sources]) => ({ year, sources }))
    .sort((a, b) => a.year.localeCompare(b.year));
}

export function getHomeData() {
  return {
    counts: getCounts(),
    bestSupported: getBestSupportedClaims(6),
    links: {
      supports: countLinks("EVD", "supports", "CLM"),
      qualifies: countLinks("CVT", "qualifies", "EVD"),
      derivedFrom: countLinks("EVD", "derivedFrom", "SRC"),
    } satisfies LinkCounts,
    sourcesByYear: sourcesByYear(),
  };
}

export type HomeData = ReturnType<typeof getHomeData>;

export const fmt = (n: number) => n.toLocaleString("en-US");
