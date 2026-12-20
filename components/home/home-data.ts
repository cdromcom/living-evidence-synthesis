// Server-only figures for the homepage.
// Everything here is counted from the graph build; nothing is typed in by hand.
import { ALL_EDGES, ALL_NODES, REVIEW_START_YEAR, getBestSupportedClaims, getCounts, getNodeById, type NodeType } from "@/lib/data";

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

export type YearSource = { id: string; title: string; label: string };
export type YearRow = { year: string; sources: number; items: YearSource[] };

/**
 * Sources by publication year (the APA year on each SRC node), from REVIEW_START_YEAR to the
 * latest year, with a zero bar for a year that has no source so the time axis stays even.
 * Each row carries its sources so the bar's hover card can list and link them (JP, 2026-12-20).
 */
function sourcesByYear(): { rows: YearRow[]; undated: YearSource[] } {
  const byYear = new Map<number, YearSource[]>();
  const undated: YearSource[] = [];
  for (const n of ALL_NODES) {
    if (n.type !== "SRC") continue;
    const title = typeof n.extras.apaTitle === "string" && n.extras.apaTitle ? (n.extras.apaTitle as string) : n.title;
    const authors = Array.isArray(n.extras.apaAuthors) ? (n.extras.apaAuthors as { family?: string }[]) : [];
    const first = authors[0]?.family?.trim() ?? "";
    const y = parseInt(String(n.extras.apaYear ?? ""), 10);
    const label = !first ? n.id : authors.length === 1 ? first : authors.length === 2 ? `${first} and ${authors[1]?.family ?? ""}` : `${first} et al.`;
    const item: YearSource = { id: n.id, title, label };
    if (Number.isNaN(y)) {
      undated.push(item);
      continue;
    }
    if (y < REVIEW_START_YEAR) continue; // outside the review's scope; such nodes should not be in the graph at all
    byYear.set(y, [...(byYear.get(y) ?? []), item]);
  }
  const years = [...byYear.keys()];
  const last = years.length ? Math.max(...years) : REVIEW_START_YEAR;
  const rows: YearRow[] = [];
  for (let y = REVIEW_START_YEAR; y <= last; y++) {
    const items = (byYear.get(y) ?? []).sort((a, b) => a.title.localeCompare(b.title));
    rows.push({ year: String(y), sources: items.length, items });
  }
  return { rows, undated };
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
