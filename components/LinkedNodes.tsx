import Link from "next/link";
import type { GraphEdge } from "@/lib/data";
import { NODE_TYPE_ORDER, getNodeById } from "@/lib/data";
import { NODE_TYPE_BG_CLASS, NODE_TYPE_LABELS, NODE_TYPE_ON_CLASS } from "@/lib/ui";

/**
 * One compact box in the right rail: a row per linked node type with its count;
 * each row opens (native <details>, so Tab and Enter work) to list its nodes.
 * Inbound and outbound links are merged; the article body says how each one
 * relates to this node.
 */
export default function LinkedNodes({ nodeId, inbound, outbound }: { nodeId: string; inbound: GraphEdge[]; outbound: GraphEdge[] }) {
  const ids = new Set<string>();
  for (const e of inbound) ids.add(e.from);
  for (const e of outbound) ids.add(e.to);
  ids.delete(nodeId);
  const nodes = [...ids].map((id) => getNodeById(id)).filter((n) => n !== undefined);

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
                <details className="linked-row group">
                  <summary className="flex cursor-pointer list-none items-center gap-2 rounded-md px-1.5 py-1 text-sm hover:bg-ink/5 [&::-webkit-details-marker]:hidden">
                    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="shrink-0 text-muted-ink transition-transform group-open:rotate-90">
                      <path d="M9 6l6 6-6 6" />
                    </svg>
                    <span className={`inline-flex rounded-full px-2 py-0.5 text-xs font-semibold ${NODE_TYPE_BG_CLASS[type]} ${NODE_TYPE_ON_CLASS[type]}`}>
                      {NODE_TYPE_LABELS[type]}
                    </span>
                    <span className="text-muted-ink">{ofType.length}</span>
                  </summary>
                  <ul className="mb-2 ml-6 mt-1 space-y-1.5">
                    {ofType.map((n) => (
                      <li key={n.id}>
                        <Link href={`/nodes/${n.id}`} title={n.title} className="block text-sm leading-snug text-ink/85 hover:text-forest hover:underline">
                          <span className="mono text-muted-ink">{n.id}</span> {n.title}
                        </Link>
                      </li>
                    ))}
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
