"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import {
  PROMPT_DIMENSIONS,
  variedShotCount,
  type PromptDimension,
  type PromptTactics,
} from "@/lib/promptTactics";

const SHOT: PromptDimension[] = ["zero", "one", "few"];

/** A paper outline, shaded when the source uses the tactic (JP, 2026-12-20: paper icons, not squares). */
function PaperIcon({ used, lit }: { used: boolean; lit: boolean }) {
  return (
    <svg
      width="18"
      height="22"
      viewBox="0 0 18 22"
      aria-hidden
      className={`block transition-opacity ${lit ? "opacity-100" : "opacity-90"}`}
    >
      <path
        d="M2.5 1.5h8.5l4.5 4.5v14.5h-13z"
        className={used ? "fill-forest stroke-forest" : "fill-none stroke-muted-ink/60"}
        strokeWidth="1.4"
        strokeLinejoin="round"
      />
      <path d="M11 1.5v4.5h4.5" className={used ? "fill-none stroke-paper/70" : "fill-none stroke-muted-ink/60"} strokeWidth="1.2" strokeLinejoin="round" />
    </svg>
  );
}

function Mark({ row, dim }: { row: PromptTactics; dim: PromptDimension }) {
  const used = (row.tactics as string[]).includes(dim);
  if (!used) return <span className="text-border">·</span>;
  const varied = SHOT.includes(dim) && variedShotCount(row);
  return (
    <span className="text-forest" title={varied ? "varied as a condition" : "used"}>
      {varied ? "◆" : "●"}
    </span>
  );
}

export default function PromptTacticsExplorer({ rows }: { rows: PromptTactics[] }) {
  const [active, setActive] = useState<PromptDimension[]>([]);
  const [open, setOpen] = useState<string | null>(null);
  const [hover, setHover] = useState<string | null>(null);
  // The row the pointer is on, so the hover card opens beside that one paper (JP, 2026-12-21).
  const [hoverRow, setHoverRow] = useState<string | null>(null);
  // Every row lists the sources in the same order, most tactics first, so a source sits in the same
  // place in every row and pointing at it lights it up across all rows.
  const order = useMemo(() => [...rows].sort((a, b) => b.tactics.length - a.tactics.length || a.author.localeCompare(b.author)), [rows]);
  const hovered = hover ? rows.find((r) => r.srcId === hover) ?? null : null;

  const counts = useMemo(
    () =>
      PROMPT_DIMENSIONS.map((d) => ({
        ...d,
        n: rows.filter((r) => (r.tactics as string[]).includes(d.key)).length,
      })).sort((a, b) => b.n - a.n),
    [rows]
  );

  const shown = useMemo(
    () => rows.filter((r) => active.every((k) => (r.tactics as string[]).includes(k))),
    [rows, active]
  );

  const toggle = (k: PromptDimension) =>
    setActive((cur) => (cur.includes(k) ? cur.filter((x) => x !== k) : [...cur, k]));

  return (
    <>
      <section className="mt-8">
        <h2 className="type-h2 font-semibold">Almost everyone prompts zero-shot, once</h2>
        <p className="mt-1 max-w-[40em] text-sm text-muted-ink">
          Each paper is one source, shaded where it uses the tactic. Point at a paper to see which one it is.
        </p>

        <div className="mt-4 grid gap-2.5" onMouseLeave={() => { setHover(null); setHoverRow(null); }}>
          {counts.map((c) => (
            // The label sits above the papers on phones and beside them from 640 px.
            <div key={c.key} className="grid grid-cols-[minmax(0,1fr)_3rem] items-center gap-x-3 gap-y-1 sm:grid-cols-[13rem_minmax(0,1fr)_3rem]">
              <div className="col-span-2 text-sm text-ink sm:col-span-1">{c.label}</div>
              <div className="flex flex-wrap gap-[3px]" role="img" aria-label={`${c.n} of ${rows.length} sources use ${c.label}`}>
                {order.map((r, i) => {
                  const used = (r.tactics as string[]).includes(c.key);
                  const lit = hover === r.srcId;
                  const card = lit && hoverRow === c.key;
                  // Keep the card inside the page: anchor it left on the first half of the row, right on the second.
                  const side = i < order.length / 2 ? "left-0" : "right-0";
                  return (
                    <span
                      key={r.srcId}
                      onMouseEnter={() => { setHover(r.srcId); setHoverRow(c.key); }}
                      onClick={() => setOpen(open === r.srcId ? null : r.srcId)}
                      className={`relative cursor-pointer rounded-[3px] p-px ${lit ? "bg-forest/15 ring-1 ring-forest" : ""}`}
                    >
                      <PaperIcon used={used} lit={lit} />
                      {card && (
                        <span
                          aria-hidden
                          className={`pointer-events-none absolute bottom-full ${side} z-30 mb-2 block w-72 max-w-[80vw] rounded-lg border border-border bg-card p-3 text-left text-xs leading-snug text-muted-ink shadow-lg`}
                        >
                          <span className="block text-sm font-semibold text-ink">
                            {r.author} {r.year ?? "n.d."}
                          </span>
                          <span className="mt-0.5 block">
                            {used ? "Uses" : "Doesn't use"} {c.label.toLowerCase()}. {r.tactics.length} of {PROMPT_DIMENSIONS.length} tactics in all
                            {r.tactics.length > 0
                              ? `: ${PROMPT_DIMENSIONS.filter((d) => (r.tactics as string[]).includes(d.key)).map((d) => d.label.toLowerCase()).join(", ")}.`
                              : "."}
                          </span>
                          <span className="mt-1 block text-forest">Click to open it in the grid.</span>
                        </span>
                      )}
                    </span>
                  );
                })}
              </div>
              <div className="text-right text-sm tabular-nums text-muted-ink">
                {c.n}
                <span className="text-xs">/{rows.length}</span>
              </div>
            </div>
          ))}
        </div>
        {/* The visible card sits beside the paper; this line is for screen readers only. */}
        <p className="sr-only" aria-live="polite">
          {hovered ? (
            <>
              <span className="font-semibold text-ink">
                {hovered.author} {hovered.year ?? "n.d."}
              </span>{" "}
              uses {hovered.tactics.length} of {PROMPT_DIMENSIONS.length} tactics
              {hovered.tactics.length > 0
                ? `: ${PROMPT_DIMENSIONS.filter((d) => (hovered.tactics as string[]).includes(d.key)).map((d) => d.label.toLowerCase()).join(", ")}`
                : ""}
              . Click to open it in the grid.
            </>
          ) : (
            ""
          )}
        </p>
      </section>

      <section className="mt-10">
        <h2 className="type-h2 font-semibold">The grid</h2>
        <p className="mt-1 max-w-[36em] text-sm text-muted-ink">
          More than one shot column filled means the source varied shot count as a condition (three do). The last three
          columns describe the run. The {rows.length} sources make <strong className="text-ink">23 distinct combinations</strong>, so
          there is no house style.
        </p>

        <div className="mt-4 flex flex-wrap items-center gap-1.5">
          <span className="mr-1 font-mono text-xs text-muted-ink">
            Filter
          </span>
          {PROMPT_DIMENSIONS.map((d) => {
            const on = active.includes(d.key);
            return (
              <button
                key={d.key}
                type="button"
                aria-pressed={on}
                onClick={() => toggle(d.key)}
                className={`rounded-full border px-3 py-1 text-xs transition-colors ${
                  on
                    ? "border-forest bg-forest font-medium text-paper"
                    : "border-border bg-card text-ink hover:border-forest/50"
                }`}
              >
                {d.label}
              </button>
            );
          })}
          {active.length > 0 && (
            <button
              type="button"
              onClick={() => setActive([])}
              className="ml-1 text-xs text-muted-ink underline hover:text-forest"
            >
              clear
            </button>
          )}
        </div>

        <div className="mt-2 flex flex-wrap gap-4 text-xs text-muted-ink">
          <span>
            <span className="text-forest">●</span> tactic used
          </span>
          <span>
            <span className="text-forest">◆</span> varied as a condition
          </span>
          <span>
            <span className="text-border">·</span> not used, or not reported
          </span>
        </div>

        <div className="mt-3 overflow-x-auto rounded-md border border-border bg-card" tabIndex={0} role="region" aria-label="Prompt tactics table">
          <table className="w-full min-w-[54rem] border-collapse text-sm">
            <caption className="sr-only">Prompt tactics used by each source paper</caption>
            <thead>
              <tr className="bg-muted-surface">
                <th scope="col" className="sticky left-0 z-10 bg-muted-surface px-4 py-2 text-left font-mono text-xs text-muted-ink">
                  Source
                </th>
                {PROMPT_DIMENSIONS.map((d) => (
                  <th
                    scope="col"
                    key={d.key}
                    className={`px-1.5 py-2 text-center align-bottom font-mono text-xs font-medium leading-tight tracking-wide text-muted-ink ${
                      d.group !== "shot" && PROMPT_DIMENSIONS.find((x) => x.group === d.group)?.key === d.key
                        ? "border-l border-border"
                        : ""
                    }`}
                  >
                    {d.label}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {shown.map((r) => {
                const isOpen = open === r.srcId;
                return (
                  <tr key={r.srcId} className="border-t border-border align-top">
                    <td className="sticky left-0 z-10 bg-card px-4 py-2">
                      <button
                        type="button"
                        onClick={() => setOpen(isOpen ? null : r.srcId)}
                        aria-expanded={isOpen}
                        className="text-left"
                      >
                        <span className="font-medium text-ink">{r.author}</span>{" "}
                        <span className="font-mono text-xs tabular-nums text-muted-ink">
                          {r.year ?? "n.d."}
                        </span>
                        <span className="ml-1.5 text-xs text-muted-ink">
                          {isOpen ? "▲" : "▼"}
                        </span>
                      </button>
                      {isOpen && (
                        <div className="mt-2 max-w-[52ch] space-y-2 border-l-2 border-forest pl-3">
                          <p className="font-mono text-xs text-muted-ink">
                            {r.prompts.length === 1
                              ? "1 prompt reported"
                              : `${r.prompts.length} prompts reported`}
                          </p>
                          <ul className="space-y-2.5">
                            {r.prompts.map((f, i) => (
                              <li key={`${f.item}-${i}`}>
                                <p className="font-mono text-xs text-muted-ink">
                                  {f.label}
                                  <span className="ml-1.5 text-border">TRIPOD {f.item}</span>
                                </p>
                                <blockquote className="mt-0.5 text-xs italic leading-relaxed text-ink">
                                  {f.text}
                                </blockquote>
                                {f.locator && (
                                  <p className="mt-0.5 font-mono text-xs text-muted-ink">
                                    {f.locator}
                                  </p>
                                )}
                              </li>
                            ))}
                          </ul>
                          <p className="text-xs text-muted-ink">{r.reading}</p>
                          <p className="font-mono text-xs text-muted-ink">
                            Temperature{" "}
                            <span className="text-ink">{r.temperature ?? "not reported"}</span>
                          </p>
                          <Link
                            href={`/nodes/${r.srcId}`}
                            className="inline-block text-xs text-forest hover:underline"
                          >
                            Open {r.srcId} page
                          </Link>
                        </div>
                      )}
                    </td>
                    {PROMPT_DIMENSIONS.map((d) => (
                      <td
                        key={d.key}
                        className={`px-1.5 py-2 text-center font-mono ${
                          d.group !== "shot" && PROMPT_DIMENSIONS.find((x) => x.group === d.group)?.key === d.key
                            ? "border-l border-border"
                            : ""
                        }`}
                      >
                        <Mark row={r} dim={d.key} />
                      </td>
                    ))}
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {shown.length === 0 && (
          <p className="mt-3 text-sm text-muted-ink">
            No source uses every selected tactic. Clear a filter.
          </p>
        )}
        {shown.length > 0 && active.length > 0 && (
          <p className="mt-2 text-xs text-muted-ink">
            {shown.length} of {rows.length} sources match.
          </p>
        )}
      </section>
    </>
  );
}
