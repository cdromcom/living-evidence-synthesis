"use client";

import { useEffect, useState, type ReactNode } from "react";
import type { Disclosure } from "@/lib/markdown";

type Part = "ai" | "properties" | "references";

/**
 * The quiet last line of a node page: who drafted it and when, whether a
 * person has checked it, and small Properties and References disclosures
 * that open their content right under the line.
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

  const items: ReactNode[] = [];
  if (aiUse) {
    items.push(
      <span key="ai">
        {toggle("ai", "AI draft")} ({models}){date ? `, ${date}` : ""}
        {status ? `, ${status}` : ""}
      </span>
    );
  }
  if (created) items.push(<span key="c">Created {created}</span>);
  if (updated) items.push(<span key="u">Updated {updated}</span>);
  if (properties) items.push(<span key="p">{toggle("properties", "Properties")}</span>);
  if (references) items.push(<span key="r">{toggle("references", "References")}</span>);
  if (items.length === 0) return null;

  return (
    <div id="about-node" className="mt-12 border-t border-border pt-3 text-sm text-muted-ink">
      <p className="max-w-[var(--measure)] leading-relaxed">
        <span className="font-medium">About this node:</span>{" "}
        {items.map((it, i) => (
          <span key={i}>
            {i > 0 && <span aria-hidden="true"> · </span>}
            {it}
          </span>
        ))}
      </p>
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
