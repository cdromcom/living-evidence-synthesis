import { ALL_EDGES, ALL_NODES } from "@/lib/data";
import GraphExplorer from "@/components/GraphExplorer";

export const metadata = {
  title: "Graph — Living Evidence Synthesis",
  description:
    "An interactive map of how questions, claims, evidence, caveats and sources connect.",
};

export default function GraphPage() {
  const typeOf = new Map(ALL_NODES.map((n) => [n.id, n.type]));
  const papers = ALL_NODES.filter((n) => n.type === "SRC").length;
  const papersPerQuestion = new Map<string, Set<string>>();
  for (const e of ALL_EDGES) {
    const [q, s] = typeOf.get(e.from) === "QUE" ? [e.from, e.to] : [e.to, e.from];
    if (typeOf.get(q) === "QUE" && typeOf.get(s) === "SRC") {
      if (!papersPerQuestion.has(q)) papersPerQuestion.set(q, new Set());
      papersPerQuestion.get(q)!.add(s);
    }
  }
  const sharedQuestions = [...papersPerQuestion.values()].filter((s) => s.size > 1).length;
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-[1800px] px-4 py-5 sm:px-6">
      <div className="mx-auto max-w-6xl px-6">
        <h1 className="type-title font-semibold">
          {ALL_NODES.length} nodes from {papers} papers: each paper forms its own cluster, and{" "}
          {sharedQuestions} shared questions link papers together
        </h1>
        <p className="mt-1 max-w-[36em] text-sm text-muted-ink">
          Discourse graph of every node and link in the corpus. Filter by node type or curation
          status, then click any node to open its page.
        </p>
      </div>
      <div className="mt-3">
        <GraphExplorer nodes={ALL_NODES} edges={ALL_EDGES} />
      </div>
    </main>
  );
}
