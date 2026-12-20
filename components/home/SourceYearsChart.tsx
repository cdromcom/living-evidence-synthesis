"use client";

// Sources by publication year, with a preview card per bar (JP, 2026-12-20): hovering or focusing
// a bar shows the year's sources, each linked to its SRC page. The card stays open while the
// pointer is on it, a click or Enter pins it, and Escape closes it. Years start at the review's
// start year (REVIEW_START_YEAR), and a year with no source keeps a zero bar so the axis is even.
import Link from "next/link";
import { useEffect, useId, useRef, useState } from "react";
import type { YearRow, YearSource } from "./home-data";

const MARK = "var(--color-node-source-fg)";

export default function SourceYearsChart({ rows, undated }: { rows: YearRow[]; undated: YearSource[] }) {
  const [open, setOpen] = useState<string | null>(null);
  const [pinned, setPinned] = useState(false);
  const closeTimer = useRef<number | null>(null);
  const wrapRef = useRef<HTMLDivElement>(null);
  const uid = useId();
  const max = Math.max(1, ...rows.map((r) => r.sources));
  // Every source counts in the total, with or without a year, so it matches the stacked chart above it.
  const total = rows.reduce((a, r) => a + r.sources, 0) + undated.length;

  const show = (year: string) => {
    if (closeTimer.current) window.clearTimeout(closeTimer.current);
    setOpen(year);
  };
  const hideSoon = () => {
    if (pinned) return;
    if (closeTimer.current) window.clearTimeout(closeTimer.current);
    // A short delay lets the pointer travel from the bar to the card without it closing.
    closeTimer.current = window.setTimeout(() => setOpen(null), 180);
  };

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setOpen(null);
        setPinned(false);
      }
    };
    const onDown = (e: PointerEvent) => {
      if (!wrapRef.current?.contains(e.target as Node)) {
        setOpen(null);
        setPinned(false);
      }
    };
    window.addEventListener("keydown", onKey);
    window.addEventListener("pointerdown", onDown);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("pointerdown", onDown);
    };
  }, [open]);

  const openRow = rows.find((r) => r.year === open);
  const openIndex = rows.findIndex((r) => r.year === open);

  return (
    <figure ref={wrapRef} className="relative">
      <figcaption className="mb-3 text-sm text-muted-ink">
        Sources by publication year ({total}). Point at or tab to a bar to see its sources.
      </figcaption>
      <div className="flex h-28 items-end gap-2">
        {rows.map((r) => {
          const on = open === r.year;
          return (
            <div key={r.year} className="flex h-full flex-1 flex-col justify-end">
              <span className="mb-1 text-center text-sm tabular-nums text-muted-ink" aria-hidden>
                {r.sources}
              </span>
              <button
                type="button"
                aria-expanded={on}
                aria-controls={on ? `${uid}-card` : undefined}
                aria-label={`${r.year}: ${r.sources} ${r.sources === 1 ? "source" : "sources"}. Show them.`}
                disabled={r.sources === 0}
                onMouseEnter={() => show(r.year)}
                onMouseLeave={hideSoon}
                onFocus={() => show(r.year)}
                onBlur={(e) => {
                  if (!wrapRef.current?.contains(e.relatedTarget as Node)) hideSoon();
                }}
                onClick={() => {
                  setOpen(r.year);
                  setPinned((p) => (open === r.year ? !p : true));
                }}
                className="min-h-[3px] rounded-t-[2px] transition-opacity hover:opacity-85 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest disabled:cursor-default"
                style={{ height: `${Math.max((r.sources / max) * 75, r.sources ? 4 : 1.5)}%`, background: MARK, opacity: on ? 0.8 : 1 }}
              />
            </div>
          );
        })}
      </div>
      <div className="flex gap-2 border-t border-ink/60 pt-1.5" aria-hidden>
        {rows.map((r) => (
          <span key={r.year} className="flex-1 text-center text-sm tabular-nums text-muted-ink">
            {r.year}
          </span>
        ))}
      </div>

      {openRow && openRow.items.length > 0 && (
        <div
          id={`${uid}-card`}
          role="dialog"
          aria-label={`Sources from ${openRow.year}`}
          onMouseEnter={() => show(openRow.year)}
          onMouseLeave={hideSoon}
          className="absolute z-30 mt-2 w-[min(28rem,calc(100vw-2rem))] rounded-lg border border-border bg-card p-4 shadow-lg"
          style={{
            // Under its bar, kept inside the chart: left-aligned for early years, right-aligned for late ones.
            ...(openIndex < rows.length / 2
              ? { left: `${(openIndex / rows.length) * 100}%` }
              : { right: `${((rows.length - openIndex - 1) / rows.length) * 100}%` }),
          }}
        >
          <p className="text-sm font-semibold">
            {openRow.year}: {openRow.sources} {openRow.sources === 1 ? "source" : "sources"}
          </p>
          <ul className="mt-2 max-h-72 space-y-2 overflow-y-auto pr-1">
            {openRow.items.map((s) => (
              <li key={s.id} className="text-sm leading-snug">
                <Link href={`/nodes/${s.id}`} className="link-quiet">
                  {s.title}
                </Link>
                <span className="block text-xs text-muted-ink">
                  {s.label} · <span className="mono">{s.id}</span>
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
      {undated.length > 0 && (
        <p className="mt-3 text-sm text-muted-ink">
          {undated.length === 1 ? "One source has" : `${undated.length} sources have`} no publication year recorded:{" "}
          {undated.map((s, i) => (
            <span key={s.id}>
              {i > 0 && ", "}
              <Link href={`/nodes/${s.id}`} className="link-quiet">
                {s.label}
              </Link>
            </span>
          ))}
          .
        </p>
      )}
    </figure>
  );
}
