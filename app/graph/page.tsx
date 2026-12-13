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
      {/* No visible title (JP, 2026-12-13); the heading stays for screen readers. */}
      <h1 className="sr-only">Discourse graph</h1>
      <GraphExplorer nodes={ALL_NODES} edges={ALL_EDGES} />
    </main>
  );
}
