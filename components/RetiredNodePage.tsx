import Link from "next/link";
import NodeTypeBadge from "./NodeTypeBadge";
import { NODE_TYPE_LABELS } from "@/lib/ui";
import { similarCurrentNodes, type RetiredNode } from "@/lib/retired";

/**
 * The page a retired node ID opens (design review fix 1, 2026-12-20): what the node was,
 * why it is gone, and the current nodes whose titles read most like it. The matches are by
 * shared words only, so the page says they are not confirmed replacements; a review verdict
 * stored under the old ID is not moved onto them.
 */
export default function RetiredNodePage({ retired }: { retired: RetiredNode }) {
  const similar = similarCurrentNodes(retired);
  const label = NODE_TYPE_LABELS[retired.type].toLowerCase();
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-3xl px-4 py-12 sm:px-6">
      <div className="flex flex-wrap items-center gap-2">
        <NodeTypeBadge type={retired.type} id={retired.id} />
        <span className="rounded-full border border-border px-2.5 py-0.5 text-xs font-semibold text-muted-ink">Retired</span>
      </div>
      <h1 className="type-title mt-4 font-semibold">{retired.title}</h1>
      <p className="mt-4 max-w-[36em] text-muted-ink">
        This {label} is no longer in the graph. {retired.reason} The ID {retired.id} is never given to another node, so a
        link or review verdict that uses it still points here.
      </p>

      {similar.length > 0 && (
        <section className="mt-10" aria-labelledby="similar-heading">
          <h2 id="similar-heading" className="type-h2 font-semibold">
            Current {NODE_TYPE_LABELS[retired.type].toLowerCase()} nodes with similar wording
          </h2>
          <p className="mt-1 text-sm text-muted-ink">Matched on shared words in the title, not checked by a person.</p>
          <ul className="mt-4 space-y-3">
            {similar.map((n) => (
              <li key={n.id} className="flex items-start gap-3">
                <NodeTypeBadge type={n.type} id={n.id} />
                <Link href={`/nodes/${n.id}`} className="link-quiet">
                  {n.title}
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      <nav className="mt-10 flex flex-wrap gap-3 text-sm" aria-label="Other ways in">
        <Link href="/nodes" className="btn-quiet">Browse all nodes</Link>
        <Link href="/graph" className="btn-quiet">Open the graph</Link>
        <Link href="/" className="btn-quiet">Home</Link>
      </nav>
    </main>
  );
}
