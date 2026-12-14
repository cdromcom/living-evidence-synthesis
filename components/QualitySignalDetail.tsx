"use client";

import { useId, useState } from "react";
import type { RowDetail, SignalSection, ToolCheck } from "@/lib/qualitySignalDetail";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** "2026-11-26T20:00:00Z" becomes "26 Nov 2026". Done by hand so server and browser agree. */
function formatDate(iso: string): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso);
  if (!m) return "";
  return `${Number(m[3])} ${MONTHS[Number(m[2]) - 1]} ${m[1]}`;
}

const words = (id: string) => {
  const s = id.replace(/-/g, " ");
  return s.charAt(0).toUpperCase() + s.slice(1);
};

const AGREEMENT: Record<string, string> = {
  agree: "All raters agree.",
  majority: "A majority of raters agree.",
  "no-majority": "No majority among the raters.",
};

const TOOL_STATUS: Record<string, string> = {
  ok: "No issue found",
  flag: "Needs a look",
  unavailable: "Could not be checked",
};

function reading(score: number | null): string {
  if (score === null) return "no score";
  if (score >= 0.8) return "supports the rating";
  if (score >= 0.5) return "partly supports the rating";
  return "does not support the rating";
}

/** Justification text, closed until clicked; every justification in the sidebar starts closed (JP, 2026-12-13). */
function Justification({ label = "Justification", children }: { label?: string; children: React.ReactNode }) {
  return (
    <details className="group mt-1.5">
      <summary className="flex w-fit cursor-pointer list-none items-center gap-1.5 rounded text-xs font-medium text-muted-ink hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest [&::-webkit-details-marker]:hidden">
        <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" aria-hidden className="shrink-0 transition-transform group-open:rotate-180">
          <path d="M5 9l7 7 7-7" />
        </svg>
        {label}
      </summary>
      <div className="mt-1.5">{children}</div>
    </details>
  );
}

function ToolCheckItem({ check }: { check: ToolCheck }) {
  const date = formatDate(check.checked_utc);
  const tool = check.url ? (
    <a href={check.url} target="_blank" rel="noreferrer" className="underline hover:text-forest">
      {check.tool}
    </a>
  ) : (
    check.tool
  );
  return (
    <li className="border-t border-border/70 py-2 first:border-t-0">
      <p className="font-medium">{check.label}</p>
      {check.result && <p>{check.result}</p>}
      {check.detail && (
        <Justification label="Details">
          <p className="text-muted-ink">{check.detail}</p>
        </Justification>
      )}
      <p className="mt-0.5 text-xs text-muted-ink">
        {TOOL_STATUS[check.status] ?? words(check.status)}. Checked {date && `on ${date} `}with {tool}.
      </p>
    </li>
  );
}

/** A rater's screenshot, collapsed to one line until it is opened (JP, 2026-12-13). */
function ScreenshotToggle({ file, page, rater }: { file: string; page: string | null; rater: string }) {
  const [open, setOpen] = useState(false);
  const id = useId();
  return (
    <div className="mt-2">
      <button
        type="button"
        aria-expanded={open}
        aria-controls={id}
        onClick={() => setOpen((o) => !o)}
        className="flex items-center gap-1.5 rounded text-xs text-muted-ink hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
      >
        <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" aria-hidden className={`shrink-0 transition-transform ${open ? "rotate-180" : ""}`}>
          <path d="M5 9l7 7 7-7" />
        </svg>
        {page ? `Screenshot, ${page}` : "Screenshot"}
      </button>
      <div id={id} hidden={!open}>
        {open && (
          <a href={`/quality-signals/${file}`} target="_blank" rel="noreferrer" className="mt-1.5 block">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={`/quality-signals/${file}`}
              alt={`Screenshot of the page with the quote from ${rater}`}
              className="max-h-64 w-full rounded border border-border object-contain object-left"
            />
          </a>
        )}
      </div>
    </div>
  );
}

function RatingBlocks({ ratings }: { ratings: SignalSection["ratings"] }) {
  return (
    <>
      {ratings.map((r, i) => {
        const where = [r.locator, r.pdf_page != null && `PDF page ${r.pdf_page}`, r.printed_page && `printed page ${r.printed_page}`]
          .filter(Boolean)
          .join(", ");
        return (
          <div key={`${r.rater}-${i}`} className="mt-3 rounded-md border border-border bg-card p-3">
            <p className="font-medium">
              {r.rater}: <span className="font-normal">{words(r.rating)}</span>
            </p>
            {(r.quote || where || r.screenshot) && (
              <Justification>
                {r.quote && (
                  <blockquote className="border-l-2 border-ink/25 pl-2.5 text-muted-ink">
                    {r.quote}
                  </blockquote>
                )}
                {where && <p className="mt-1 text-xs text-muted-ink">{where}</p>}
                {r.screenshot && (
                  <ScreenshotToggle
                    file={r.screenshot}
                    page={r.pdf_page != null ? `PDF page ${r.pdf_page}` : r.printed_page ? `printed page ${r.printed_page}` : null}
                    rater={r.rater}
                  />
                )}
              </Justification>
            )}
          </div>
        );
      })}
    </>
  );
}

function VerifierChecks({ checks }: { checks: SignalSection["checks"] }) {
  if (checks.length === 0) return null;
  return (
    <div className="mt-3">
      <h4 className="type-label">Verifier checks</h4>
      <ul className="mt-1">
        {checks.map((c, i) => (
          <li key={`${c.verifier}-${i}`} className="py-0.5">
            {c.note ? (
              // The verifier's reasoning stays hidden until opened (JP, 2026-12-13).
              <details className="group">
                <summary className="flex cursor-pointer list-none items-baseline gap-1.5 rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest [&::-webkit-details-marker]:hidden">
                  <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" aria-hidden className="mt-1 shrink-0 self-start text-muted-ink transition-transform group-open:rotate-180">
                    <path d="M5 9l7 7 7-7" />
                  </svg>
                  <span>
                    {c.verifier.replace(/^Claude /, "")}: {reading(c.score)}
                    {c.score !== null && <small className="ml-1.5 text-xs text-muted-ink">{c.score.toFixed(2)}</small>}
                  </span>
                </summary>
                <span className="mt-0.5 block pl-4 text-muted-ink">{c.note}</span>
              </details>
            ) : (
              <span className="flex items-baseline gap-1.5">
                <span aria-hidden className="w-[10px] shrink-0" />
                <span>
                  {c.verifier.replace(/^Claude /, "")}: {reading(c.score)}
                  {c.score !== null && <small className="ml-1.5 text-xs text-muted-ink">{c.score.toFixed(2)}</small>}
                </span>
              </span>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}

function Section({ section, showHeading }: { section: SignalSection; showHeading: boolean }) {
  const final = words(section.final);
  return (
    <section className="mt-5 first:mt-0" aria-label={showHeading ? section.label : undefined}>
      {showHeading ? (
        <h3 className="border-b border-ink/30 pb-1 text-sm font-semibold">
          {section.label}: <span className="font-normal">{final}</span>
        </h3>
      ) : (
        <p className="text-sm font-semibold">Result: {final}</p>
      )}
      {section.summary && (
        <Justification label="Summary of the ratings">
          <p>{section.summary}</p>
        </Justification>
      )}
      {section.ratings.length > 0 && (
        <p className="mt-1 text-xs text-muted-ink">{AGREEMENT[section.agreement] ?? ""}</p>
      )}
      <RatingBlocks ratings={section.ratings} />
      <VerifierChecks checks={section.checks} />

      {section.toolChecks.length > 0 && (
        <div className="mt-3">
          <h4 className="type-label">Tool checks</h4>
          <ul>
            {section.toolChecks.map((t) => (
              <ToolCheckItem key={t.id} check={t} />
            ))}
          </ul>
        </div>
      )}
    </section>
  );
}

const TRIPOD_DOT: Record<string, string> = {
  fully: "bg-green-600",
  partial: "bg-amber-500",
  "not-reported": "bg-red-600",
  "not-applicable": "bg-muted-ink/50",
};

function TripodItem({ item }: { item: SignalSection }) {
  const label = item.label.replace(/^TRIPOD-LLM /, "");
  const head = (
    <>
      <span aria-hidden className={`mt-[0.35rem] h-[7px] w-[7px] shrink-0 rounded-full ${TRIPOD_DOT[item.final] ?? "bg-muted-ink/50"}`} />
      <span className="min-w-0 flex-1">{label}</span>
      <span className="shrink-0 text-muted-ink">{words(item.final)}</span>
    </>
  );
  const differs = item.matchesVault === false && item.vaultValue;
  const note = differs ? (
    <p className="pb-1 pl-[15px] text-xs text-muted-ink">Earlier table on this site: {words(item.vaultValue as string)}</p>
  ) : null;
  const expandable = item.ratings.length > 0 || Boolean(item.summary);
  return (
    <li className="border-t border-border/70 first:border-t-0">
      {expandable ? (
        <details className="group">
          <summary className="flex cursor-pointer items-baseline gap-2 py-1 marker:content-none [&::-webkit-details-marker]:hidden">
            {head}
          </summary>
          {note}
          <div className="pb-2 pl-[15px]">
            {item.summary && (
              <Justification label="Summary of the ratings">
                <p>{item.summary}</p>
              </Justification>
            )}
            <RatingBlocks ratings={item.ratings} />
            <VerifierChecks checks={item.checks} />
          </div>
        </details>
      ) : (
        <>
          <div className="flex items-baseline gap-2 py-1">{head}</div>
          {note}
        </>
      )}
    </li>
  );
}

function TripodBody({ tripod }: { tripod: NonNullable<RowDetail["tripod"]> }) {
  const { summary: s, items } = tripod;
  const todo = items.filter((i) => i.final === "partial" || i.final === "not-reported");
  const fully = items.filter((i) => i.final === "fully");
  const na = items.filter((i) => i.final === "not-applicable");
  return (
    <>
      <p className="text-sm font-semibold">
        {s.fully} fully, {s.partial} partial, {s["not-reported"]} not reported, {s["not-applicable"]} not applicable.
      </p>
      <p className="mt-1 text-muted-ink">
        {s.pct}% of the {s.applicable} applicable items reported (partial counts as half).
      </p>
      {todo.length > 0 && (
        <>
          <h3 className="type-label mt-4">Partial or not reported</h3>
          <ul>{todo.map((i) => <TripodItem key={i.id} item={i} />)}</ul>
        </>
      )}
      {fully.length > 0 && (
        <>
          <h3 className="type-label mt-4">Fully reported</h3>
          <ul>{fully.map((i) => <TripodItem key={i.id} item={i} />)}</ul>
        </>
      )}
      {na.length > 0 && (
        <details className="mt-4">
          <summary className="cursor-pointer text-xs font-semibold text-muted-ink">
            Not applicable ({na.length})
          </summary>
          <ul>{na.map((i) => <TripodItem key={i.id} item={i} />)}</ul>
        </details>
      )}
    </>
  );
}

/** The detail behind one Quality signals row, shown in the right sidebar (components/NodeLayout.tsx). */
export function SignalDetailBody({ detail }: { detail: RowDetail }) {
  const many = detail.sections.length > 1;
  return (
    <>
      {detail.tripod && <TripodBody tripod={detail.tripod} />}
      {detail.sections.map((s) => (
        <Section key={s.id} section={s} showHeading={many} />
      ))}
      {detail.paperChecks.length > 0 && (
        <details className="mt-6 border-t border-border pt-3">
          <summary className="cursor-pointer text-sm font-semibold">Checks on the paper</summary>
          <ul className="mt-1">
            {detail.paperChecks.map((t) => (
              <ToolCheckItem key={t.id} check={t} />
            ))}
          </ul>
        </details>
      )}
    </>
  );
}
