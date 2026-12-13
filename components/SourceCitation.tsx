"use client";

import { CHIP_KEY_CLASS, KBD_CLASS } from "@/lib/ui";
import { useId, useState } from "react";
import { formatApaCitation } from "@/lib/apa";
import type { GraphNode } from "@/lib/data";

function CopyIcon() {
  return (
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" aria-hidden>
      <rect x="8" y="8" width="12" height="12" rx="1.5" />
      <path d="M5.5 15.5H5a1.5 1.5 0 0 1-1.5-1.5V5a1.5 1.5 0 0 1 1.5-1.5h9A1.5 1.5 0 0 1 15.5 5v.5" />
    </svg>
  );
}

function CheckIcon() {
  return (
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" aria-hidden>
      <path d="M4.5 12.5l5 5 10-11" />
    </svg>
  );
}

/**
 * A full APA 7th-edition citation in a bounded, copyable box. Hidden behind a
 * quiet "Show Citation" button in the page's toggle row (JP, 2026-12-13);
 * printing always shows it.
 */
export default function SourceCitation({ node }: { node: GraphNode }) {
  const citation = formatApaCitation(node);
  const [copied, setCopied] = useState(false);
  const [open, setOpen] = useState(false);
  const panelId = useId();

  if (!citation.hasData) return null;

  const plainText = `${citation.authors} (${citation.year}). ${citation.title}.${
    citation.container
      ? ` ${citation.container}${citation.volumeIssue ? `, ${citation.volumeIssue}` : ""}${citation.pages ? `, ${citation.pages}` : ""}.`
      : ""
  }${citation.url ? ` ${citation.url}` : ""}`;

  async function handleCopy() {
    try {
      await navigator.clipboard.writeText(plainText);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      // clipboard blocked (e.g. insecure context) — button just won't confirm
    }
  }

  return (
    <>
    <button
      type="button"
      onClick={() => setOpen((o) => !o)}
      aria-expanded={open}
      aria-controls={panelId}
      aria-keyshortcuts="C"
      data-page-key="c"
      className="inline-flex items-center gap-1.5 overflow-hidden rounded-full border border-border bg-card py-1 pl-2 pr-0 text-xs text-ink/80 transition-colors hover:border-forest/50 print:hidden"
    >
      <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className={`shrink-0 transition-transform ${open ? "rotate-180" : ""}`}>
        <path d="M6 9l6 6 6-6" />
      </svg>
      {open ? "Hide Citation" : "Show Citation"}
      <kbd aria-hidden className={`${KBD_CLASS} ${CHIP_KEY_CLASS}`}>
        C
      </kbd>
    </button>
    <div id={panelId} className={`order-last w-full ${open ? "block" : "hidden print:block"}`}>
    <div className="group relative max-w-full rounded-md bg-secondary-surface py-2.5 pl-3 pr-9">
      <p className="max-w-[36em] text-sm leading-relaxed text-ink/90">
        {citation.authors} ({citation.year}). {citation.title}.{" "}
        {citation.container && (
          <>
            <em>{citation.container}</em>
            {citation.volumeIssue && <em>, {citation.volumeIssue}</em>}
            {citation.pages && <>, {citation.pages}</>}.{" "}
          </>
        )}
        {citation.url && (
          <a href={citation.url} target="_blank" rel="noopener noreferrer" className="text-forest hover:underline">
            {citation.url}
          </a>
        )}
      </p>
      <button
        type="button"
        onClick={handleCopy}
        title={copied ? "Copied" : "Copy citation"}
        className="absolute right-2 top-2 rounded-md p-1.5 text-muted-ink transition-colors hover:bg-card hover:text-ink"
      >
        {copied ? <CheckIcon /> : <CopyIcon />}
      </button>
    </div>
    </div>
    </>
  );
}
