import { BookOpen, CircleHelp, FileSearch, Scale, TriangleAlert, type LucideIcon } from "lucide-react";
import type { NodeType } from "@/lib/data-shared";

// One icon per node type (JP, 2026-12-13); the text label is always shown beside it.
const ICONS: Record<NodeType, LucideIcon> = {
  QUE: CircleHelp,
  CLM: Scale,
  EVD: FileSearch,
  CVT: TriangleAlert,
  SRC: BookOpen,
};

export default function NodeTypeIcon({ type, size = 14, className }: { type: NodeType; size?: number; className?: string }) {
  const Icon = ICONS[type];
  return <Icon aria-hidden="true" width={size} height={size} strokeWidth={2} className={`shrink-0 ${className ?? ""}`} />;
}
