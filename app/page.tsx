import Link from "next/link";
import { getBestSupportedClaims, getCounts, getCurationStatusMatrix, NODE_TYPE_ORDER } from "@/lib/data";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import { NODE_TYPE_LABELS } from "@/lib/ui";

export default function HomePage() {
  const counts = getCounts();
  const bestSupported = getBestSupportedClaims(6);
  // The review notice is worded from the curation-status data (the /review matrix):
  // e.g. "initial AI draft for 877 question, claim, evidence, and caveat nodes; test, not validated for 36 source nodes".
  const matrix = getCurationStatusMatrix();
  const byStatus = new Map<string, { n: number; types: (keyof typeof NODE_TYPE_LABELS)[] }>();
  for (const t of NODE_TYPE_ORDER) {
    for (const [status, n] of Object.entries(matrix[t])) {
      const entry = byStatus.get(status) ?? { n: 0, types: [] };
      entry.n += n;
      entry.types.push(t);
      byStatus.set(status, entry);
    }
  }
  // Full type names, not the QUE/CLM/EVD/CVT/SRC abbreviations (Dannaway p. 200).
  const listTypes = (codes: (keyof typeof NODE_TYPE_LABELS)[]) => {
    const types = codes.map((t) => NODE_TYPE_LABELS[t].toLowerCase());
    return types.length <= 2 ? types.join(" and ") : `${types.slice(0, -1).join(", ")}, and ${types[types.length - 1]}`;
  };
  // Statuses that mean no human has validated the node yet (e.g. "Initial AI draft", "Test, not validated").
  const unreviewed = Array.from(byStatus.entries())
    .filter(([status]) => /draft|not validated/i.test(status))
    .reduce((sum, [, { n }]) => sum + n, 0);
  const total = Array.from(byStatus.values()).reduce((sum, { n }) => sum + n, 0);
  const statusSummary = Array.from(byStatus.entries())
    .map(([status, { n, types }]) => `${status.charAt(0).toLowerCase()}${status.slice(1)} for ${n} ${listTypes(types)} nodes`)
    .join("; ");

  const statTiles: { type: keyof typeof counts; description: string }[] = [
    { type: "QUE", description: "Open questions the corpus addresses" },
    { type: "CLM", description: "Generalizations across evidence" },
    { type: "EVD", description: "Single-source observations" },
    { type: "CVT", description: "Caveats qualifying evidence" },
    { type: "SRC", description: "Source papers included" },
  ];

  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-12 sm:px-6">
      <section className="max-w-3xl">
        <h1 className="text-4xl font-semibold leading-[1.1] tracking-[-0.025em] sm:text-5xl">
          How well can AI models evaluate scholarly research?
        </h1>
        <p className="mt-4 max-w-[36em] text-sm text-muted-ink">
          {unreviewed === total ? "All" : `${unreviewed} of`} {total} nodes are AI drafts or test entries still under human
          review. Curation status: {statusSummary}. Check the source paper before relying on a finding.{" "}
          <Link href="/review" className="text-forest underline">
            See review status
          </Link>
        </p>
        <div className="mt-6 flex flex-wrap gap-3">
          {/* No prefetch: /graph loads the whole graph (about 4 MB). */}
          <Link
            href="/graph"
            prefetch={false}
            className="rounded-md bg-forest px-4 py-2 text-sm font-medium text-paper transition-opacity hover:opacity-90"
          >
            Explore the graph
          </Link>
          <Link
            href="/nodes"
            className="rounded-md border border-border px-4 py-2 text-sm font-medium hover:bg-muted-surface"
          >
            Browse all nodes
          </Link>
        </div>
      </section>

      <section className="mt-14" aria-labelledby="corpus-heading">
        <h2 id="corpus-heading" className="type-h2 font-semibold">
          What the graph holds
        </h2>
        <p className="mt-1 text-sm text-muted-ink">
          Each level supports the one before it: evidence backs claims, claims answer questions, and caveats qualify evidence.
        </p>
        <ul className="mt-4 grid grid-cols-2 border-y border-border sm:grid-cols-5">
          {statTiles.map(({ type, description }) => (
            <li key={type} className="border-b border-border odd:border-r sm:border-b-0 sm:border-r sm:last:border-r-0">
              <Link
                href={`/nodes?type=${type}`}
                className="block h-full px-4 py-4 transition-colors hover:bg-secondary-surface"
              >
                <NodeTypeBadge type={type} plural />
                <div className="mt-3 font-heading text-4xl font-semibold leading-none">{counts[type]}</div>
                <div className="mt-2 text-sm text-muted-ink">{description}</div>
              </Link>
            </li>
          ))}
        </ul>
      </section>

      <section className="mt-14">
        <h2 className="type-h2 font-semibold text-ink">
          Claims with the most supporting evidence
        </h2>
        <p className="mt-1 text-sm text-muted-ink">
          Ranked by the number of distinct supporting evidence nodes, not by study quality. Several evidence nodes can come
          from the same paper.
        </p>
        <ol className="mt-4 space-y-3">
          {bestSupported.map(({ node, supportCount }, idx) => (
            <li key={node.id}>
              <Link
                href={`/nodes/${node.id}`}
                className="flex items-start gap-4 rounded-lg border border-border bg-card p-4 transition-colors hover:border-forest/40"
              >
                <span className="mono w-6 shrink-0 pt-0.5 text-right text-muted-ink">
                  {idx + 1}
                </span>
                <div className="min-w-0 flex-1">
                  <div className="mb-1 flex items-center gap-2">
                    <NodeTypeBadge type={node.type} />
                    <span className="mono text-xs text-muted-ink" title={`${NODE_TYPE_LABELS[node.type]} node ${node.id}`}>
                      {node.id}
                    </span>
                    {/* In the badge row, so the title keeps the card's full width on phones. */}
                    <span className="mono ml-auto shrink-0 rounded-full bg-accent-wash px-2.5 py-1 text-xs font-semibold text-forest">
                      {supportCount} evidence
                    </span>
                  </div>
                  <p className="font-medium leading-normal">{node.title}</p>
                </div>
              </Link>
            </li>
          ))}
        </ol>
      </section>

      <section className="mt-14 grid gap-3 sm:grid-cols-2">
        {[
          // Hidden (JP, 2026-12-07): the Narratives card, replaced by the Synthesis canvas in the top menu.
          // {
          // href: "/narratives",
          // title: "Narratives",
          // body: "Hand-composed essays reading through the strongest findings, citing directly into the graph.",
          // },
          {
            href: "/review",
            title: "Review status",
            body: "Curation-status breakdown per node type, plus the ✓ ✎ ✗ ⟳ verdict vocabulary.",
          },
          {
            href: "/about",
            title: "About the method",
            body: "How discourse nodes are extracted, and how human-AI teaming curates them.",
          },
        ].map((c) => (
          <Link
            key={c.href}
            href={c.href}
            className="rounded-lg border border-border bg-card p-5 transition-colors hover:border-forest/40"
          >
            <h3 className="type-h3 font-semibold">{c.title}</h3>
            <p className="mt-1.5 text-sm text-muted-ink">{c.body}</p>
          </Link>
        ))}
      </section>
    </main>
  );
}
