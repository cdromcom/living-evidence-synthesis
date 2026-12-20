// Server-only figures for the About page. Every number is counted from the
// graph build (lib/graph-data.generated.json) when the page is built; none is
// typed in by hand.
import { ALL_EDGES, ALL_NODES, getCounts, getNodeById, type GraphNode, type NodeType } from "@/lib/data";
import { OVERARCHING_RQ } from "@/components/home/home-data";

// The worked example: one claim with its evidence, caveats, source and
// question. Chosen because it is small enough to draw (4 evidence pages from
// one paper, 4 caveats, 1 question). Its text and every count come from the data.
const EXAMPLE_CLAIM = "CLM-146";
const EXAMPLE_EVIDENCE = "EVD-304";

function node(id: string): GraphNode {
  const n = getNodeById(id);
  if (!n) throw new Error(`About page example node ${id} is missing from the graph build`);
  return n;
}

function countEdges(from: NodeType, type: string, to: NodeType): number {
  let n = 0;
  for (const e of ALL_EDGES) {
    if (e.type === type && getNodeById(e.from)?.type === from && getNodeById(e.to)?.type === to) n++;
  }
  return n;
}

/** Claim -> question links. The graph build has no edge for these; each
 * question page lists the claims that answer it under "## Supported By" and
 * "## Refuted By". A claim in either section counts as answering the question. */
function claimQuestionLinks(): Map<string, Set<string>> {
  const byClaim = new Map<string, Set<string>>();
  for (const n of ALL_NODES) {
    if (n.type !== "QUE") continue;
    for (const heading of ["## Supported By", "## Refuted By"]) {
      const at = n.bodyMarkdown.indexOf(heading);
      if (at < 0) continue;
      const rest = n.bodyMarkdown.slice(at + heading.length);
      const end = rest.search(/\n## /);
      for (const m of (end < 0 ? rest : rest.slice(0, end)).matchAll(/\/nodes\/(CLM-\d+)/g)) {
        if (!byClaim.has(m[1])) byClaim.set(m[1], new Set());
        byClaim.get(m[1])!.add(n.id);
      }
    }
  }
  return byClaim;
}

/** "Ko et al. (2026)" from the APA fields on a source node. */
function shortCite(src: GraphNode): string {
  const authors = (src.extras.apaAuthors as { family?: string }[] | undefined) ?? [];
  const first = authors[0]?.family ?? src.title;
  const who = authors.length > 2 ? `${first} et al.` : authors.length === 2 ? `${first} and ${authors[1].family}` : first;
  return `${who} (${src.extras.apaYear ?? "n.d."})`;
}

/** First verbatim quote on a page and its citation ("Ko et al., 2026, p. 5, Results"). */
function firstQuote(n: GraphNode): { text: string; cite: string; page: string } {
  const m = n.bodyMarkdown.match(/^> "(.+?)"<span class="cite" data-cite="([^"]+)"/m);
  if (!m) throw new Error(`No quote on ${n.id}`);
  const page = m[2].match(/p\. ?\d+/)?.[0] ?? "";
  return { text: m[1], cite: m[2], page };
}

/** The plain-language finding under "## Evidence". */
function findingText(n: GraphNode): string {
  const m = n.bodyMarkdown.match(/## Evidence\n\n(.+)\n/);
  return m ? m[1] : n.title;
}

export type ExampleNode = { id: string; type: NodeType; title: string };
export type ExampleEdge = { from: string; to: string; kind: "qualifies" | "supports" | "answers" | "comes from" };

function getExample(c2q: Map<string, Set<string>>) {
  const claim = node(EXAMPLE_CLAIM);
  const evidenceIds = ALL_EDGES.filter((e) => e.type === "supports" && e.to === claim.id).map((e) => e.from);
  const edges: ExampleEdge[] = evidenceIds.map((id) => ({ from: id, to: claim.id, kind: "supports" }));
  const caveatIds: string[] = [];
  const sourceIds = new Set<string>();
  for (const e of ALL_EDGES) {
    if (!evidenceIds.includes(e.type === "qualifies" ? e.to : e.from)) continue;
    if (e.type === "qualifies") {
      if (!caveatIds.includes(e.from)) caveatIds.push(e.from);
      edges.push({ from: e.from, to: e.to, kind: "qualifies" });
    } else if (e.type === "derivedFrom") {
      sourceIds.add(e.to);
      edges.push({ from: e.from, to: e.to, kind: "comes from" });
    }
  }
  const questionIds = Array.from(c2q.get(claim.id) ?? []);
  for (const q of questionIds) edges.push({ from: claim.id, to: q, kind: "answers" });
  const pick = (id: string): ExampleNode => {
    const n = node(id);
    return { id: n.id, type: n.type, title: n.title };
  };

  const evidence = node(EXAMPLE_EVIDENCE);
  const source = node(Array.from(sourceIds)[0]);
  const question = node(questionIds[0]);
  const evidenceFromSource = ALL_EDGES.filter((e) => e.type === "derivedFrom" && e.to === source.id).length;
  const claimsForQuestion = Array.from(c2q.values()).filter((qs) => qs.has(question.id)).length;
  return {
    nodes: [
      ...caveatIds.map(pick),
      ...evidenceIds.map(pick),
      pick(claim.id),
      ...questionIds.map(pick),
      ...Array.from(sourceIds).map(pick),
    ],
    edges,
    claim: { ...pick(claim.id), evidence: evidenceIds.length, caveats: caveatIds.length },
    evidence: { ...pick(evidence.id), finding: findingText(evidence), quote: firstQuote(evidence) },
    source: { ...pick(source.id), cite: shortCite(source), evidence: evidenceFromSource },
    question: { ...pick(question.id), claims: claimsForQuestion },
  };
}

export function getAboutData() {
  const c2q = claimQuestionLinks();
  const sources = ALL_NODES.filter((n) => n.type === "SRC");
  // Quality signals: the appraisal tags recorded on each source page.
  const SIGNAL_PREFIXES = ["appraisal/", "rigor/", "transparency/", "integrity/", "top/", "trust/", "tripod-llm/"];
  const signalKinds = new Set<string>();
  let signals = 0;
  for (const s of sources) {
    for (const t of s.tags) {
      if (!SIGNAL_PREFIXES.some((p) => t.startsWith(p))) continue;
      signals++;
      signalKinds.add(t.split("/").slice(0, 2).join("/"));
    }
  }
  const evidence = ALL_NODES.filter((n) => n.type === "EVD");
  const statusCounts = new Map<string, number>();
  for (const n of ALL_NODES) statusCounts.set(n.curationStatus, (statusCounts.get(n.curationStatus) ?? 0) + 1);

  return {
    question: OVERARCHING_RQ,
    counts: getCounts(),
    totalPages: ALL_NODES.length,
    links: {
      qualifies: countEdges("CVT", "qualifies", "EVD"),
      supports: countEdges("EVD", "supports", "CLM"),
      derivedFrom: countEdges("EVD", "derivedFrom", "SRC"),
      answers: Array.from(c2q.values()).reduce((a, s) => a + s.size, 0),
    },
    evidenceWithScreenshot: evidence.filter((n) => n.bodyMarkdown.includes("[!grounding]")).length,
    signals,
    signalKinds: signalKinds.size,
    notReviewed: ALL_NODES.filter((n) => n.curationStatus !== "Human validated").length,
    statuses: Array.from(statusCounts.entries()).sort((a, b) => b[1] - a[1]),
    example: getExample(c2q),
  };
}

export type AboutData = ReturnType<typeof getAboutData>;
