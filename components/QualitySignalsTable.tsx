"use client";

import { useRail } from "@/components/NodeLayout";
import type { RowDetail } from "@/lib/qualitySignalDetail";
import ScaleTooltip from "@/components/ScaleTooltip";
import { TONE_BG, type Scale, type Tone } from "@/lib/scales";

export type SignalRow = {
  /** What is being assessed, e.g. "Data leakage". */
  label: string;
  /** Where this node landed on that signal's scale, e.g. "unresolved". */
  status: string;
  /** Omitted for a plain number with no good/bad scale (TRIPOD-LLM reporting %). */
  tone?: Tone;
  /** Anchor to the row in the Quality-appraisal or TRIPOD table, when there is one. */
  href?: string;
  /** Full scale + current key, so hovering still shows every possible level. */
  scale?: Scale;
  current?: string;
  /** One-line description shown above the scale on hover. */
  description?: string;
  /** Quality signal ids (lib/quality-labels.generated.json) this row shows. */
  signalIds?: string[];
  /** Detail behind the row; when absent the row stays a plain link. */
  detail?: RowDetail;
};

/** A band of rows under a category, e.g. Rigor › Validity. */
export type SignalSection = { subgroup?: string; rows: SignalRow[] };

export type SignalGroup = { name: string; sections: SignalSection[] };

/**
 * Every row opens the right sidebar with its detail (JP, 2026-12-13): the
 * whole row takes a click, and the name is a button for Tab, Enter and Space.
 * The open row stays highlighted.
 */
function Rows({ rows, groupKey }: { rows: SignalRow[]; groupKey: string }) {
  const rail = useRail();
  return (
    <>
      {rows.map((row) => {
        const key = `${groupKey}/${row.label}`;
        const selected = rail?.selectedKey === key;
        const open = (trigger: HTMLElement | null) =>
          rail?.openRow(
            {
              key,
              label: row.label,
              status: row.status,
              dot: row.tone ? TONE_BG[row.tone] : undefined,
              description: row.description,
              href: row.href,
              signalIds: row.signalIds,
              detail: row.detail,
            },
            trigger
          );
        const name = rail ? (
          <button
            type="button"
            aria-pressed={selected}
            onClick={(e) => {
              e.stopPropagation();
              open(e.currentTarget);
            }}
            className="cursor-pointer rounded-sm text-left underline decoration-dotted underline-offset-2 transition-colors hover:text-forest focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
          >
            {row.label}
          </button>
        ) : row.href ? (
          <a href={row.href} className="transition-colors hover:text-forest hover:underline">
            {row.label}
          </a>
        ) : (
          <span>{row.label}</span>
        );
        return (
          <tr
            key={row.label}
            onClick={rail ? (e) => open(e.currentTarget.querySelector("button")) : undefined}
            className={`border-t border-border/70 ${rail ? "cursor-pointer" : ""} ${
              selected
                ? "bg-forest/20 shadow-[inset_3px_0_0_var(--color-forest)]"
                : rail
                  ? "hover:bg-secondary-surface"
                  : ""
            }`}
          >
            <th scope="row" className="py-[3px] pl-1 pr-2 text-left align-baseline font-normal text-ink/90">
              {row.scale && row.current ? (
                <ScaleTooltip
                  scale={row.scale}
                  current={row.current}
                  description={row.description ?? `${row.label}: ${row.status}.`}
                >
                  {name}
                </ScaleTooltip>
              ) : (
                name
              )}
            </th>
            {/* The dot gets its own column so the dots stack on one vertical
                rule. Riding along with a right-aligned status made each dot sit
                wherever its wording happened to end, which is exactly the
                scanning cue a status column exists to provide. */}
            <td className="w-[14px] py-[3px] pr-1.5 align-baseline">
              {row.tone && (
                <span
                  className={`mt-[0.32rem] block h-[7px] w-[7px] rounded-full ${TONE_BG[row.tone]}`}
                  aria-hidden
                />
              )}
            </td>
            <td className="w-[116px] whitespace-nowrap py-[3px] align-baseline text-muted-ink">{row.status}</td>
          </tr>
        );
      })}
    </>
  );
}

/**
 * The quality signals as a nutrition-style panel.
 *
 * Two things drive the layout. Category names are printed once and their
 * sub-bands nest underneath, rather than "RIGOR" repeating over four separate
 * blocks; and the categories run in two columns so the panel is landscape
 * rather than a single long strip, which is what let the old chip cloud push
 * the article far down the page.
 *
 * Rules do the hierarchy the way a nutrition label does: a heavy rule opens the
 * panel, a medium rule separates categories, hairlines separate rows. Colour is
 * never the only signal — every dot is followed by its status in words.
 */
export default function QualitySignalsTable({ groups }: { groups: SignalGroup[] }) {
  const live = groups
    .map((g) => ({ ...g, sections: g.sections.filter((s) => s.rows.length > 0) }))
    .filter((g) => g.sections.length > 0);
  if (live.length === 0) return null;

  // The single tallest category gets its own column; everything else stacks in
  // the other. Ties and small panels fall back to a plain stack.
  const rowsIn = (g: SignalGroup) => g.sections.reduce((n, s) => n + s.rows.length, 0);
  const biggest = live.reduce((a, b) => (rowsIn(b) > rowsIn(a) ? b : a), live[0]);
  const tall = live.length > 2 && rowsIn(biggest) >= 6 ? biggest : null;

  return (
    <section
      aria-label="Quality signals"
      className="mt-2 pb-2 pt-1.5 text-xs leading-snug"
    >
      <p className="border-b-[3px] border-ink/45 pb-1 font-semibold tracking-[0.08em] text-ink/80">
        Quality signals
      </p>

      {/* Explicit columns rather than CSS `columns-2`: Rigor carries roughly as
          many rows as every other category combined, so letting the browser flow
          them balances on height and leaves one column half empty. */}
      <div className="grid items-start gap-x-7 sm:grid-cols-2">
        {[tall ? live.filter((g) => g !== tall) : live, tall ? [tall] : []].map((column, ci) => (
          <div key={ci}>
            {column.map((group) => (
              <div key={group.name}>
                <p className="mt-2 border-b border-ink/30 pb-[2px] font-semibold tracking-[0.06em] text-ink/75">
                  {group.name}
                </p>
                {group.sections.map((section, i) => (
                  <div key={section.subgroup ?? i} className={section.subgroup ? (i > 0 ? "mt-3" : "mt-1.5") : undefined}>
                    {section.subgroup && (
                      <p className="mb-0.5 text-xs font-medium text-muted-ink">
                        {section.subgroup}
                      </p>
                    )}
                    <table className="w-full table-fixed border-collapse">
                      <tbody>
                        <Rows rows={section.rows} groupKey={`${group.name}/${section.subgroup ?? ""}`} />
                      </tbody>
                    </table>
                  </div>
                ))}
              </div>
            ))}
          </div>
        ))}
      </div>
    </section>
  );
}
