import type { NodeType } from "./data";

export const NODE_TYPE_LABELS: Record<NodeType, string> = {
  QUE: "Question",
  CLM: "Claim",
  EVD: "Evidence",
  CVT: "Caveat",
  SRC: "Source",
};

export const NODE_TYPE_BG_CLASS: Record<NodeType, string> = {
  QUE: "bg-node-question",
  CLM: "bg-node-claim",
  EVD: "bg-node-evidence",
  CVT: "bg-node-caveat",
  SRC: "bg-node-source",
};

// Node-type chip: one neutral style for every type (JP, 2026-12-13, second
// round); an icon and the label tell the types apart, not colour.
export const NODE_TYPE_CHIP_CLASS = "border border-border bg-card text-ink";

export const NODE_TYPE_PLURAL: Record<NodeType, string> = {
  QUE: "Questions",
  CLM: "Claims",
  EVD: "Evidence",
  CVT: "Caveats",
  SRC: "Sources",
};

// Graph-dot colour: the badge fill itself (the -fg text colours are darker in
// light mode, which makes the types harder to tell apart).
export const NODE_TYPE_DOT_VAR: Record<NodeType, string> = {
  QUE: "var(--color-node-question)",
  CLM: "var(--color-node-claim)",
  EVD: "var(--color-node-evidence)",
  CVT: "var(--color-node-caveat)",
  SRC: "var(--color-node-source)",
};

/**
 * Selecting a node in the global search palette while already on /graph
 * should preview it in place (same as clicking it in the graph) rather
 * than navigating away and losing filter/zoom/focus state.
 */
export const GRAPH_SELECT_NODE_EVENT = "graph:select-node";

/** Curation status -> a stable visual family (draft vs. reviewed vs. other). */
export function curationStatusTone(status: string): "draft" | "reviewed" | "other" {
  if (status === "Initial AI draft") return "draft";
  if (status === "Reviewed") return "reviewed";
  return "other";
}

// Text colour for use ON a verdict colour, chosen so the pair reaches 4.5:1
// (white on the bright greens/ambers/roses is only about 2:1 to 3.7:1).
export const VERDICT_TEXT_ON_BRIGHT = "#1a1410";

// Ordered by severity (DESIGN-LOG 2026-12-20): Correct, minor edit, major edit, Wrong,
// then Missing and N/A. Plain "Edit" is kept last, marked legacy, only so older verdicts
// still have a label and colour; the review form does not offer it.
export const VERDICT_VOCAB = [
  {
    symbol: "✓",
    key: "correct",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Correct",
    color: "var(--color-verdict-correct)",
    description: "The AI-proposed content is accurate as stated; a human reviewer has confirmed it.",
  },
  {
    symbol: "✎",
    key: "edit-minor",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Edit: Minor issues",
    color: "var(--color-verdict-edit-minor)",
    description: "Accurate in substance; needs a small wording or polish edit that does not change its meaning.",
  },
  {
    symbol: "✎",
    key: "edit-major",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Edit: Major issues",
    color: "var(--color-verdict-edit-major)",
    description:
      "Substantially right, but needs a significant revision (e.g. scope, polarity, or a key number) before it's trustworthy.",
  },
  {
    symbol: "✗",
    key: "wrong",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Wrong",
    color: "var(--color-verdict-wrong)",
    description: "The AI-proposed content is incorrect and was rejected on review.",
  },
  {
    symbol: "+",
    key: "missing",
    textColor: "#ffffff",
    label: "Missing",
    color: "var(--color-verdict-missing)",
    description: "The AI missed something a human reviewer judged should be present.",
  },
  {
    symbol: "—",
    key: "na",
    textColor: "#ffffff",
    label: "N/A",
    color: "var(--color-verdict-na)",
    description: "Not applicable / not yet reviewed.",
  },
  {
    symbol: "✎",
    key: "edit",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Edit",
    color: "var(--color-verdict-edit)",
    description: "Older verdict from before the scale was split into minor and major edits; no longer offered on the form.",
    legacy: true,
  },
] as const;

/** Verdicts a reviewer can pick today (everything but the legacy plain "Edit"). */
export const ACTIVE_VERDICTS = VERDICT_VOCAB.filter((v) => !("legacy" in v && v.legacy));

// Chip icon colour: the darker -fg shade of each dot colour, at least 4.8:1 on the
// chip in light and dark themes. Used on every type chip (graph filters, node
// badges, linked-node rows) so a type has one colour everywhere (JP, 2026-12-13).
export const NODE_TYPE_ICON_VAR: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

/** Key cap look, as on the ⌘K hint of the Search button. */
export const KBD_CLASS = "mono rounded border border-border bg-muted-surface px-1.5 py-0.5 text-xs font-normal text-muted-ink";

/** Key hint as the right end of a pill or chip: a half-round cap flush with the edge. */
export const CHIP_KEY_CLASS =
  "-my-1 ml-1 flex items-center self-stretch !rounded-none !rounded-r-full !border-0 !border-l !border-border !py-0 pl-1.5 pr-2";
