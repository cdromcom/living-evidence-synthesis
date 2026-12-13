import type { NodeType } from "@/lib/data";
import { NODE_TYPE_CHIP_CLASS, NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import NodeTypeIcon from "./NodeTypeIcon";

/**
 * Type chip: icon and label in one neutral style for every type (JP,
 * 2026-12-13). Pass `id` to add the node's ID, `plural` for a type heading
 * ("Questions"), and `count` to end the chip with a number.
 */
export default function NodeTypeBadge({ type, id, plural, count }: { type: NodeType; id?: string; plural?: boolean; count?: number }) {
  return (
    <span className={`inline-flex shrink-0 items-stretch overflow-hidden rounded-full text-xs font-semibold ${NODE_TYPE_CHIP_CLASS}`}>
      <span className="inline-flex items-center gap-1 px-2 py-0.5">
        <NodeTypeIcon type={type} />
        {plural ? NODE_TYPE_PLURAL[type] : NODE_TYPE_LABELS[type]}
        {count !== undefined && <span className="font-normal text-muted-ink">{count}</span>}
      </span>
      {id && (
        <span title={`${NODE_TYPE_LABELS[type]} node ${id}`} className="mono border-l border-border px-2 py-0.5 font-medium normal-case tracking-normal text-muted-ink">
          {id}
        </span>
      )}
    </span>
  );
}
