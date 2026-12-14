import { Suspense } from "react";
import { getAllNodes, getDegree } from "@/lib/data";
import NodesExplorer, { type NodeListItem } from "@/components/NodesExplorer";

export const metadata = {
  title: "Nodes — Living Evidence Synthesis",
  description:
    "Browse and filter every question, claim, evidence item, caveat, source, and pattern in the graph.",
};

export default function NodesPage() {
  const nodes: NodeListItem[] = getAllNodes().map(({ id, type, title, shortLabel, tags, curationStatus, updated }) => ({
    id,
    type,
    title,
    shortLabel,
    tags,
    curationStatus,
    updated,
  }));
  const degrees = Object.fromEntries(nodes.map((n) => [n.id, getDegree(n.id)]));
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
      <h1 className="type-title font-semibold">All nodes</h1>
      <p className="mt-1 max-w-[36em] text-sm text-muted-ink">
        Every Question, Claim, Evidence, Caveat, Source, and Evidence Pattern
        node in the corpus. Search, filter by type or curation status, and
        sort.
      </p>
      <div className="mt-6">
        <Suspense>
          <NodesExplorer nodes={nodes} degrees={degrees} />
        </Suspense>
      </div>
    </main>
  );
}
