import { ALL_EDGES, ALL_NODES } from "@/lib/data";
import GraphExplorer from "@/components/GraphExplorer";

export const metadata = {
  title: "Graph — Living Evidence Synthesis",
  description:
    "An interactive map of how questions, claims, evidence, caveats and sources connect.",
};

export default function GraphPage() {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-[1800px] px-4 py-5 sm:px-6">
      <h1 className="type-title font-semibold">Discourse graph</h1>
      <p className="mt-1 max-w-[36em] text-sm text-muted-ink">
        Every node and edge in the corpus, force-directed. Filter by node
        type or curation status, then click any node to open its page.
      </p>
      <div className="mt-3">
        <GraphExplorer nodes={ALL_NODES} edges={ALL_EDGES} />
      </div>
    </main>
  );
}
