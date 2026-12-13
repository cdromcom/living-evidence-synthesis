import type { NodeType } from "@/lib/data";
import { CHIP_KEY_CLASS, KBD_CLASS, NODE_TYPE_CHIP_CLASS, NODE_TYPE_ICON_VAR, NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import NodeTypeIcon from "./NodeTypeIcon";

/**
 * Type chip: icon and label in one neutral style for every type (JP,
 * 2026-12-13). Pass `id` to add the node's ID, `plural` for a type heading
 * ("Questions"), `count` to end the chip with a number, and `shortcut` to end it
 * with a key cap. The icon carries the type colour everywhere (JP, 2026-12-13).
 */
export default function NodeTypeBadge({
  type,
  id,
  plural,
  count,
  shortcut,
}: {
  type: NodeType;
  id?: string;
  plural?: boolean;
  count?: number;
  shortcut?: string;
}) {
  return (
    <span className={`inline-flex shrink-0 items-stretch overflow-hidden rounded-full text-xs font-semibold ${NODE_TYPE_CHIP_CLASS}`}>
      <span className="inline-flex items-center gap-1 px-2 py-0.5">
        <span style={{ color: NODE_TYPE_ICON_VAR[type] }} className="inline-flex">
          <NodeTypeIcon type={type} />
        </span>
        {plural ? NODE_TYPE_PLURAL[type] : NODE_TYPE_LABELS[type]}
        {/* In parentheses beside a key cap, so the count is not read as the key. */}
        {count !== undefined && <span className="font-normal text-muted-ink">{shortcut ? `(${count})` : count}</span>}
      </span>
      {id && (
        <span title={`${NODE_TYPE_LABELS[type]} node ${id}`} className="mono border-l border-border px-2 py-0.5 font-medium normal-case tracking-normal text-muted-ink">
          {id}
        </span>
      )}
      {shortcut && (
        <kbd aria-hidden className={`${KBD_CLASS} ${CHIP_KEY_CLASS} !ml-0 !my-0 !pl-1.5`}>
          {shortcut}
        </kbd>
      )}
    </span>
  );
}
