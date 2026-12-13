// Server-only figures for the homepage design directions (?d=a, b, c).
// Everything here is counted from the graph build; nothing is typed in by hand.
import { ALL_EDGES, ALL_NODES, getBestSupportedClaims, getCounts, getNodeById, type NodeType } from "@/lib/data";

export const OVERARCHING_RQ =
  "How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?";

export type LinkCounts = { supports: number; qualifies: number; derivedFrom: number };

function countLinks(from: NodeType, type: string, to: NodeType): number {
  let n = 0;
  for (const e of ALL_EDGES) {
    if (e.type === type && getNodeById(e.from)?.type === from && getNodeById(e.to)?.type === to) n++;
  }
  return n;
}

/** Claims bucketed by how many distinct evidence nodes support them (0, 1, 2, ...). */
function evidencePerClaim(): { evidence: number; claims: number }[] {
  const perClaim = new Map<string, Set<string>>();
  for (const n of ALL_NODES) if (n.type === "CLM") perClaim.set(n.id, new Set());
  for (const e of ALL_EDGES) {
    if (e.type !== "supports") continue;
    const set = perClaim.get(e.to);
    if (set && getNodeById(e.from)?.type === "EVD") set.add(e.from);
  }
  const buckets = new Map<number, number>();
  let max = 0;
  for (const set of perClaim.values()) {
    buckets.set(set.size, (buckets.get(set.size) ?? 0) + 1);
    max = Math.max(max, set.size);
  }
  return Array.from({ length: max + 1 }, (_, i) => ({ evidence: i, claims: buckets.get(i) ?? 0 }));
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
    evidencePerClaim: evidencePerClaim(),
    sourcesByYear: sourcesByYear(),
  };
}

export type HomeData = ReturnType<typeof getHomeData>;

export const fmt = (n: number) => n.toLocaleString("en-US");
