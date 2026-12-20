import { ClipboardCheck, Gauge, Info, Layers, List, MessageSquareText, Network, SquarePen, type LucideIcon } from "lucide-react";

// Menu icons (Lucide, option A approved by JP on 2026-12-13), keyed by route.
const ICONS: Record<string, LucideIcon> = {
  "/graph": Network,
  "/synthesis": Layers,
  "/nodes": List,
  "/quality": Gauge,
  "/prompts": MessageSquareText,
  "/review": ClipboardCheck,
  "/contribute": SquarePen,
  "/about": Info,
};

export default function NavIcon({ href, className = "h-4 w-4 shrink-0" }: { href: string; className?: string }) {
  const Icon = ICONS[href];
  return Icon ? <Icon className={className} strokeWidth={1.75} aria-hidden /> : null;
}
