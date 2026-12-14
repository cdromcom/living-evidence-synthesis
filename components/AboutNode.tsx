"use client";

import { useEffect, useState, type ReactNode } from "react";
import type { Disclosure } from "@/lib/markdown";

type Part = "ai" | "properties" | "references";

/**
 * The end of a node page, as a short labelled list for skimming (JP,
 * 2026-12-14): who drafted it, when, whether a person has checked it, and
 * Properties and References toggles that open their content under the list.
 */
export default function AboutNode({
  aiUse,
  properties,
  references,
  created,
  updated,
}: {
  aiUse: Disclosure | null;
  properties: Disclosure | null;
  references: ReactNode | null;
  created: string | null;
  updated: string | null;
}) {
  const [open, setOpen] = useState<Part | null>(null);

  // Old links to #references or #properties still land on their content.
  useEffect(() => {
    const fromHash = () => {
      const h = window.location.hash.slice(1);
      if (h === "references" || h === "properties") setOpen(h);
    };
    fromHash();
    window.addEventListener("hashchange", fromHash);
    return () => window.removeEventListener("hashchange", fromHash);
  }, []);

  // "Gemini 4 Neon, GPT-6.2 Sol · 2026-12-06 · not yet human-checked"
  const [models, date, ...rest] = (aiUse?.summary ?? "").split(" · ");
  const status = rest.join(" · ");

  const toggle = (part: Part, label: string) => (
    <button
      type="button"
      aria-expanded={open === part}
      aria-controls={part === "ai" ? "ai-use" : part}
      onClick={() => setOpen(open === part ? null : part)}
      className="underline decoration-dotted underline-offset-2 hover:text-forest"
    >
      {label}
    </button>
  );

  const rows: [string, ReactNode][] = [];
  if (aiUse) {
    rows.push(["Drafted by", <>{models} {toggle("ai", "AI use details")}</>]);
    if (date && date !== created) rows.push(["Date", date]);
    if (status) rows.push(["Checked", status.charAt(0).toUpperCase() + status.slice(1)]);
  }
  if (created) rows.push(["Created", created]);
  if (updated) rows.push(["Updated", updated]);
  const more: ReactNode[] = [];
  if (properties) more.push(<span key="p">{toggle("properties", "Properties")}</span>);
  if (references) more.push(<span key="r">{toggle("references", "References")}</span>);
  if (more.length) rows.push(["More", <>{more.map((m, i) => <span key={i}>{i > 0 && <span aria-hidden="true"> · </span>}{m}</span>)}</>]);
  if (rows.length === 0) return null;

  return (
    <div id="about-node" className="mt-12 border-t border-border pt-3 text-sm text-muted-ink">
      <p className="type-label mb-2">About this node</p>
      <dl className="grid max-w-[var(--measure)] grid-cols-[6.5rem_minmax(0,1fr)] gap-x-4 gap-y-1 leading-relaxed">
        {rows.map(([label, value]) => (
          <div key={label} className="contents">
            <dt className="font-medium text-ink/80">{label}</dt>
            <dd className="m-0">{value}</dd>
          </div>
        ))}
      </dl>
      <div id="about-node-panel" className="mt-3 empty:hidden">
        {open === "ai" && aiUse && (
          <div id="ai-use" className="prose-node about-node-body" dangerouslySetInnerHTML={{ __html: aiUse.html }} />
        )}
        {open === "properties" && properties && (
          <div id="properties" className="prose-node about-node-body" dangerouslySetInnerHTML={{ __html: properties.html }} />
        )}
        {open === "references" && references && <div id="references">{references}</div>}
      </div>
    </div>
  );
}
