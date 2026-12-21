"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import type { Cell, QualityColumn, Tone } from "@/lib/qualityColumns";

// Column metadata only; the cell values are computed on the server
// (app/quality/page.tsx), so lib/qualityColumns.ts and the graph data it reads
// stay out of this component's JavaScript.
export type QualityColumnMeta = Pick<QualityColumn, "id" | "label" | "group" | "defaultVisible">;

export type QualityRow = {
  evdId: string;
  evdTitle: string;
  srcId: string | null;
  values: Record<string, Cell>;
};

function cellText(cell: Cell): string {
  return cell ? cell.text : "—";
}

// Ratings without traffic-light colours (JP, 2026-12-20: "explore subtle shades from the main
// palette"). Each cell gets a level mark (more fill, more concern) and a light wash of the one
// accent, the purple of links and focus, that deepens with concern: none for low concern, about
// 8% for some, 18% for high. The pattern across a column shows at a glance in light and dark mode,
// the marks carry it for colour-blind readers and in print, and screen readers get the words.
const TONE_MARK: Record<Tone, string> = { green: "○", gold: "◐", red: "●", gray: "–" };
export const TONE_WASH: Record<Tone, string | undefined> = {
  green: undefined,
  gold: "color-mix(in srgb, var(--color-forest) 8%, transparent)",
  red: "color-mix(in srgb, var(--color-forest) 18%, transparent)",
  gray: undefined,
};
const NUMERIC = /^[−-]?\d[\d.,]*\s?%?$/;

function RatingCell({ cell }: { cell: Cell }) {
  if (!cell) return <span className="text-muted-ink">—</span>;
  return (
    <span
      className="-mx-1.5 -my-0.5 inline-flex items-baseline gap-1.5 rounded px-1.5 py-0.5"
      style={{ background: TONE_WASH[cell.tone] }}
    >
      <span aria-hidden className="w-3 shrink-0 text-center text-muted-ink">
        {TONE_MARK[cell.tone]}
      </span>
      <span>{cell.text}</span>
    </span>
  );
}

// Rank a cell's underlying judgment from best to worst so sorting a signal
// column clusters green→gold→red, with "no data" always last, the same
// good→bad ordering the color coding used to carry, just expressed as a
// sort key now that cells render in plain text.
const TONE_RANK: Record<Tone, number> = { green: 0, gold: 1, red: 2, gray: 3 };
function sortRank(cell: Cell): number {
  return cell ? TONE_RANK[cell.tone] : 4;
}

function downloadBlob(filename: string, blob: Blob) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function SortIndicator({ active, direction }: { active: boolean; direction?: "asc" | "desc" }) {
  if (!active) return <span className="ml-1 inline-block w-2.5 text-muted-ink/30">↕</span>;
  return <span className="ml-1 inline-block w-2.5">{direction === "asc" ? "↑" : "↓"}</span>;
}

function csvEscape(value: string): string {
  if (/[",\n]/.test(value)) return `"${value.replace(/"/g, '""')}"`;
  return value;
}

type SortKey = "evidence" | "source" | string;
type SortState = { key: SortKey; direction: "asc" | "desc" } | null;

export default function EvidenceQualityTable({
  rows,
  allColumns,
}: {
  rows: QualityRow[];
  allColumns: QualityColumnMeta[];
}) {
  const [visible, setVisible] = useState<Set<string>>(
    () => new Set(allColumns.filter((c) => c.defaultVisible).map((c) => c.id))
  );
  const [showSource, setShowSource] = useState(false);
  const [pickerOpen, setPickerOpen] = useState(false);
  const [exportMenuOpen, setExportMenuOpen] = useState(false);
  const [search, setSearch] = useState("");
  const [sort, setSort] = useState<SortState>(null);

  const columns = useMemo(() => allColumns.filter((c) => visible.has(c.id)), [allColumns, visible]);
  // A column whose cells are all small numbers (like a percentage) is centred (JP, 2026-12-21).
  const numericCols = useMemo(
    () => new Set(columns.filter((c) => rows.some((r) => r.values[c.id]) && rows.every((r) => !r.values[c.id] || NUMERIC.test(r.values[c.id]!.text))).map((c) => c.id)),
    [columns, rows]
  );
  const columnGroups = useMemo(() => Array.from(new Set(allColumns.map((c) => c.group))), [allColumns]);

  function toggleColumn(id: string) {
    setVisible((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }

  const ariaSort = (key: SortKey) =>
    sort?.key === key ? (sort.direction === "asc" ? "ascending" : "descending") : "none";

  function toggleSort(key: SortKey) {
    setSort((prev) => {
      if (!prev || prev.key !== key) return { key, direction: "asc" };
      if (prev.direction === "asc") return { key, direction: "desc" };
      return null;
    });
  }

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    if (!q) return rows;
    return rows.filter((row) => {
      const haystack = [
        row.evdTitle,
        row.srcId ?? "",
      ]
        .join(" ")
        .toLowerCase();
      return haystack.includes(q);
    });
  }, [rows, search]);

  const sorted = useMemo(() => {
    if (!sort) return filtered;
    const list = [...filtered];
    const dir = sort.direction === "asc" ? 1 : -1;
    list.sort((a, b) => {
      if (sort.key === "evidence") return a.evdTitle.localeCompare(b.evdTitle) * dir;
      if (sort.key === "source") return (a.srcId ?? "").localeCompare(b.srcId ?? "") * dir;
      const aCell = a.values[sort.key];
      const bCell = b.values[sort.key];
      const rankDiff = sortRank(aCell) - sortRank(bCell);
      if (rankDiff !== 0) return rankDiff * dir;
      return cellText(aCell).localeCompare(cellText(bCell), undefined, { numeric: true }) * dir;
    });
    return list;
  }, [filtered, sort]);

  function buildRows(): string[][] {
    return sorted.map((row) => [
      row.evdTitle,
      ...(showSource ? [row.srcId ?? ""] : []),
      ...columns.map((c) => cellText(row.values[c.id])),
    ]);
  }

  function headerLabels(): string[] {
    return ["Evidence", ...(showSource ? ["Source"] : []), ...columns.map((c) => c.label)];
  }

  function exportMarkdown() {
    const headers = headerLabels();
    const data = buildRows();
    const lines = [
      `| ${headers.join(" | ")} |`,
      `| ${headers.map(() => "---").join(" | ")} |`,
      ...data.map((r) => `| ${r.map((cell) => cell.replace(/\|/g, "\\|")).join(" | ")} |`),
    ];
    downloadBlob("evidence-quality.md", new Blob([lines.join("\n")], { type: "text/markdown" }));
    setExportMenuOpen(false);
  }

  function exportCsv() {
    const lines = [headerLabels(), ...buildRows()].map((r) => r.map(csvEscape).join(","));
    downloadBlob("evidence-quality.csv", new Blob([lines.join("\n")], { type: "text/csv" }));
    setExportMenuOpen(false);
  }

  async function exportXlsx() {
    const XLSX = await import("xlsx");
    const worksheet = XLSX.utils.aoa_to_sheet([headerLabels(), ...buildRows()]);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, "Quality");
    XLSX.writeFile(workbook, "evidence-quality.xlsx");
    setExportMenuOpen(false);
  }

  return (
    <div>
      <div className="mt-4 flex flex-wrap items-center gap-2">
        <input
          type="text"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          aria-label="Filter by evidence or source"
          placeholder="Filter by evidence or source…"
          className="w-64 rounded-full border border-border bg-card px-3 py-1.5 text-xs text-ink placeholder:text-muted-ink focus:border-forest/50 focus:outline-none"
        />
        <button
          type="button"
          onClick={() => setPickerOpen((o) => !o)}
          className="inline-flex items-center gap-1.5 rounded-full border border-border bg-card px-3 py-1.5 text-xs text-ink/80 transition-colors hover:border-forest/50"
        >
          {pickerOpen ? "Hide column picker" : "Add/remove columns"}
        </button>
        <span className="text-xs text-muted-ink">
          {sorted.length} of {rows.length} rows
        </span>

        <div className="relative ml-auto">
          <button
            type="button"
            onClick={() => setExportMenuOpen((o) => !o)}
            className="inline-flex items-center gap-1.5 rounded-full border border-border bg-card px-3 py-1.5 text-xs text-ink/80 transition-colors hover:border-forest/50"
          >
            Export ▾
          </button>
          {exportMenuOpen && (
            <div className="absolute right-0 z-10 mt-1 w-32 overflow-hidden rounded-md border border-border bg-card shadow-sm">
              <button
                type="button"
                onClick={exportMarkdown}
                className="block w-full px-3 py-2 text-left text-xs text-ink/80 hover:bg-secondary-surface"
              >
                .md
              </button>
              <button
                type="button"
                onClick={exportCsv}
                className="block w-full px-3 py-2 text-left text-xs text-ink/80 hover:bg-secondary-surface"
              >
                .csv
              </button>
              <button
                type="button"
                onClick={exportXlsx}
                className="block w-full px-3 py-2 text-left text-xs text-ink/80 hover:bg-secondary-surface"
              >
                .xlsx
              </button>
            </div>
          )}
        </div>
      </div>

      {pickerOpen && (
        <div className="mt-3 space-y-3 rounded-md border border-border bg-card p-4">
          <div>
            <p className="text-xs font-semibold text-muted-ink">Identity</p>
            <div className="mt-1.5 flex flex-wrap gap-x-4 gap-y-1.5">
              <label className="flex items-center gap-1.5 text-xs text-ink/80">
                <input
                  type="checkbox"
                  checked={showSource}
                  onChange={() => setShowSource((v) => !v)}
                  className="h-3.5 w-3.5 accent-forest"
                />
                Source
              </label>
            </div>
          </div>
          {columnGroups.map((group) => (
            <div key={group}>
              <p className="text-xs font-semibold text-muted-ink">{group}</p>
              <div className="mt-1.5 flex flex-wrap gap-x-4 gap-y-1.5">
                {allColumns.filter((c) => c.group === group).map((c) => (
                  <label key={c.id} className="flex items-center gap-1.5 text-xs text-ink/80">
                    <input
                      type="checkbox"
                      checked={visible.has(c.id)}
                      onChange={() => toggleColumn(c.id)}
                      className="h-3.5 w-3.5 accent-forest"
                    />
                    {c.label}
                  </label>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}

      {/* The key is a vertical list in the left margin, beside the table, not a line above it (JP, 2026-12-21).
          Below the lg breakpoint there is no margin to spare, so it sits above the table, still one level per line. */}
      <div className="mt-4 lg:grid lg:grid-cols-[10rem_minmax(0,1fr)] lg:gap-6">
      <aside aria-label="Key to the concern marks" className="mb-4 lg:mb-0">
        <div className="lg:sticky lg:top-24">
          <p className="text-sm font-semibold text-ink">Key</p>
          <ul className="mt-2 space-y-1.5 text-sm text-muted-ink">
            <li className="flex items-baseline gap-2"><span aria-hidden className="w-4 text-center">○</span>low concern</li>
            <li className="flex items-baseline gap-2"><span aria-hidden className="w-4 rounded text-center" style={{ background: TONE_WASH.gold }}>◐</span>some concern</li>
            <li className="flex items-baseline gap-2"><span aria-hidden className="w-4 rounded text-center" style={{ background: TONE_WASH.red }}>●</span>high concern</li>
            <li className="flex items-baseline gap-2"><span aria-hidden className="w-4 text-center">–</span>not addressed or not applicable</li>
          </ul>
        </div>
      </aside>
      <div className="min-w-0 overflow-x-auto" tabIndex={0} role="region" aria-label="Evidence quality table">
        <table className="w-full min-w-[720px] border-collapse text-sm">
          <caption className="sr-only">Evidence quality signals by evidence node</caption>
          <thead>
            <tr className="border-b border-border text-left text-xs text-muted-ink">
              <th scope="col" aria-sort={ariaSort("evidence")} className="py-2 pr-4 align-bottom">
                <button
                  type="button"
                  onClick={() => toggleSort("evidence")}
                  className="inline-flex items-center text-left hover:text-ink"
                >
                  Evidence
                  <SortIndicator active={sort?.key === "evidence"} direction={sort?.direction} />
                </button>
              </th>
              {showSource && (
                <th scope="col" aria-sort={ariaSort("source")} className="py-2 pr-4 align-bottom">
                  <button
                    type="button"
                    onClick={() => toggleSort("source")}
                    className="inline-flex items-center text-left hover:text-ink"
                  >
                    Source
                    <SortIndicator active={sort?.key === "source"} direction={sort?.direction} />
                  </button>
                </th>
              )}
              {columns.map((c) => (
                <th scope="col" key={c.id} aria-sort={ariaSort(c.id)} className={`py-2 pr-4 align-bottom ${numericCols.has(c.id) ? "text-center" : "text-left"}`}>
                  <button
                    type="button"
                    onClick={() => toggleSort(c.id)}
                    className="inline-flex items-center text-left hover:text-ink"
                  >
                    {c.label}
                    <SortIndicator active={sort?.key === c.id} direction={sort?.direction} />
                  </button>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {sorted.map((row) => (
              <tr key={row.evdId} className="border-b border-border align-top">
                <td className="max-w-[28ch] py-2 pr-4">
                  <Link href={`/nodes/${row.evdId}`} className="link-quiet">
                    {row.evdTitle}
                  </Link>
                </td>
                {showSource && (
                  <td className="py-2 pr-4">
                    {row.srcId ? (
                      <Link href={`/nodes/${row.srcId}`} className="link-quiet">
                        {row.srcId}
                      </Link>
                    ) : (
                      <span className="text-muted-ink">—</span>
                    )}
                  </td>
                )}
                {columns.map((c) => (
                  <td key={c.id} className={`py-2 pr-4 text-ink/90 ${numericCols.has(c.id) ? "text-center tabular-nums" : ""}`}>
                    <RatingCell cell={row.values[c.id]} />
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      </div>
    </div>
  );
}
