import type { NodeType } from "./data";

export const NODE_TYPE_LABELS: Record<NodeType, string> = {
  QUE: "Question",
  CLM: "Claim",
  EVD: "Evidence",
  CVT: "Caveat",
  SRC: "Source",
};

// Text colour for node types on the page background (see --color-node-*-fg in globals.css).
export const NODE_TYPE_COLOR_VAR: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

export const NODE_TYPE_BG_CLASS: Record<NodeType, string> = {
  QUE: "bg-node-question",
  CLM: "bg-node-claim",
  EVD: "bg-node-evidence",
  CVT: "bg-node-caveat",
  SRC: "bg-node-source",
};

export const NODE_TYPE_TEXT_CLASS: Record<NodeType, string> = {
  QUE: "text-node-question-fg",
  CLM: "text-node-claim-fg",
  EVD: "text-node-evidence-fg",
  CVT: "text-node-caveat-fg",
  SRC: "text-node-source-fg",
};

// Badge label colour on the node-type fill: dark on the four light Okabe-Ito
// fills, white on the blue Source fill (see --color-node-*-on in globals.css).
export const NODE_TYPE_ON_CLASS: Record<NodeType, string> = {
  QUE: "text-node-question-on",
  CLM: "text-node-claim-on",
  EVD: "text-node-evidence-on",
  CVT: "text-node-caveat-on",
  SRC: "text-node-source-on",
};

// Node-type chip (JP, 2026-12-13): the words carry the colour, not the chip.
// Neutral card fill with a thin border; the -fg text tokens reach at least
// 4.66:1 on --color-card and --color-secondary-surface in both themes.
export const NODE_TYPE_CHIP_CLASS: Record<NodeType, string> = {
  QUE: "border border-border bg-card text-node-question-fg",
  CLM: "border border-border bg-card text-node-claim-fg",
  EVD: "border border-border bg-card text-node-evidence-fg",
  CVT: "border border-border bg-card text-node-caveat-fg",
  SRC: "border border-border bg-card text-node-source-fg",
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

export const NODE_TYPE_BORDER_CLASS: Record<NodeType, string> = {
  QUE: "border-node-question",
  CLM: "border-node-claim",
  EVD: "border-node-evidence",
  CVT: "border-node-caveat",
  SRC: "border-node-source",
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
    key: "edit",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Edit",
    color: "var(--color-verdict-edit)",
    description: "Substantially right, but a human reviewer revised wording, scope, or polarity.",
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
    symbol: "✎",
    key: "edit-minor",
    textColor: VERDICT_TEXT_ON_BRIGHT,
    label: "Edit: Minor issues",
    color: "var(--color-verdict-edit-minor)",
    description: "Accurate, but a human reviewer made a small wording/polish edit that doesn't change its meaning.",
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
    symbol: "⟳",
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
] as const;
