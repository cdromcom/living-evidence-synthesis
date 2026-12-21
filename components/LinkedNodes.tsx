import Link from "next/link";
import type { GraphEdge } from "@/lib/data";
import { EDGE_TYPE_LABELS, NODE_TYPE_ORDER, getNodeById } from "@/lib/data";
import NodeTypeBadge from "./NodeTypeBadge";
import { splitTier } from "@/lib/dgLabel";
/** Relations in the order their groups show (JP, 2026-12-21, design A: no mark per line, a muted label per group). */
const RELATION_ORDER = ["Supports", "Refutes", "Addresses", "Qualifies", "Relates to", "Derived from", "Instantiates"];

/**
 * One compact box in the right rail: a row per linked node type with its count;
 * each row opens (native <details>, so Tab and Enter work) to list its nodes.
 * Inbound and outbound links are merged and grouped by relation under small muted labels (JP, 2026-12-21, design A),
 * except "Mentions", which says nothing a reader can use (JP, 2026-12-13).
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
                  <div className="mb-2 ml-6 mt-1 space-y-2">
                    {(() => {
                      // One group per relation, in RELATION_ORDER; a node with several relations shows under the first.
                      // Nodes linked only by a mention come last, with no label.
                      const groups = new Map<string, typeof ofType>();
                      for (const n of ofType) {
                        const rels = [...relations.get(n.id)!];
                        const key = RELATION_ORDER.find((r) => rels.includes(r)) ?? rels[0] ?? "";
                        if (!groups.has(key)) groups.set(key, []);
                        groups.get(key)!.push(n);
                      }
                      const keys = [...groups.keys()].sort((x, y) => {
                        const i = (k: string) => (k === "" ? 99 : RELATION_ORDER.indexOf(k) === -1 ? 50 : RELATION_ORDER.indexOf(k));
                        return i(x) - i(y);
                      });
                      return keys.map((rel) => (
                        <div key={rel || "none"}>
                          {rel && <p className="group-label mb-1">{rel}</p>}
                          <ul className="space-y-1.5">
                            {groups.get(rel)!.map((n) => {
                              // The ID and the Primary/Secondary tier are for screen readers only, with no hover preview (JP, 2026-12-20).
                              const { tier, text } = splitTier(n.title);
                              return (
                                <li key={n.id}>
                                  <Link href={`/nodes/${n.id}`} className="block text-sm leading-snug text-ink/85 hover:text-forest">
                                    <span className="dg-prefix">{n.id} {tier ? `${tier}: ` : ""}</span>
                                    {text}
                                  </Link>
                                </li>
                              );
                            })}
                          </ul>
                        </div>
                      ));
                    })()}
                  </div>
                </details>
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
