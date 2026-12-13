"use client";

import { CHIP_KEY_CLASS, KBD_CLASS } from "@/lib/ui";
import { useId, useState } from "react";

function ChevronGlyph({ expanded }: { expanded: boolean }) {
  return (
    <svg
      width="10"
      height="10"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={2.4}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden
      className={`shrink-0 transition-transform ${expanded ? "rotate-180" : ""}`}
    >
      <path d="M5 9l7 7 7-7" />
    </svg>
  );
}

/**
 * Collapses the whole Transparency/Openness/Rigor/Integrity chip block
 * behind one toggle, so a node with data in every group doesn't push the
 * article content four labeled blocks down by default. The button text
 * itself stays static ("Show Quality Signals" / "Hide Quality Signals", JP 2026-12-13) — `summary` (which
 * categories have data) is exposed only as an aria-label, so sighted users
 * get a short, stable label and screen-reader users still get the
 * category rundown before deciding whether to activate it.
 */
export default function CollapsibleSignalBlock({
  summary,
  subject,
  children,
}: {
  summary: string;
  /** What the signals describe, e.g. "this evidence" or "this source". */
  subject: string;
  children: React.ReactNode;
}) {
  const [expanded, setExpanded] = useState(false);
  const panelId = useId();

  // A fragment: the button sits in the page's toggle row (beside "Show
  // Citation" on Source pages) and the panel takes its own full-width line
  // below that row, as wide as the reading column (JP, 2026-12-13).
  return (
    <>
      <button
        type="button"
        onClick={() => setExpanded((e) => !e)}
        aria-label={expanded ? `Hide Quality Signals for ${subject}` : `Show Quality Signals for ${subject}: ${summary}`}
        aria-expanded={expanded}
        aria-controls={panelId}
        aria-keyshortcuts="Q"
        data-page-key="q"
        className="inline-flex items-center gap-1.5 overflow-hidden rounded-full border border-border bg-card py-1 pl-2 pr-0 text-xs text-ink/80 transition-colors hover:border-forest/50"
      >
        <ChevronGlyph expanded={expanded} />
        {expanded ? "Hide Quality Signals" : "Show Quality Signals"}
        <kbd aria-hidden className={`${KBD_CLASS} ${CHIP_KEY_CLASS}`}>
          Q
        </kbd>
      </button>
      <div id={panelId} hidden={!expanded} className="order-last w-full space-y-3">
        {expanded && children}
      </div>
    </>
  );
}
