import "server-only";
import nodeIds from "./node-ids.json";
import { ALL_NODES, NODE_TYPE_ORDER, type GraphNode, type NodeType } from "./data";

/**
 * Retired node IDs (design review fix 1, 2026-12-20).
 *
 * `lib/node-ids.json` pins every file name the build has ever seen to its ID, and an ID is
 * never reused. When a node file is deleted or replaced by a newer extraction, its ID stays
 * in the map but no longer has a page, so old links (the Narratives essays, reviewer verdicts
 * stored in Supabase under `node_reviews.node_id`) opened a bare 404. Each retired ID now gets
 * a small page that says what the node was, why it is gone, and which current nodes read most
 * like it, so an old link is never a dead end and an old verdict is never silently moved onto
 * a different node.
 */

export type RetiredNode = {
  id: string;
  type: NodeType;
  /** The node's file name when it was retired, without the type prefix. */
  title: string;
  reason: string;
};

/**
 * Nodes taken out because their source was published before 2023, the review's start year
 * (JP, 2026-12-20). The files are kept under vault/sysrev/dgraph/archive/pre-2023/.
 */
export const PRE_2023_RETIRED: Record<string, string> = {};
const PRE_2023_LIST = (
  "SRC-053 SRC-054 SRC-055 " +
  "EVD-222 EVD-224 EVD-228 EVD-238 EVD-269 EVD-311 EVD-327 EVD-401 EVD-405 EVD-408 EVD-429 EVD-558 EVD-566 " +
  "CVT-113 CVT-119 CVT-159 CVT-212 CVT-219 CVT-223 CVT-273 CVT-278 CVT-280 CVT-281 CVT-284 CVT-298 " +
  "CLM-085 CLM-086 CLM-182 CLM-187 CLM-195 CLM-204 CLM-205 " +
  "QUE-064 QUE-065"
).split(" ");
for (const id of PRE_2023_LIST) {
  PRE_2023_RETIRED[id] = "Its source was published before 2023, and the review covers studies from 2023 onward.";
}

const DEFAULT_REASON =
  "It came from an earlier extraction of the corpus. The paper was extracted again, and the new nodes have new IDs.";

const current = new Set(ALL_NODES.map((n) => n.id));

const retiredById = new Map<string, RetiredNode>();
for (const [key, id] of Object.entries(nodeIds as Record<string, string>)) {
  if (current.has(id)) continue;
  const type = key.split("/")[0] as NodeType;
  if (!NODE_TYPE_ORDER.includes(type)) continue;
  const file = key.slice(key.indexOf("/") + 1);
  const title = file.replace(/^(QUE|CLM|EVD|CVT|SRC)\s*-\s*/, "").replace(/^@/, "").trim();
  // A file renamed more than once keeps one ID; the last name in the map wins.
  retiredById.set(id, { id, type, title, reason: PRE_2023_RETIRED[id] ?? DEFAULT_REASON });
}

export const RETIRED_NODES: RetiredNode[] = [...retiredById.values()].sort((a, b) => a.id.localeCompare(b.id));

export function getRetiredNode(id: string): RetiredNode | undefined {
  return retiredById.get(id);
}

const STOP = new Set(
  "a an and are as at be by can for from in into is it its llm llms model models of on or than that the their this to was were when with".split(" ")
);
const words = (s: string) =>
  new Set(
    s
      .toLowerCase()
      .replace(/[^a-z0-9 ]+/g, " ")
      .split(/\s+/)
      .filter((w) => w.length > 2 && !STOP.has(w))
  );

/** Up to `limit` current nodes of the same type whose titles share the most words with the retired one. */
export function similarCurrentNodes(r: RetiredNode, limit = 3): GraphNode[] {
  const a = words(r.title);
  if (a.size === 0) return [];
  return ALL_NODES.filter((n) => n.type === r.type)
    .map((n) => {
      const b = words(n.title);
      let shared = 0;
      for (const w of a) if (b.has(w)) shared++;
      return { n, score: shared / (a.size + b.size - shared || 1), shared };
    })
    .filter((x) => x.shared >= 2)
    .sort((x, y) => y.score - x.score)
    .slice(0, limit)
    .map((x) => x.n);
}
