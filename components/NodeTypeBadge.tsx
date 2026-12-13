import type { NodeType } from "@/lib/data";
import { NODE_TYPE_BG_CLASS, NODE_TYPE_LABELS, NODE_TYPE_ON_CLASS } from "@/lib/ui";

/** Type pill (e.g. "SOURCE"). Pass `id` to merge the node's ID into the same chip. */
export default function NodeTypeBadge({ type, id }: { type: NodeType; id?: string }) {
  return (
    <span
      className={`inline-flex shrink-0 items-stretch overflow-hidden rounded-full text-xs font-semibold ${NODE_TYPE_ON_CLASS[type]} ${NODE_TYPE_BG_CLASS[type]}`}
    >
      <span className="px-2 py-0.5">{NODE_TYPE_LABELS[type]}</span>
      {id && (
        <span title={`${NODE_TYPE_LABELS[type]} node ${id}`} className="mono border-l border-black/15 bg-black/10 px-2 py-0.5 font-medium normal-case tracking-normal">
          {id}
        </span>
      )}
    </span>
  );
}
