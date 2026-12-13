import { ALL_EDGES, ALL_NODES } from "@/lib/data";
import GraphExplorer from "@/components/GraphExplorer";

export const metadata = {
  title: "Graph — Living Evidence Synthesis",
  description:
    "An interactive map of how questions, claims, evidence, caveats and sources connect.",
};

export default function GraphPage() {
  return (
    // Fills the viewport below the 57 px header (56 px bar plus its 1 px border);
    // at lg and wider the footer is hidden on this page (globals.css), so the
    // page itself never scrolls.
    <main id="main-content" tabIndex={-1} className="graph-page h-[calc(100dvh-57px)] overflow-hidden">
      {/* No visible title (JP, 2026-12-13); the heading stays for screen readers. */}
      <h1 className="sr-only">Discourse graph</h1>
      <GraphExplorer nodes={ALL_NODES} edges={ALL_EDGES} />
    </main>
  );
}
