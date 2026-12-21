import Link from "next/link";
import type { GraphEdge } from "@/lib/data";
import { EDGE_TYPE_LABELS, NODE_TYPE_ORDER, getNodeById } from "@/lib/data";
import NodeTypeBadge from "./NodeTypeBadge";
import { splitTier } from "@/lib/dgLabel";
import { Check, CircleHelp, CornerDownRight, Link2, Shapes, SlidersHorizontal, X, type LucideIcon } from "lucide-react";

/** A small icon per relation, at the end of the linked node's statement (JP, 2026-12-20), in place of the words. */
const RELATION_ICON: Record<string, LucideIcon> = {
  Supports: Check,
  Refutes: X,
  Addresses: CircleHelp,
  Qualifies: SlidersHorizontal,
  "Relates to": Link2,
  "Derived from": CornerDownRight,
  Instantiates: Shapes,
};

/**
 * One compact box in the right rail: a row per linked node type with its count;
 * each row opens (native <details>, so Tab and Enter work) to list its nodes.
 * Inbound and outbound links are merged; each link ends with a small icon for its relation
 * (JP, 2026-12-20), except "Mentions", which says nothing a reader can use (JP, 2026-12-13).
 */
export default function LinkedNodes({ nodeId, inbound, outbound }: { nodeId: string; inbound: GraphEdge[]; outbound: GraphEdge[] }) {
  // Each linked node with the relation(s) it has to this one, e.g. "Supports".
  const relations = new Map<string, Set<string>>();
  const add = (id: string, label: string) => {
    if (id === nodeId) return;
    if (!relations.has(id)) relations.set(id, new Set());
    if (label !== EDGE_TYPE_LABELS.mentions) relations.get(id)!.add(label);
  };
  for (const e of inbound) add(e.from, EDGE_TYPE_LABELS[e.type]);
  for (const e of outbound) add(e.to, EDGE_TYPE_LABELS[e.type]);
  const nodes = [...relations.keys()].map((id) => getNodeById(id)).filter((n) => n !== undefined);

  return (
    <section aria-labelledby="linked-nodes-heading">
      <h2 id="linked-nodes-heading" className="type-panel mb-2 border-b border-border pb-1.5 font-semibold text-ink">
        Linked nodes <span className="text-muted-ink">({nodes.length})</span>
      </h2>
      {nodes.length === 0 ? (
        <p className="text-sm text-muted-ink">None.</p>
      ) : (
        <ul className="space-y-1">
          {NODE_TYPE_ORDER.map((type) => {
            const ofType = nodes.filter((n) => n.type === type).sort((a, b) => a.id.localeCompare(b.id, "en", { numeric: true }));
            if (ofType.length === 0) return null;
            return (
              <li key={type}>
                <details className="linked-row group" data-linked-type={type}>
                  <summary aria-keyshortcuts={String(NODE_TYPE_ORDER.indexOf(type) + 1)} className="flex cursor-pointer list-none items-center gap-2 rounded-md px-1.5 py-1 text-sm hover:bg-ink/5 [&::-webkit-details-marker]:hidden">
                    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="shrink-0 text-muted-ink transition-transform group-open:rotate-90">
                      <path d="M9 6l6 6-6 6" />
                    </svg>
                    <NodeTypeBadge type={type} plural shortcut={String(NODE_TYPE_ORDER.indexOf(type) + 1)} />
                  </summary>
                  <ul className="mb-2 ml-6 mt-1 space-y-1.5">
                    {ofType.map((n) => {
                      // The ID and the Primary/Secondary tier are for screen readers only, with no hover preview (JP, 2026-12-20).
                      const { tier, text } = splitTier(n.title);
                      // The relation icon rides on the statement's last word, so it never drops onto a line of its own (JP, 2026-12-21).
                      const cut = text.trimEnd().lastIndexOf(" ");
                      const head = cut > 0 ? text.slice(0, cut + 1) : "";
                      const tail = cut > 0 ? text.trimEnd().slice(cut + 1) : text;
                      return (
                      <li key={n.id}>
                        <Link href={`/nodes/${n.id}`} className="block text-sm leading-snug text-ink/85 hover:text-forest">
                          <span className="dg-prefix">{n.id} {tier ? `${tier}: ` : ""}</span>
                          {head}
                          <span className="whitespace-nowrap">
                          {tail}
                          {[...relations.get(n.id)!].map((rel) => {
                            const Icon = RELATION_ICON[rel];
                            return Icon ? (
                              <span key={rel} role="img" aria-label={rel} title={rel} className="ml-1 inline-block whitespace-nowrap align-[-2px] text-muted-ink">
                                <Icon size={13} strokeWidth={2.25} aria-hidden />
                              </span>
                            ) : (
                              <span key={rel} className="ml-1 text-xs text-muted-ink">{rel}</span>
                            );
                          })}
                          </span>
                        </Link>
                      </li>
                      );
                    })}
                  </ul>
                </details>
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
