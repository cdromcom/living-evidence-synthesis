import graphData from "./graph-data.generated.json";
import {
  NODE_TYPE_ORDER,
  getForensicSignalsForEvd,
  type ForensicSignal,
  type GraphEdge,
  type GraphNode,
  type NodeType,
  type ReportingCompliance,
  type StatisticalConsistencyStatus,
} from "./data-shared";

export * from "./data-shared";

const data = graphData as { nodes: GraphNode[]; edges: GraphEdge[] };

export const ALL_NODES: GraphNode[] = data.nodes;
export const ALL_EDGES: GraphEdge[] = data.edges;

const nodeById = new Map(ALL_NODES.map((n) => [n.id, n]));

export function getNodeById(id: string): GraphNode | undefined {
  return nodeById.get(id);
}

export function getAllNodes(): GraphNode[] {
  return ALL_NODES;
}

export function getNodesByType(type: NodeType): GraphNode[] {
  return ALL_NODES.filter((n) => n.type === type);
}

export function getInboundEdges(id: string): GraphEdge[] {
  return ALL_EDGES.filter((e) => e.to === id);
}

export function getOutboundEdges(id: string): GraphEdge[] {
  return ALL_EDGES.filter((e) => e.from === id);
}

export function getDegree(id: string): number {
  return ALL_EDGES.filter((e) => e.from === id || e.to === id).length;
}

export function getCounts(): Record<NodeType, number> {
  const counts = { QUE: 0, CLM: 0, EVD: 0, CVT: 0, SRC: 0 } as Record<
    NodeType,
    number
  >;
  for (const n of ALL_NODES) counts[n.type]++;
  return counts;
}

/** Claims ranked by number of distinct EVD nodes that support them (EVD --supports--> CLM); other source types are ignored. */
export function getBestSupportedClaims(limit = 6) {
  const supporters = new Map<string, Set<string>>();
  for (const e of ALL_EDGES) {
    if (e.type !== "supports") continue;
    if (getNodeById(e.to)?.type !== "CLM" || getNodeById(e.from)?.type !== "EVD") continue;
    if (!supporters.has(e.to)) supporters.set(e.to, new Set());
    supporters.get(e.to)!.add(e.from);
  }
  return Array.from(supporters.entries())
    .map(([id, evdIds]) => ({ node: getNodeById(id)!, supportCount: evdIds.size }))
    .filter((x) => x.node)
    .sort((a, b) => b.supportCount - a.supportCount)
    .slice(0, limit);
}

/** Curation status distribution per node type, for the /review dashboard. */
export function getCurationStatusMatrix(): Record<
  NodeType,
  Record<string, number>
> {
  const matrix = {} as Record<NodeType, Record<string, number>>;
  for (const t of NODE_TYPE_ORDER) matrix[t] = {};
  for (const n of ALL_NODES) {
    matrix[n.type][n.curationStatus] = (matrix[n.type][n.curationStatus] || 0) + 1;
  }
  return matrix;
}

/** Rolls up forensic signals from every EVD node derivedFrom a given source. */
export function getForensicSignalsForSource(srcId: string): ForensicSignal[] {
  const evdIds = ALL_EDGES.filter((e) => e.type === "derivedFrom" && e.to === srcId).map((e) => e.from);
  const out: ForensicSignal[] = [];
  for (const id of evdIds) {
    const evd = nodeById.get(id);
    if (evd) out.push(...getForensicSignalsForEvd(evd));
  }
  return out;
}

/**
 * Statistical Consistency ("statcheck") — did an independent recheck of the
 * paper's own reported numbers (recomputed CIs, kappa bounds, closure/
 * monotonicity of tables) turn up anything that doesn't add up? Prefers an
 * explicit `integrity/statcheck/*` tag on the source itself (an override,
 * e.g. for a purely qualitative paper with nothing to recompute); otherwise
 * derives a verdict from the `forensic/*` tags already authored per EVD
 * (`getForensicSignalsForSource`) — any non-clean result across any derived
 * EVD marks the whole source "issues-found".
 */
export function getStatisticalConsistency(
  node: Pick<GraphNode, "id" | "tags">
): StatisticalConsistencyStatus | null {
  const explicit = node.tags.find((t) => t.startsWith("integrity/statcheck/"));
  if (explicit) {
    const raw = explicit.slice("integrity/statcheck/".length);
    if (raw === "consistent" || raw === "issues-found" || raw === "not-applicable") return raw;
  }
  const forensics = getForensicSignalsForSource(node.id);
  if (forensics.length === 0) return null;
  const CLEAN_RESULTS = new Set(["consistent", "in-bounds", "match"]);
  return forensics.some((f) => !CLEAN_RESULTS.has(f.result)) ? "issues-found" : "consistent";
}

function readReportingCompliance(node: Pick<GraphNode, "tags" | "extras">): ReportingCompliance | null {
  const pctRaw = node.extras.tripodLlmPct as string | undefined;
  if (!pctRaw) return null;
  const pct = parseInt(pctRaw, 10);
  if (Number.isNaN(pct)) return null;
  return { pct };
}

/**
 * TRIPOD-LLM reporting-guideline adherence — our own computed measure,
 * hand-scored against the checklist per EVD (tripod_llm_pct field). Checks the node's own tags first (the EVD case),
 * then falls back to scanning inbound derivedFrom edges (the SRC case: the
 * score is repeated identically across every EVD derivedFrom the same
 * source — verified consistent across all 27 sources — so the first one
 * found is authoritative for the source as a whole).
 */
export function getReportingCompliance(nodeId: string): ReportingCompliance | null {
  const own = nodeById.get(nodeId);
  if (own) {
    const ownCompliance = readReportingCompliance(own);
    if (ownCompliance) return ownCompliance;
  }
  const evdIds = ALL_EDGES.filter((e) => e.type === "derivedFrom" && e.to === nodeId).map((e) => e.from);
  for (const id of evdIds) {
    const evd = nodeById.get(id);
    if (!evd) continue;
    const compliance = readReportingCompliance(evd);
    if (compliance) return compliance;
  }
  return null;
}

/**
 * The SRC node an EVD/CLM/CVT node was derived from, via its outbound
 * derivedFrom edge. Used to inherit paper-level signals (Openness,
 * Integrity, Rigor sub-checks) that live on the source rather than the
 * individual excerpt.
 */
export function getParentSource(nodeId: string): GraphNode | null {
  const edge = ALL_EDGES.find((e) => e.type === "derivedFrom" && e.from === nodeId);
  if (!edge) return null;
  return nodeById.get(edge.to) ?? null;
}
