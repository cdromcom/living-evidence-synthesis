"use client";

import { LayoutGrid, Rows3 } from "lucide-react";
import Link from "next/link";
import { useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import Fuse from "fuse.js";
import type { GraphNode, NodeType } from "@/lib/data-shared";
import { NODE_TYPE_ORDER } from "@/lib/data-shared";
import { NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import NodeTypeIcon from "./NodeTypeIcon";
import NodeTypeBadge from "./NodeTypeBadge";
import StatusBadge from "./StatusBadge";

type SortKey = "relevance" | "title" | "degree" | "updated";

// Only the fields this list shows, sorts or searches; the server page strips the
// rest (node bodies, extras) so they are not sent to the browser.
export type NodeListItem = Pick<
  GraphNode,
  "id" | "type" | "title" | "shortLabel" | "tags" | "curationStatus" | "updated"
>;

// `degrees` (connections per node id) comes from the server so the edge list
// is not shipped to the browser.
export default function NodesExplorer({
  nodes,
  degrees,
}: {
  nodes: NodeListItem[];
  degrees: Record<string, number>;
}) {
  const searchParams = useSearchParams();
  const initialType = searchParams.get("type") as NodeType | null;

  // ?q= pre-fills the search (the 404 page's search box sends it; 2026-12-20).
  const [query, setQuery] = useState(searchParams.get("q") ?? "");
  const [typeFilter, setTypeFilter] = useState<Set<NodeType>>(
    new Set(initialType ? [initialType] : [])
  );
  const [statusFilter, setStatusFilter] = useState<string>("all");
  // Most connected first (design review quick win, 2026-12-20): alphabetical order put
  // near-duplicate titles side by side and buried the hub nodes.
  const [sortKey, setSortKey] = useState<SortKey>("degree");
  const [view, setView] = useState<"cards" | "table">("cards");

  const fuse = useMemo(
    () => new Fuse(nodes, { keys: ["title", "tags", "id"], threshold: 0.35 }),
    [nodes]
  );

  // Fixed, short labels (JP, 2026-12-20), so the menu stays narrow and the toolbar lines up.
  const statuses = ["AI draft", "Human validated"];

  const filtered = useMemo(() => {
    let list = query.trim() ? fuse.search(query).map((r) => r.item) : nodes;
    if (typeFilter.size > 0) {
      list = list.filter((n) => typeFilter.has(n.type));
    }
    if (statusFilter !== "all") {
      list = list.filter((n) => n.curationStatus === statusFilter);
    }
    const sorted = [...list];
    if (sortKey === "title") {
      sorted.sort((a, b) => a.title.localeCompare(b.title));
    } else if (sortKey === "degree") {
      sorted.sort((a, b) => degrees[b.id] - degrees[a.id]);
    } else if (sortKey === "updated") {
      sorted.sort((a, b) => (b.updated || "").localeCompare(a.updated || ""));
    }
    return sorted;
  }, [query, fuse, nodes, degrees, typeFilter, statusFilter, sortKey]);

  function toggleType(t: NodeType) {
    setTypeFilter((prev) => {
      const next = new Set(prev);
      if (next.has(t)) next.delete(t);
      else next.add(t);
      return next;
    });
  }

  return (
    <div>
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          aria-label="Search nodes by title or tag"
          placeholder="Search by title or tag…"
          className="h-9 w-full max-w-sm rounded-md border border-border bg-card px-3 text-sm focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
        />
      </div>

      <div className="mt-4 flex flex-wrap items-center gap-2">
        {NODE_TYPE_ORDER.map((t) => (
          <button
            key={t}
            type="button"
            onClick={() => toggleType(t)}
            aria-pressed={typeFilter.has(t)}
            title={NODE_TYPE_LABELS[t]}
            className={`inline-flex h-9 items-center gap-1 rounded-full border px-3 text-xs font-semibold transition-colors ${
              typeFilter.has(t)
                ? "border-forest bg-forest text-paper"
                : "border-border bg-card text-ink hover:bg-muted-surface"
            }`}
          >
            <NodeTypeIcon type={t} />
            {NODE_TYPE_PLURAL[t]}
          </button>
        ))}
        <span className="mx-1 h-4 w-px bg-border" />
        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          aria-label="Filter by curation status"
          className="h-9 rounded-full border border-border bg-card px-3 text-xs"
        >
          <option value="all">All statuses</option>
          {statuses.map((s) => (
            <option key={s} value={s}>
              {s}
            </option>
          ))}
        </select>
        {/* View and sort sit on the filter row, flush with the chips; no Clear filters button (JP, 2026-12-21). Below lg the toggle is icon-only so the row fits. */}
        <div className="ml-auto flex items-center gap-2 text-xs">
          <div role="group" aria-label="View" className="inline-flex h-9 items-center gap-0.5 rounded-full border border-border bg-card p-0.5">
            {(["cards", "table"] as const).map((v) => (
              <button
                key={v}
                type="button"
                aria-pressed={view === v}
                onClick={() => setView(v)}
                title={v === "cards" ? "Cards" : "Table"}
                className={`inline-flex h-full items-center gap-1.5 rounded-full px-3 max-lg:px-2.5 text-xs font-medium ${
                  view === v ? "bg-forest text-paper" : "text-muted-ink hover:text-ink"
                }`}
              >
                {v === "cards" ? <LayoutGrid size={14} aria-hidden /> : <Rows3 size={14} aria-hidden />}
                <span className="max-lg:sr-only">{v === "cards" ? "Cards" : "Table"}</span>
              </button>
            ))}
          </div>
          <label htmlFor="nodes-sort" className="sr-only">Sort</label>
          <select
            id="nodes-sort"
            value={sortKey}
            onChange={(e) => setSortKey(e.target.value as SortKey)}
            className="h-9 rounded-full border border-border bg-card px-3 text-xs"
          >
            <option value="degree">Sort: Links</option>
            <option value="title">Sort: Title</option>
            <option value="updated">Sort: Updated</option>
          </select>
        </div>
      </div>

      {view === "table" ? (
        <div className="mt-6 overflow-x-auto rounded-lg border border-border" tabIndex={0} role="region" aria-label="Nodes table">
          <table className="w-full min-w-[640px] border-collapse text-sm">
            <caption className="sr-only">Nodes matching the filters</caption>
            <thead>
              <tr className="bg-muted-surface text-left text-xs font-semibold text-muted-ink">
                {/* Narrow columns shrink to their contents (w-px + nowrap) and the title takes the rest; a column
                    of small numbers is centred (JP, 2026-12-21). */}
                <th scope="col" className="w-px whitespace-nowrap p-3">Type</th>
                <th scope="col" className="w-px whitespace-nowrap p-3">ID</th>
                <th scope="col" className="p-3">Title</th>
                <th scope="col" className="w-px whitespace-nowrap p-3">Status</th>
                <th scope="col" className="w-px whitespace-nowrap p-3 text-center">Links</th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((n) => (
                <tr key={n.id} className="border-t border-border hover:bg-ink/[0.03]">
                  <td className="w-px whitespace-nowrap p-3 align-top"><NodeTypeBadge type={n.type} /></td>
                  <td className="mono p-3 align-top text-xs text-muted-ink whitespace-nowrap">{n.id}</td>
                  <td className="p-3 align-top">
                    <Link href={`/nodes/${n.id}`} className="line-clamp-2 hover:text-forest" title={n.title}>{n.title}</Link>
                  </td>
                  <td className="w-px whitespace-nowrap p-3 align-top"><StatusBadge status={n.curationStatus} /></td>
                  <td className="mono w-px whitespace-nowrap p-3 text-center align-top text-xs tabular-nums">{degrees[n.id]}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
      <ul className="mt-6 grid gap-3 sm:grid-cols-2">
        {filtered.map((n) => (
          <li key={n.id}>
            <Link
              href={`/nodes/${n.id}`}
              className="flex h-full flex-col rounded-lg border border-border bg-card p-4 transition-colors hover:border-forest/40"
            >
              <div className="mb-2 flex items-center justify-between gap-2">
                <NodeTypeBadge type={n.type} />
                <span className="mono text-xs text-muted-ink" title={`${NODE_TYPE_LABELS[n.type]} node ${n.id}`}>{n.id}</span>
              </div>
              {/* Full title, cut by CSS after two lines rather than at a fixed character count (2026-12-20). */}
              <p className="line-clamp-2 font-medium leading-normal" title={n.title}>{n.title}</p>
              <div className="mt-auto flex items-center justify-between pt-3">
                <StatusBadge status={n.curationStatus} />
                <span className="text-xs text-muted-ink">
                  {degrees[n.id]} connections
                </span>
              </div>
            </Link>
          </li>
        ))}
      </ul>
      )}
      {filtered.length === 0 && (
        <p className="mt-8 text-center text-sm text-muted-ink">
          No nodes match these filters.
        </p>
      )}
    </div>
  );
}
