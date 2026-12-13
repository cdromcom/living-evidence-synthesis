"use client";

import dynamic from "next/dynamic";
import { labelFor } from "@/lib/qualityLabels";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useMemo, useRef, useState, useCallback, useEffect } from "react";
import type { ForceGraphMethods, ForceGraphProps } from "react-force-graph-2d";
import type { GraphNode, GraphEdge, NodeType, ReproducibilityRisk, EvaluativeTask } from "@/lib/data";
import NodeTypeBadge from "./NodeTypeBadge";
import NodeTypeIcon from "./NodeTypeIcon";
import Kbd, { shouldIgnoreShortcut } from "./Kbd";
import { forceCollide } from "d3-force";
import {
  NODE_TYPE_ORDER,
  NODE_TYPE_LABELS,
  FIVE_C_LABELS,
  getFiveCs,
  TASK_ORDER,
  TASK_LABELS,
  TASK_GROUPS,
  getEvaluativeTasks,
  getNodeById,
  TOP_STANDARD_LABELS,
  getTopSignals,
  VALIDITY_DOMAIN_ORDER,
  VALIDITY_DOMAIN_LABELS,
  getValiditySignals,
  INTEGRITY_SIGNAL_ORDER,
  INTEGRITY_SIGNAL_LABELS,
  getIntegritySignals,
  getRepositoryCheck,
  getCodeCheck,
  getBaselineAdequacy,
  getTrainDevTestHygiene,
  getHumanBaselineComparability,
  getDataLeakageSignal,
  getPromptEngineering,
  getAblationExperiments,
  getConfidenceIntervals,
  getMultipleComparisonsCorrection,
  getChanceCorrectedMetrics,
  getSpinSignal,
  getAiWritingCheck,
  getCodeQualityFair,
  getDataQualityFair,
  getStatisticalPower,
  getStatisticalConsistency,
} from "@/lib/data";
import {
  NODE_TYPE_DOT_VAR,
  NODE_TYPE_PLURAL,
  GRAPH_SELECT_NODE_EVENT,
} from "@/lib/ui";

// react-force-graph-2d's default export is generic (ForceGraphProps<NodeType,
// LinkType>); next/dynamic's own generic is what actually pins the node/link
// shape below back to FGNode/FGLink instead of collapsing to the library's
// untyped `{ [others: string]: any }` default. `ref` isn't part of
// ForceGraphProps itself (the library adds it separately via its own
// `FCwithRef` wrapper type, which `dynamic<P>` doesn't preserve), so it's
// added here to keep `ref={fgRef}` below typed too.
const ForceGraph2D = dynamic<
  ForceGraphProps<FGNode, FGLink> & {
    ref?: React.MutableRefObject<ForceGraphMethods<FGNode, FGLink> | undefined>;
  }
>(() => import("react-force-graph-2d"), {
  ssr: false,
  loading: () => (
    <div className="flex h-full items-center justify-center text-sm text-muted-ink">
      Loading graph…
    </div>
  ),
});

type FGNode = {
  id: string;
  type: NodeType;
  title: string;
  degree: number;
  status: string;
  // Injected by the force simulation at runtime, absent before the first tick.
  x?: number;
  y?: number;
};
// Once the simulation runs, react-force-graph replaces each link's
// source/target string in place with the actual FGNode it resolved to — the
// type reflects both states rather than casting through `any` at each call
// site that has to tell them apart.
type FGLink = { source: string | FGNode; target: string | FGNode; type: string };
// The canvas paint callbacks (nodeCanvasObject, nodePointerAreaPaint, and
// the label-placement helpers below) only ever run for a node the
// simulation has already positioned — x/y are required here rather than
// re-checked at every call site.
type PositionedFGNode = FGNode & { x: number; y: number };

function linkEndpointId(end: string | FGNode): string {
  return typeof end === "string" ? end : end.id;
}

// Force-layout spacing; see the effect that applies these in GraphExplorer.
const GRAPH_CHARGE = -70;
const GRAPH_CHARGE_RANGE = 400;
const GRAPH_LINK_DISTANCE = 42;
const GRAPH_COLLIDE_GAP = 4;

function nodeRadius(node: { degree: number }): number {
  return 4 + Math.min(10, Math.sqrt(node.degree || 1) * 1.6);
}

// How canvas dots tell node types apart (JP, 2026-12-13: remove colour-coding).
// "color": dots keep their type colour and the panel shows a colour key (option A, the default).
// "shape": every dot is one neutral colour and each type has its own shape, shown again in
// the panel's type chips (option B, ready to switch on if JP prefers it).
const DOT_STYLE: "color" | "shape" = "color";
type DotShape = "circle" | "square" | "triangle" | "diamond" | "ring";
const NODE_TYPE_SHAPE: Record<NodeType, DotShape> = {
  QUE: "diamond",
  CLM: "square",
  EVD: "circle",
  CVT: "triangle",
  SRC: "ring",
};

// Chip icon colour: the darker -fg shade of each dot colour, at least 4.8:1 on the
// chip in light and dark themes (the plain dot colours fall to 2.3:1 on white).
const NODE_TYPE_ICON_VAR: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

/** Traces one dot shape centred on (x, y) with "radius" r; the caller fills or strokes it. */
function traceShape(ctx: CanvasRenderingContext2D, shape: DotShape, x: number, y: number, r: number) {
  ctx.beginPath();
  if (shape === "square") {
    const h = r * 0.9;
    ctx.rect(x - h, y - h, 2 * h, 2 * h);
  } else if (shape === "diamond") {
    const h = r * 1.2;
    ctx.moveTo(x, y - h);
    ctx.lineTo(x + h, y);
    ctx.lineTo(x, y + h);
    ctx.lineTo(x - h, y);
    ctx.closePath();
  } else if (shape === "triangle") {
    const h = r * 1.25;
    ctx.moveTo(x, y - h);
    ctx.lineTo(x + h * 0.95, y + h * 0.7);
    ctx.lineTo(x - h * 0.95, y + h * 0.7);
    ctx.closePath();
  } else {
    ctx.arc(x, y, r, 0, 2 * Math.PI, false);
  }
}

/** The same shapes as small inline SVGs, for the panel's type chips in option B. */
function ShapeGlyph({ shape }: { shape: DotShape }) {
  const common = { fill: "currentColor", stroke: "none" };
  return (
    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" className="shrink-0">
      {shape === "circle" && <circle cx="6" cy="6" r="5" {...common} />}
      {shape === "ring" && <circle cx="6" cy="6" r="4" fill="none" stroke="currentColor" strokeWidth="2" />}
      {shape === "square" && <rect x="1.5" y="1.5" width="9" height="9" {...common} />}
      {shape === "diamond" && <path d="M6 0.5 11.5 6 6 11.5 0.5 6Z" {...common} />}
      {shape === "triangle" && <path d="M6 0.8 11.5 10.5H0.5Z" {...common} />}
    </svg>
  );
}

function resolveColor(varExpr: string): string {
  if (typeof window === "undefined") return "#888";
  const match = varExpr.match(/var\((--[a-z0-9-]+)\)/);
  if (!match) return varExpr;
  return getComputedStyle(document.documentElement)
    .getPropertyValue(match[1])
    .trim();
}

/** Strip the most common Markdown/Obsidian-callout syntax down to plain text. */
function stripMarkdown(raw: string): string {
  return raw
    .replace(/^---[\s\S]*?---/, "") // frontmatter
    .replace(/!\[.*?\]\(.*?\)/g, "") // images
    .replace(/\[\[([^\]|]+)\|?[^\]]*\]\]/g, "$1") // wikilinks
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1") // links
    .replace(/>\s*\[!\w+\]\s*[^\n]*/g, "") // Obsidian callout markers, e.g. "> [!info] Quotes"
    .replace(/\(@\w+\d{4}[^)]*\)/g, "") // inline citation keys like (@leeSomething2024)
    .replace(/[#>*_`~]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

/** Truncate at the nearest sentence boundary under maxLen where possible, instead of mid-word. */
function truncateReadable(text: string, maxLen: number): string {
  if (text.length <= maxLen) return text;
  const cut = text.slice(0, maxLen);
  const lastStop = Math.max(cut.lastIndexOf(". "), cut.lastIndexOf("? "), cut.lastIndexOf("! "));
  if (lastStop > maxLen * 0.4) return cut.slice(0, lastStop + 1);
  const lastSpace = cut.lastIndexOf(" ");
  return (lastSpace > 0 ? cut.slice(0, lastSpace) : cut) + "…";
}

/** Pulls the plain-text content of one Markdown section (until the next heading of any level). */
function extractSection(markdown: string, headingPattern: RegExp): string | null {
  const lines = markdown.split("\n");
  const startIdx = lines.findIndex((l) => headingPattern.test(l));
  if (startIdx === -1) return null;
  const rest = lines.slice(startIdx + 1);
  const endIdx = rest.findIndex((l) => /^#{1,6}\s/.test(l));
  const sectionLines = endIdx === -1 ? rest : rest.slice(0, endIdx);
  const text = stripMarkdown(sectionLines.join(" "));
  return text || null;
}

// Each node type's template puts its most informative content under a
// different heading (a TL;DR callout for sources, the verbatim quote for
// evidence, the limitation statement for caveats, etc). The node's own
// title already states the claim/question for QUE and CLM, so for those we
// surface the first supporting quote instead of repeating the title.
const SUMMARY_SECTION_BY_TYPE: Partial<Record<NodeType, RegExp>> = {
  SRC: /TL;?DR/i,
  EVD: /^##\s*(Description|Evidence)/im,
  CVT: /^###?\s*Limitation/im,
  QUE: /Quote/i,
  CLM: /Quote/i,
};

type TrustSignalOption = { key: string; label: string; group: string; test: (n: GraphNode) => boolean };

// Mirrors every trust-signal chip shown on each SRC/EVD page (TopBadges.tsx
// + lib/qualityColumns.ts, the same catalog the Evidence Quality table's
// column picker draws from) — Openness (COS TOP standards + repo/code
// liveness checks), the five Rigor subrows (Validity, Design, Analyses,
// Reporting, Interpretation) and Integrity (disclosures). Transparency
// (TRIPOD-LLM reporting) has no filter: it is a percentage with no
// thresholds (JP, 2026-12-12). Extensibility is deliberately
// left out: those are unscored "not done yet" reminders, not real signals
// to filter by.
// The "did the paper address X" family of rigor checks (Step 6/6.b in the
// extraction Skill) — one checkbox per chip, labeled with exactly the
// chip's own on-page text (no colon/sublabel: the chip itself never shows
// its risk level as text either, only as the badge's dot color), testing
// the same "was this handled well" positive condition the pre-existing
// Openness/Integrity filters below already use.
const RIGOR_CHECK_DEFS_RAW: { id: string; label: string; group: string; getter: (n: GraphNode) => ReproducibilityRisk | "not-addressed" | null }[] = [
  { id: "data-repo-check", label: "Dataset check", group: "Openness", getter: getRepositoryCheck },
  { id: "code-check", label: "Code Check", group: "Openness", getter: getCodeCheck },
  { id: "baseline-adequacy", label: "Baseline Adequacy", group: "Rigor — Design", getter: getBaselineAdequacy },
  { id: "train-dev-test", label: "Train/Dev/Test Hygiene", group: "Rigor — Design", getter: getTrainDevTestHygiene },
  { id: "human-baseline", label: "Human-Baseline Comparability", group: "Rigor — Design", getter: getHumanBaselineComparability },
  { id: "data-leakage", label: "Data Leakage", group: "Rigor — Design", getter: getDataLeakageSignal },
  { id: "prompt-engineering", label: "Prompt Engineering", group: "Rigor — Design", getter: getPromptEngineering },
  { id: "ablation-experiments", label: "Ablation Experiment(s)", group: "Rigor — Design", getter: getAblationExperiments },
  { id: "confidence-intervals", label: "Confidence Intervals", group: "Rigor — Analyses", getter: getConfidenceIntervals },
  { id: "multiple-comparisons", label: "Multiple-Comparisons Correction", group: "Rigor — Analyses", getter: getMultipleComparisonsCorrection },
  { id: "chance-corrected-metrics", label: "Chance-Corrected Metrics", group: "Rigor — Analyses", getter: getChanceCorrectedMetrics },
  // Hidden for now (JP, 2026-12-07): the Hype/spin quality check is removed from the quality tables; the tags stay in the data.
  // { id: "spin", label: "spin", group: "Rigor — Interpretation", getter: getSpinSignal },
];

// Row names come from the vault registry (see lib/qualityLabels.ts).
const RIGOR_CHECK_DEFS = RIGOR_CHECK_DEFS_RAW.map((d) => ({ ...d, label: labelFor(d.id, d.label) }));

// Only Registration and Protocol get their own filter checkboxes here — Data
// and Code transparency have a newer, more specific equivalent already below
// (Dataset check / Code check, which test whether the claimed repo link is
// actually live, not just whether it was disclosed), so a bare "Data"/"Code"
// checkbox would just duplicate those.
const OPENNESS_FILTER_STANDARDS = ["study-registration", "study-protocol"] as const;

const TRUST_SIGNAL_OPTIONS_RAW: TrustSignalOption[] = [
  ...OPENNESS_FILTER_STANDARDS.map((standard) => ({
    key: `top:${standard}`,
    label: TOP_STANDARD_LABELS[standard],
    group: "Openness",
    test: (n: GraphNode) =>
      getTopSignals(n).some(
        (s) => s.standard === standard && (s.level === "level-1-disclosed" || s.level === "level-2-shared")
      ),
  })),
  ...RIGOR_CHECK_DEFS.map((def) => ({
    key: `check:${def.id}`,
    label: def.label,
    group: def.group,
    test: (n: GraphNode) => def.getter(n) === "low-risk",
  })),
  {
    key: "code-quality-fair",
    label: "Code Quality",
    group: "Openness",
    test: (n: GraphNode) => (getCodeQualityFair(n) ?? 0) >= 3,
  },
  {
    key: "data-quality-fair",
    label: "Data Quality",
    group: "Openness",
    // Same ~60%-of-scale "meets baseline" bar as Code Quality's >=3/5.
    test: (n: GraphNode) => (getDataQualityFair(n) ?? 0) >= 15,
  },
  // One checkbox per Validity domain — matches the four separate chips
  // (Construct validity, Internal validity, External validity, Statistical
  // rigor) actually shown under Rigor > Validity on SRC pages, rather than
  // three generic risk-level buckets aggregated across all four.
  ...VALIDITY_DOMAIN_ORDER.map((domain) => ({
    key: `validity:${domain}`,
    label: VALIDITY_DOMAIN_LABELS[domain],
    group: "Rigor — Validity",
    test: (n: GraphNode) => getValiditySignals(n).some((v) => v.domain === domain && v.risk === "low-risk"),
  })),
  {
    key: "statistical-power",
    label: "Statistical Power",
    group: "Rigor — Analyses",
    test: (n: GraphNode) => getStatisticalPower(n) === "adequate",
  },
  {
    key: "statistic-accuracy",
    label: "statistic-accuracy",
    group: "Rigor — Reporting",
    test: (n: GraphNode) => getStatisticalConsistency(n) === "consistent",
  },
  ...INTEGRITY_SIGNAL_ORDER.map((kind) => ({
    key: `integrity:${kind}`,
    label: INTEGRITY_SIGNAL_LABELS[kind],
    group: "Integrity",
    test: (n: GraphNode) =>
      getIntegritySignals(n).some((s) => s.kind === kind && (s.level === "disclosed" || s.level === "partial")),
  })),
  {
    key: "check:ai-writing-check",
    label: "AI Writing Check",
    group: "Integrity",
    test: (n: GraphNode) => getAiWritingCheck(n) === "low-risk",
  },
];

// Row names come from the vault registry (see lib/qualityLabels.ts); a key that is not a registry row keeps its own label.
const TRUST_SIGNAL_OPTIONS: TrustSignalOption[] = TRUST_SIGNAL_OPTIONS_RAW.map((o) => ({ ...o, label: labelFor(o.key, o.label) }));

// Key hint as a control's right end: a half-round cap flush with the control's edge.
const CHIP_KEY_CLASS =
  "-my-1 ml-1 flex items-center self-stretch !rounded-none !rounded-r-full !border-0 !border-l !border-border !py-0 pl-1.5 pr-2";

/**
 * A filter that opens in place in the side panel: a labeled toggle button and,
 * below it, a grouped list of square checkboxes. It expands inline rather than
 * as a popover, because the panel scrolls and would clip a floating list.
 * Its keyboard shortcut (key cap at the button's right end) opens it and
 * focuses the first box.
 */
function CheckboxDropdown({
  id,
  label,
  shortcut,
  options,
  selected,
  onToggle,
  onClear,
}: {
  id: string;
  label: string;
  shortcut: string;
  options: { key: string; label: string; group?: string }[];
  selected: Set<string>;
  onToggle: (key: string) => void;
  onClear: () => void;
}) {
  const [open, setOpen] = useState(false);

  const groups = useMemo(() => {
    const map = new Map<string, { key: string; label: string; group?: string }[]>();
    for (const o of options) {
      const g = o.group ?? "";
      if (!map.has(g)) map.set(g, []);
      map.get(g)!.push(o);
    }
    return Array.from(map.entries());
  }, [options]);

  return (
    <div id={id}>
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        aria-controls={`${id}-options`}
        aria-keyshortcuts={shortcut}
        className={`flex items-center gap-1.5 overflow-hidden rounded-full border py-1 pl-3 pr-0 text-xs font-semibold transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest ${
          selected.size > 0
            ? "border-forest bg-forest text-paper"
            : "border-border bg-card text-ink hover:bg-muted-surface"
        }`}
      >
        {label}
        {selected.size > 0 && <span className="mono">({selected.size} on)</span>}
        <span aria-hidden className="text-xs">{open ? "▴" : "▾"}</span>
        <Kbd className={CHIP_KEY_CLASS}>{shortcut}</Kbd>
      </button>
      {open && (
        <div id={`${id}-options`} className="mt-2 max-h-80 overflow-y-auto rounded-md border border-border bg-card p-2">
          {selected.size > 0 && (
            <button
              type="button"
              onClick={onClear}
              className="mb-1.5 text-xs font-semibold text-forest hover:underline"
            >
              Clear ({selected.size})
            </button>
          )}
          {groups.map(([group, opts]) => (
            <div key={group || "_"} className="mb-2 last:mb-0">
              {group && <p className="mb-1 text-xs font-semibold text-muted-ink">{group}</p>}
              <ul className="space-y-0.5">
                {opts.map((o) => (
                  <li key={o.key}>
                    <label
                      className={`flex cursor-pointer items-center gap-2 rounded px-1 py-0.5 text-xs text-ink hover:bg-muted-surface${
                        group ? " lowercase" : ""
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={selected.has(o.key)}
                        onChange={() => onToggle(o.key)}
                        className="h-3.5 w-3.5 shrink-0 rounded-none border-border accent-forest"
                      />
                      {o.label}
                    </label>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

/** A compact, type-aware summary for the graph preview panel — not a blind character truncation. */
function nodeSummary(node: GraphNode, maxLen = 260): string | null {
  const pattern = SUMMARY_SECTION_BY_TYPE[node.type];
  const extracted = pattern ? extractSection(node.bodyMarkdown, pattern) : null;
  const text = extracted || stripMarkdown(node.bodyMarkdown) || null;
  return text ? truncateReadable(text, maxLen) : null;
}

let labelFontCache = "";

export default function GraphExplorer({
  nodes,
  edges,
}: {
  nodes: GraphNode[];
  edges: GraphEdge[];
}) {
  const fgRef = useRef<ForceGraphMethods<FGNode, FGLink> | undefined>(undefined);
  const router = useRouter();
  const containerRef = useRef<HTMLDivElement>(null);
  const [typeFilter, setTypeFilter] = useState<Set<NodeType>>(
    new Set(NODE_TYPE_ORDER)
  );
  const [statusFilter, setStatusFilter] = useState<string>("all");
  // Empty set = filter inactive (show everything, including nodes with no
  // Empty set means inactive; non-empty is OR'd across
  // whichever trust-signal checkboxes (Openness/Rigor/Transparency/Integrity)
  // are selected — see TRUST_SIGNAL_OPTIONS.
  const [trustSignalFilter, setTrustSignalFilter] = useState<Set<string>>(new Set());
  // Same empty-set-means-inactive convention — which evaluative task
  // (risk-of-bias assessment, novelty assessment, etc.) a finding is
  // ABOUT, as distinct from the Quality Signals filter above (which rates
  // how trustworthy the source study itself is).
  const [taskFilter, setTaskFilter] = useState<Set<EvaluativeTask>>(new Set());
  const [hoverId, setHoverId] = useState<string | null>(null);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [focusMode, setFocusMode] = useState(false);
  const [showNodeList, setShowNodeList] = useState(false);
  const [expandedNeighbors, setExpandedNeighbors] = useState<Set<string>>(new Set());

  // force-graph defaults `width` to window.innerWidth when no width prop is
  // given — not the actual rendered width of our (narrower) grid column. The
  // canvas then draws at that oversized width and gets silently clipped by
  // this container's overflow-hidden, so zoomToFit ("Fit to view") computes
  // its target scale against a virtual viewport far wider than what's
  // visible: the graph "fits" a box you can't see most of. Measuring the
  // container and passing width explicitly fixes both that and the initial
  // auto-fit.
  const [graphWidth, setGraphWidth] = useState(0);
  // The canvas box is sized by the page (the viewport below the header), never
  // by its content, so its height can be measured the same way as its width.
  const [measuredHeight, setMeasuredHeight] = useState(0);
  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;
    const ro = new ResizeObserver((entries) => {
      const box = entries[0].contentRect;
      const w = Math.round(box.width);
      const h = Math.round(box.height);
      setGraphWidth((prev) => (prev === w ? prev : w));
      setMeasuredHeight((prev) => (prev === h ? prev : h));
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  // Fullscreen puts the whole explorer — filter chips, dropdowns and the
  // right-hand panel included — into the fullscreen element, so nothing the
  // reader was using disappears when the canvas gets bigger.
  const shellRef = useRef<HTMLDivElement>(null);
  const [isFullscreen, setIsFullscreen] = useState(false);
  useEffect(() => {
    const onChange = () => setIsFullscreen(document.fullscreenElement === shellRef.current);
    document.addEventListener("fullscreenchange", onChange);
    return () => document.removeEventListener("fullscreenchange", onChange);
  }, []);
  async function toggleFullscreen() {
    hasAutoFittedRef.current = false; // re-fit to the new viewport
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await shellRef.current?.requestFullscreen();
    } catch {
      // Safari on iOS and some embedded browsers refuse; leave the page as-is
      // rather than half-applying a fullscreen layout.
    }
  }
  const graphHeight = measuredHeight || undefined;
  // Below the lg breakpoint the panel is an overlay over the canvas, opened by
  // the "Filters" button; at lg and wider it is always shown.
  const [panelOpen, setPanelOpen] = useState(false);

  // Panel width is draggable. Kept in localStorage so the choice survives
  // navigating between the graph and a node page and back, which is the whole
  // point of widening it — reading a long summary without leaving the graph.
  const PANEL_MIN = 220;
  const PANEL_MAX = 560;
  const [panelWidth, setPanelWidth] = useState(280);
  useEffect(() => {
    // Applied a frame after mount rather than synchronously: the server has no
    // localStorage, so reading it during render would hydrate to a different
    // width than the markup was built with.
    const id = requestAnimationFrame(() => {
      try {
        const saved = Number(window.localStorage.getItem("graph:panelWidth"));
        if (Number.isFinite(saved) && saved >= PANEL_MIN && saved <= PANEL_MAX) setPanelWidth(saved);
      } catch {
        // private mode or blocked storage — the default width is fine
      }
    });
    return () => cancelAnimationFrame(id);
  }, []);
  const commitPanelWidth = useCallback((w: number) => {
    setPanelWidth(w);
    try {
      window.localStorage.setItem("graph:panelWidth", String(w));
    } catch {
      // nothing to do; the width still applies for this visit
    }
  }, []);

  const dragStateRef = useRef<{ startX: number; startW: number } | null>(null);
  const clampWidth = useCallback((w: number) => {
    const grid = shellRef.current?.getBoundingClientRect().width ?? 0;
    // Never let the panel squeeze the canvas below a usable width.
    const max = Math.min(PANEL_MAX, Math.max(PANEL_MIN, grid - 360));
    return Math.round(Math.min(max, Math.max(PANEL_MIN, w)));
  }, []);

  function onHandlePointerDown(e: React.PointerEvent<HTMLDivElement>) {
    e.preventDefault();
    // Record the drag before capturing: setPointerCapture throws if the pointer
    // is no longer active, and letting that abort the handler would leave the
    // splitter looking grabbable but doing nothing.
    dragStateRef.current = { startX: e.clientX, startW: panelWidth };
    try {
      (e.target as HTMLElement).setPointerCapture(e.pointerId);
    } catch {
      // Without capture the drag still tracks while the pointer stays on the
      // handle; it just stops early if it leaves.
    }
  }
  function onHandlePointerMove(e: React.PointerEvent<HTMLDivElement>) {
    const st = dragStateRef.current;
    if (!st) return;
    // Dragging left widens the panel, so the delta is inverted.
    setPanelWidth(clampWidth(st.startW - (e.clientX - st.startX)));
  }
  function endHandleDrag(e: React.PointerEvent<HTMLDivElement>) {
    if (!dragStateRef.current) return;
    dragStateRef.current = null;
    try {
      (e.target as HTMLElement).releasePointerCapture?.(e.pointerId);
    } catch {
      // already released
    }
    commitPanelWidth(clampWidth(panelWidth));
  }
  function onHandleKeyDown(e: React.KeyboardEvent<HTMLDivElement>) {
    const step = e.shiftKey ? 48 : 16;
    if (e.key === "ArrowLeft") commitPanelWidth(clampWidth(panelWidth + step));
    else if (e.key === "ArrowRight") commitPanelWidth(clampWidth(panelWidth - step));
    else if (e.key === "Home") commitPanelWidth(clampWidth(PANEL_MAX));
    else if (e.key === "End") commitPanelWidth(clampWidth(PANEL_MIN));
    else return;
    e.preventDefault();
  }

  const statuses = useMemo(
    () => Array.from(new Set(nodes.map((n) => n.curationStatus))).sort(),
    [nodes]
  );

  const baseGraphData = useMemo(() => {
    const visibleIds = new Set(
      nodes
        .filter(
          (n) =>
            typeFilter.has(n.type) &&
            (statusFilter === "all" || n.curationStatus === statusFilter) &&
            (trustSignalFilter.size === 0 ||
              TRUST_SIGNAL_OPTIONS.filter((o) => trustSignalFilter.has(o.key)).some((o) => o.test(n))) &&
            (taskFilter.size === 0 || getEvaluativeTasks(n).some((t) => taskFilter.has(t)))
        )
        .map((n) => n.id)
    );
    const degreeById = new Map<string, number>();
    for (const e of edges) {
      degreeById.set(e.from, (degreeById.get(e.from) ?? 0) + 1);
      degreeById.set(e.to, (degreeById.get(e.to) ?? 0) + 1);
    }
    const fgNodes: FGNode[] = nodes
      .filter((n) => visibleIds.has(n.id))
      .map((n) => ({
        id: n.id,
        type: n.type,
        title: n.title,
        degree: degreeById.get(n.id) ?? 0,
        status: n.curationStatus,
      }));
    const fgLinks: FGLink[] = edges
      .filter((e) => visibleIds.has(e.from) && visibleIds.has(e.to))
      .map((e) => ({ source: e.from, target: e.to, type: e.type }));
    return { nodes: fgNodes, links: fgLinks };
  }, [nodes, edges, typeFilter, statusFilter, trustSignalFilter, taskFilter]);

  // Adjacency, built once per filtered graph — powers both hover/selection
  // highlighting and focus (ego-network) mode.
  const neighborsOf = useMemo(() => {
    const map = new Map<string, Set<string>>();
    for (const l of baseGraphData.links) {
      const s = linkEndpointId(l.source);
      const t = linkEndpointId(l.target);
      if (!map.has(s)) map.set(s, new Set());
      if (!map.has(t)) map.set(t, new Set());
      map.get(s)!.add(t);
      map.get(t)!.add(s);
    }
    return map;
  }, [baseGraphData.links]);

  const graphData = useMemo(() => {
    if (!focusMode || !selectedId) return baseGraphData;
    const keep = new Set([selectedId, ...(neighborsOf.get(selectedId) ?? [])]);
    return {
      nodes: baseGraphData.nodes.filter((n) => keep.has(n.id)),
      links: baseGraphData.links.filter((l) => {
        const s = linkEndpointId(l.source);
        const t = linkEndpointId(l.target);
        return keep.has(s) && keep.has(t);
      }),
    };
  }, [baseGraphData, focusMode, selectedId, neighborsOf]);

  const highlightId = hoverId ?? selectedId;
  const highlightNeighbors = highlightId ? neighborsOf.get(highlightId) : undefined;

  const nodeById = useMemo(() => new Map(graphData.nodes.map((n) => [n.id, n])), [graphData.nodes]);

  // Real per-frame label-overlap avoidance. A candidate label's screen rect
  // is checked against three kinds of obstacles claimed so far this frame —
  // other labels, every node's own dot, and every visible link line — and
  // skipped entirely (not drawn cropped/underneath/through) if it collides
  // with any of them. Node-dot and link obstacles are seeded once per frame
  // in onRenderFramePre, before any label is considered.
  type Rect = [number, number, number, number];
  const labelRectsRef = useRef<Rect[]>([]);
  // Link colours come from CSS tokens so they follow the light/dark theme;
  // read once per frame in onRenderFramePre, not once per link.
  const linkColorsRef = useRef({ faint: "rgba(107,102,96,0.18)", strong: "rgba(107,102,96,0.85)" });
  const lineSegmentsRef = useRef<[number, number, number, number][]>([]);

  function rectsOverlap(a: Rect, b: Rect) {
    return a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  }
  function pointInRect([x0, y0, x1, y1]: Rect, x: number, y: number) {
    return x >= x0 && x <= x1 && y >= y0 && y <= y1;
  }
  function cross(ox: number, oy: number, ax: number, ay: number, bx: number, by: number) {
    return (ax - ox) * (by - oy) - (ay - oy) * (bx - ox);
  }
  function segmentsIntersect(
    ax1: number, ay1: number, ax2: number, ay2: number,
    bx1: number, by1: number, bx2: number, by2: number
  ) {
    const d1 = cross(bx1, by1, bx2, by2, ax1, ay1);
    const d2 = cross(bx1, by1, bx2, by2, ax2, ay2);
    const d3 = cross(ax1, ay1, ax2, ay2, bx1, by1);
    const d4 = cross(ax1, ay1, ax2, ay2, bx2, by2);
    return ((d1 > 0 && d2 < 0) || (d1 < 0 && d2 > 0)) && ((d3 > 0 && d4 < 0) || (d3 < 0 && d4 > 0));
  }
  function segmentIntersectsRect(x1: number, y1: number, x2: number, y2: number, rect: Rect) {
    const [rx0, ry0, rx1, ry1] = rect;
    const segMinX = Math.min(x1, x2), segMaxX = Math.max(x1, x2);
    const segMinY = Math.min(y1, y2), segMaxY = Math.max(y1, y2);
    if (segMaxX < rx0 || segMinX > rx1 || segMaxY < ry0 || segMinY > ry1) return false;
    if (pointInRect(rect, x1, y1) || pointInRect(rect, x2, y2)) return true;
    const edges: [number, number, number, number][] = [
      [rx0, ry0, rx1, ry0],
      [rx1, ry0, rx1, ry1],
      [rx1, ry1, rx0, ry1],
      [rx0, ry1, rx0, ry0],
    ];
    return edges.some(([ex1, ey1, ex2, ey2]) => segmentsIntersect(x1, y1, x2, y2, ex1, ey1, ex2, ey2));
  }
  function claimLabelRect(rect: Rect): boolean {
    for (const r of labelRectsRef.current) {
      if (rectsOverlap(rect, r)) return false;
    }
    for (const [x1, y1, x2, y2] of lineSegmentsRef.current) {
      if (segmentIntersectsRect(x1, y1, x2, y2, rect)) return false;
    }
    labelRectsRef.current.push(rect);
    return true;
  }

  function toggleType(t: NodeType) {
    hasAutoFittedRef.current = false; // re-fit once for the newly-visible node set
    setTypeFilter((prev) => {
      const next = new Set(prev);
      if (next.has(t)) next.delete(t);
      else next.add(t);
      return next;
    });
  }

  function toggleTrustSignal(key: string) {
    hasAutoFittedRef.current = false;
    setTrustSignalFilter((prev) => {
      const next = new Set(prev);
      if (next.has(key)) next.delete(key);
      else next.add(key);
      return next;
    });
  }

  function toggleTask(t: EvaluativeTask) {
    hasAutoFittedRef.current = false;
    setTaskFilter((prev) => {
      const next = new Set(prev);
      if (next.has(t)) next.delete(t);
      else next.add(t);
      return next;
    });
  }

  function clearTrustSignalFilter() {
    hasAutoFittedRef.current = false;
    setTrustSignalFilter(new Set());
  }

  function clearTaskFilter() {
    hasAutoFittedRef.current = false;
    setTaskFilter(new Set());
  }

  function changeStatusFilter(value: string) {
    hasAutoFittedRef.current = false;
    setStatusFilter(value);
  }

  function resetAllFilters() {
    hasAutoFittedRef.current = false;
    setTypeFilter(new Set(NODE_TYPE_ORDER));
    setStatusFilter("all");
    setTrustSignalFilter(new Set());
    setTaskFilter(new Set());
  }

  function toggleFocusMode() {
    hasAutoFittedRef.current = false;
    setFocusMode((f) => !f);
  }

  function selectNode(id: string | null) {
    setSelectedId(id);
    setExpandedNeighbors(new Set());
    if (!id) setFocusMode(false);
  }

  function toggleNeighborExpanded(id: string) {
    setExpandedNeighbors((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }

  // Lets the global search palette (⌘K) preview a node in place when
  // already on /graph, instead of navigating away and losing state.
  // Widens the current filters if needed so the requested node is guaranteed
  // to be visible/selectable.
  useEffect(() => {
    function onExternalSelect(e: Event) {
      const id = (e as CustomEvent<string>).detail;
      const node = nodes.find((n) => n.id === id);
      if (!node) return;
      hasAutoFittedRef.current = false;
      setTypeFilter((prev) => (prev.has(node.type) ? prev : new Set(prev).add(node.type)));
      setStatusFilter((prev) => (prev === "all" || prev === node.curationStatus ? prev : "all"));
      setFocusMode(false);
      setSelectedId(id);
      setPanelOpen(true);
    }
    window.addEventListener(GRAPH_SELECT_NODE_EVENT, onExternalSelect);
    return () => window.removeEventListener(GRAPH_SELECT_NODE_EVENT, onExternalSelect);
  }, [nodes]);

  // Layout spacing (JP, 2026-12-13: dots too close together). Before: the
  // library defaults, charge -30, link distance 30, no collision force.
  // The force-graph instance appears only after the dynamic import loads, so
  // this waits for it, then sets the forces once; they persist across filter changes.
  useEffect(() => {
    let raf = 0;
    let tries = 0;
    const apply = () => {
      const fg = fgRef.current;
      if (!fg) {
        // About 10 s at 60 fps; past that the graph module failed to load.
        if (++tries < 600) raf = requestAnimationFrame(apply);
        return;
      }
      fg.d3Force("charge")?.strength(GRAPH_CHARGE).distanceMax(GRAPH_CHARGE_RANGE);
      fg.d3Force("link")?.distance(GRAPH_LINK_DISTANCE);
      fg.d3Force("collide", forceCollide<FGNode>((n) => nodeRadius(n) + GRAPH_COLLIDE_GAP));
      fg.d3ReheatSimulation();
    };
    apply();
    return () => cancelAnimationFrame(raf);
  }, []);

  function zoomToFit() {
    fgRef.current?.zoomToFit(400, 48);
  }

  // Auto-fit only on the graph's first settle. Re-fitting on every engine
  // stop (which also fires after every filter/focus-mode change) zoomed out
  // further each time a large set of nodes came into view, shrinking dots
  // past the point of legibility — hence the "blurry, overlapping" look.
  // A user can always re-center manually with the "Fit to view" button.
  const hasAutoFittedRef = useRef(false);
  function handleEngineStop() {
    if (hasAutoFittedRef.current) return;
    // A plain non-reactive "run once" guard — deliberately a ref, not state,
    // since turning it into state would re-render on every settle instead of
    // only the first. onEngineStop is a callback out of force-graph's own
    // internal d3-force loop rather than a DOM event, which the compiler
    // can't classify as a safe context for mutating a ref the way it does
    // toggleType/toggleTask/etc. above (identical pattern, not flagged there).
    // eslint-disable-next-line react-hooks/immutability
    hasAutoFittedRef.current = true;
    zoomToFit();
  }

  // The filters live in the side panel, which is hidden below lg until opened.
  // Opens a checkbox filter if needed, then focuses its first box.
  // A node preview replaces the filters, so it closes first.
  function focusFilter(id: string) {
    selectNode(null);
    setPanelOpen(true);
    requestAnimationFrame(() => {
      const root = document.getElementById(id);
      const toggle = root?.querySelector<HTMLButtonElement>("button[aria-expanded]");
      if (toggle?.getAttribute("aria-expanded") === "false") toggle.click();
      requestAnimationFrame(() => root?.querySelector<HTMLInputElement>('input[type="checkbox"]')?.focus());
    });
  }
  function focusStatus() {
    selectNode(null);
    setPanelOpen(true);
    requestAnimationFrame(() => statusRef.current?.focus());
  }
  const statusRef = useRef<HTMLSelectElement>(null);

  // Graph shortcuts, also listed in the "?" panel (components/KeyboardShortcuts.tsx).
  // Added once: every handler called here only uses state setters and refs.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (e.key === "Escape") {
        // A dialog (search or shortcuts) closes first and marks the key handled;
        // the preview stays open.
        if (e.defaultPrevented || document.querySelector('[role="dialog"][aria-modal="true"]')) return;
        selectNode(null);
        setPanelOpen(false);
        return;
      }
      if (shouldIgnoreShortcut(e)) return;
      const key = e.key.toLowerCase();
      if (key === "f" && e.shiftKey) toggleFullscreen();
      else if (key === "f") zoomToFit();
      else if (key === "r" && !e.shiftKey) resetAllFilters();
      else if (key === "q" && !e.shiftKey) focusFilter("graph-trust-signals");
      else if (key === "e" && !e.shiftKey) focusFilter("graph-tasks");
      else if (key === "s" && !e.shiftKey) focusStatus();
      else if (key === "l" && !e.shiftKey) setShowNodeList((v) => !v);
      else if (/^[1-5]$/.test(e.key)) toggleType(NODE_TYPE_ORDER[Number(e.key) - 1]);
      else return;
      e.preventDefault();
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []); // eslint-disable-line react-hooks/exhaustive-deps -- handlers use only setters and refs

  // Short "phrase" labels, not full titles — keeps individual labels small
  // enough that the collision check below can actually fit several at once.
  const MAX_LABEL_CHARS = 40;
  function shortLabel(title: string) {
    return title.length > MAX_LABEL_CHARS ? title.slice(0, MAX_LABEL_CHARS) + "…" : title;
  }

  // On-screen label size: 14 px for hovered or selected nodes, 13 px for
  // the rest (were 11 and 10). Canvas fonts cannot read CSS variables, so the body
  // font family is read once from the page.
  function labelPx(priority: boolean) {
    return priority ? 14 : 13;
  }
  function labelFontFamily() {
    if (!labelFontCache) labelFontCache = getComputedStyle(document.body).fontFamily || "sans-serif";
    return labelFontCache;
  }

  type LabelSide = "right" | "left" | "bottom" | "top";
  const LABEL_SIDES: LabelSide[] = ["right", "left", "bottom", "top"];

  function computeLabelRect(
    node: PositionedFGNode,
    ctx: CanvasRenderingContext2D,
    globalScale: number,
    priority: boolean,
    side: LabelSide
  ): Rect {
    const r = nodeRadius(node);
    const fontSize = labelPx(priority) / globalScale;
    ctx.font = `${fontSize}px ${labelFontFamily()}`;
    const width = ctx.measureText(shortLabel(node.title)).width;
    const gap = 2;
    if (side === "right") {
      const x0 = node.x + r + gap;
      const y0 = node.y - fontSize * 0.65;
      return [x0, y0, x0 + width, y0 + fontSize * 1.3];
    }
    if (side === "left") {
      const x1 = node.x - r - gap;
      const y0 = node.y - fontSize * 0.65;
      return [x1 - width, y0, x1, y0 + fontSize * 1.3];
    }
    if (side === "bottom") {
      const x0 = node.x - width / 2;
      const y0 = node.y + r + gap;
      return [x0, y0, x0 + width, y0 + fontSize * 1.3];
    }
    // top
    const x0 = node.x - width / 2;
    const y1 = node.y - r - gap;
    return [x0, y1 - fontSize * 1.3, x0 + width, y1];
  }

  function drawLabel(
    node: FGNode,
    ctx: CanvasRenderingContext2D,
    globalScale: number,
    priority: boolean,
    side: LabelSide,
    rect: Rect
  ) {
    ctx.font = `${labelPx(priority) / globalScale}px ${labelFontFamily()}`;
    ctx.fillStyle = resolveColor("var(--color-ink)");
    ctx.textAlign = side === "left" ? "right" : side === "right" ? "left" : "center";
    ctx.textBaseline = "middle";
    const x = side === "left" ? rect[2] : side === "right" ? rect[0] : (rect[0] + rect[2]) / 2;
    const y = (rect[1] + rect[3]) / 2;
    ctx.fillText(shortLabel(node.title), x, y);
  }

  /**
   * Tries each side in turn and draws at the first position that doesn't
   * collide with anything already claimed this frame (other labels, node
   * dots, link lines). Returns false only if literally every side collides
   * (dense-cluster edge case) — the label is then skipped rather than drawn
   * on top of something.
   */
  function placeLabel(
    node: PositionedFGNode,
    ctx: CanvasRenderingContext2D,
    globalScale: number,
    priority: boolean
  ): boolean {
    for (const side of LABEL_SIDES) {
      const rect = computeLabelRect(node, ctx, globalScale, priority, side);
      if (claimLabelRect(rect)) {
        drawLabel(node, ctx, globalScale, priority, side, rect);
        return true;
      }
    }
    return false;
  }

  // Runs once per frame, before any node is drawn. Seeds the obstacle set
  // with every node's own dot and every visible link line, then reserves
  // label space for the hovered/selected node(s) so they get first pick of
  // position — all before any label-vs-label collision is considered.
  function onRenderFramePre(ctx: CanvasRenderingContext2D, globalScale: number) {
    labelRectsRef.current = [];
    lineSegmentsRef.current = [];
    linkColorsRef.current = {
      faint: resolveColor("var(--color-graph-link)"),
      strong: resolveColor("var(--color-graph-link-strong)"),
    };

    for (const n of graphData.nodes) {
      if (n.x == null || n.y == null) continue;
      const r = nodeRadius(n);
      labelRectsRef.current.push([n.x - r, n.y - r, n.x + r, n.y + r]);
    }

    for (const l of graphData.links) {
      const s = typeof l.source === "string" ? nodeById.get(l.source) : l.source;
      const t = typeof l.target === "string" ? nodeById.get(l.target) : l.target;
      if (!s || !t || s.x == null || s.y == null || t.x == null || t.y == null) continue;
      lineSegmentsRef.current.push([s.x, s.y, t.x, t.y]);
    }

    for (const id of [hoverId, selectedId]) {
      if (!id) continue;
      const n = nodeById.get(id);
      if (!n || n.x == null || n.y == null) continue;
      // Just checked above — TS doesn't narrow FGNode's optional x/y into
      // PositionedFGNode's required ones from a `== null` guard on its own.
      placeLabel(n as PositionedFGNode, ctx, globalScale, true);
    }
  }

  const nodeCanvasObject = useCallback(
    // The library's own callback type declares x/y optional (true before the
    // first simulation tick) — this paint callback only ever runs after,
    // when they're always set.
    (rawNode: FGNode, ctx: CanvasRenderingContext2D, globalScale: number) => {
      const node = rawNode as PositionedFGNode;
      const r = nodeRadius(node);
      const isHighlighted = !highlightId || node.id === highlightId || highlightNeighbors?.has(node.id);
      ctx.globalAlpha = isHighlighted ? 1 : 0.3;
      if (DOT_STYLE === "shape") {
        const shape = NODE_TYPE_SHAPE[node.type];
        const neutral = resolveColor("var(--color-muted-ink)");
        traceShape(ctx, shape, node.x, node.y, shape === "ring" ? r * 0.8 : r);
        if (shape === "ring") {
          ctx.lineWidth = r * 0.45;
          ctx.strokeStyle = neutral;
          ctx.stroke();
        } else {
          ctx.fillStyle = neutral;
          ctx.fill();
        }
        // The selection outline below follows the same shape.
        traceShape(ctx, shape, node.x, node.y, r);
      } else {
        ctx.beginPath();
        ctx.arc(node.x, node.y, r, 0, 2 * Math.PI, false);
        ctx.fillStyle = resolveColor(NODE_TYPE_DOT_VAR[node.type as NodeType]);
        ctx.fill();
      }
      const isPriority = node.id === selectedId || node.id === hoverId;
      if (isPriority) {
        ctx.lineWidth = (node.id === selectedId ? 2.5 : 1.5) / globalScale;
        ctx.strokeStyle = resolveColor("var(--color-ink)");
        ctx.stroke();
      }
      ctx.globalAlpha = 1;

      // Progressive label disclosure: at low zoom only the highlighted
      // cluster is even a candidate; among candidates, a label only ever
      // draws if it doesn't collide with one already claimed this frame —
      // so labels never overlap, they just thin out in crowded areas.
      // Priority (hover/selected) labels are already placed in
      // onRenderFramePre (after obstacles were seeded, so they still dodge
      // every dot/line) — skip here to avoid drawing them a second time.
      if (isPriority) return;

      const isCandidate = globalScale > 2.5 || (highlightId != null && highlightNeighbors?.has(node.id));
      if (!isCandidate) return;

      placeLabel(node, ctx, globalScale, false);
    },
    // placeLabel (and the computeLabelRect/drawLabel/claimLabelRect it calls)
    // doesn't close over any reactive component state — only refs
    // (labelRectsRef, lineSegmentsRef) and its own arguments — so it's
    // effectively stable across renders despite being redeclared each one;
    // omitted deliberately rather than listed as a dependency that would
    // always "change".
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [hoverId, selectedId, highlightId, highlightNeighbors, nodeById]
  );

  const selectedNode = selectedId ? getNodeById(selectedId) : undefined;

  // When a preview opens, move keyboard focus to its title so screen-reader and
  // keyboard users land in the content that just replaced the filters.
  const typesGroupRef = useRef<HTMLDivElement>(null);
  const previewHeadingRef = useRef<HTMLHeadingElement>(null);
  useEffect(() => {
    if (selectedId) previewHeadingRef.current?.focus({ preventScroll: true });
  }, [selectedId]);

  // Type chips (JP, 2026-12-13): no fill. The icon carries the type's dot colour, so
  // the chips double as the colour key. A hidden type gets a dashed border and grey
  // icon and text; aria-pressed carries the same state for screen readers.
  const typeChipClass = (on: boolean) =>
    `inline-flex items-center gap-1 overflow-hidden rounded-full border bg-card py-1 pl-2 pr-0 text-xs font-semibold transition-colors hover:bg-muted-surface focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest ${
      on ? "border-muted-ink/60 text-ink" : "border-dashed border-muted-ink/70 text-muted-ink"
    }`;
  const plainButtonClass =
    "inline-flex items-center gap-1.5 overflow-hidden rounded-full border border-border bg-card px-3 py-1 text-xs font-semibold text-ink hover:bg-muted-surface focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest";
  const overlayButtonClass =
    "flex h-8 items-center justify-center gap-1.5 rounded-md px-2 border border-muted-ink/70 bg-card text-ink shadow-sm transition-colors hover:border-forest/50 hover:text-forest focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest";
  // Shown on hover and on keyboard focus of the overlay button it belongs to.
  const tooltipClass =
    "pointer-events-none absolute bottom-full right-0 mb-2 flex items-center gap-2 whitespace-nowrap rounded-md border border-border bg-card px-2.5 py-1.5 text-xs font-semibold text-ink opacity-0 shadow-md transition-opacity duration-100 group-hover:opacity-100 group-has-[:focus-visible]:opacity-100";

  // One control per row, grouped (node types, quality and task filters, list tools) with dividers (JP, 2026-12-13).
  const filtersAndHelp = (
    <div className="divide-y divide-border [&>*]:py-3 [&>*:first-child]:pt-0">
      <div
        ref={typesGroupRef}
        role="group"
        aria-label="Node types"
        tabIndex={-1}
        className="flex flex-col items-start gap-1.5 outline-none"
      >
        {NODE_TYPE_ORDER.map((t, i) => {
          const on = typeFilter.has(t);
          return (
            <button
              key={t}
              type="button"
              onClick={() => toggleType(t)}
              aria-pressed={on}
              aria-keyshortcuts={String(i + 1)}
              className={typeChipClass(on)}
            >
              {DOT_STYLE === "shape" && <ShapeGlyph shape={NODE_TYPE_SHAPE[t]} />}
              <span style={{ color: on ? NODE_TYPE_ICON_VAR[t] : undefined }} className="inline-flex">
                <NodeTypeIcon type={t} />
              </span>
              {NODE_TYPE_PLURAL[t]}
              <Kbd className={CHIP_KEY_CLASS}>{i + 1}</Kbd>
            </button>
          );
        })}
      </div>

      <div role="group" aria-label="Quality and task filters" className="flex flex-col items-start gap-1.5">
        <CheckboxDropdown
          id="graph-trust-signals"
          label="Quality Signals"
          shortcut="Q"
          options={TRUST_SIGNAL_OPTIONS.map((o) => ({ key: o.key, label: o.label, group: o.group }))}
          selected={trustSignalFilter}
          onToggle={toggleTrustSignal}
          onClear={clearTrustSignalFilter}
        />
        <CheckboxDropdown
          id="graph-tasks"
          label="Evaluation Tasks"
          shortcut="E"
          options={TASK_ORDER.map((t) => ({ key: t, label: TASK_LABELS[t], group: TASK_GROUPS[t] }))}
          selected={taskFilter}
          onToggle={(key) => toggleTask(key as EvaluativeTask)}
          onClear={clearTaskFilter}
        />
        <label className="inline-flex items-center overflow-hidden rounded-full border border-border bg-card py-1 pl-3 pr-0 text-xs text-ink focus-within:outline focus-within:outline-2 focus-within:outline-offset-2 focus-within:outline-forest">
          <select
            ref={statusRef}
            value={statusFilter}
            onChange={(e) => changeStatusFilter(e.target.value)}
            aria-label="Curation status"
            aria-keyshortcuts="S"
            className="bg-transparent pr-1 text-xs text-ink outline-none"
          >
            <option value="all">All statuses</option>
            {statuses.map((s) => (
              <option key={s} value={s}>
                Status: {s}
              </option>
            ))}
          </select>
          <Kbd className={CHIP_KEY_CLASS}>S</Kbd>
        </label>
      </div>

      <div>
        <div className="flex flex-col items-start gap-1.5">
          <button type="button" onClick={resetAllFilters} aria-keyshortcuts="R" className={`${plainButtonClass} !pr-0`}>
            Reset filters
            <Kbd className={CHIP_KEY_CLASS}>R</Kbd>
          </button>
          <button
            type="button"
            onClick={() => setShowNodeList((v) => !v)}
            aria-expanded={showNodeList}
            aria-controls="graph-node-list"
            aria-keyshortcuts="L"
            className={`${plainButtonClass} !pr-0`}
          >
            {showNodeList ? "Hide node list" : "Node list"}
            <Kbd className={CHIP_KEY_CLASS}>L</Kbd>
          </button>
        </div>
        {showNodeList && (
          <div id="graph-node-list" className="mt-2 max-h-72 overflow-y-auto rounded-md border border-border bg-card p-1">
            {graphData.nodes.length === 0 ? (
              <p className="px-2 py-1 text-xs text-muted-ink">No nodes match the current filters.</p>
            ) : (
              <ul className="space-y-0.5">
                {graphData.nodes
                  .slice()
                  .sort((a, b) => a.title.localeCompare(b.title))
                  .map((n) => (
                    <li key={n.id}>
                      <button
                        type="button"
                        onClick={() => selectNode(n.id === selectedId ? null : n.id)}
                        aria-pressed={n.id === selectedId}
                        className="flex w-full items-center gap-1.5 truncate rounded px-2 py-1 text-left text-xs text-ink hover:bg-muted-surface"
                      >
                        <span className="inline-flex shrink-0 items-center gap-1 text-muted-ink">
                          <NodeTypeIcon type={n.type} />
                          {NODE_TYPE_LABELS[n.type]}
                        </span>
                        <span className="truncate">{n.title}</span>
                      </button>
                    </li>
                  ))}
              </ul>
            )}
          </div>
        )}
        <p className="sr-only" aria-live="polite">
          {graphData.nodes.length} nodes · {graphData.links.length} edges
          {focusMode ? " (focused)" : ""}
        </p>
      </div>

    </div>
  );

  const preview = selectedNode ? (
    <div>
      <button
        type="button"
        onClick={() => {
          selectNode(null);
          // The preview unmounts; put keyboard focus back at the top of the filters.
          requestAnimationFrame(() => typesGroupRef.current?.focus({ preventScroll: false }));
        }}
        aria-keyshortcuts="Escape"
        className="mb-4 flex items-center gap-1 text-xs font-semibold text-forest hover:underline focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest"
      >
        <span aria-hidden>←</span> Back to filters
        <Kbd className="ml-1">Esc</Kbd>
      </button>
      <NodeTypeBadge type={selectedNode.type} />
      <h2
        ref={previewHeadingRef}
        tabIndex={-1}
        className="mt-2 break-words text-sm font-semibold leading-snug text-ink outline-none"
      >
        {selectedNode.title}
      </h2>
      <p className="mt-1 break-words text-xs text-muted-ink">
        {NODE_TYPE_LABELS[selectedNode.type]} · {selectedNode.curationStatus} ·{" "}
        {neighborsOf.get(selectedNode.id)?.size ?? 0} connection
        {(neighborsOf.get(selectedNode.id)?.size ?? 0) === 1 ? "" : "s"}
      </p>
      {getFiveCs(selectedNode).length > 0 && (
        <div className="mt-2 flex flex-wrap gap-1">
          {getFiveCs(selectedNode).map((c) => (
            <span
              key={c}
              className="inline-flex items-center rounded-full border border-border bg-muted-surface px-2 py-0.5 text-xs font-semibold text-ink"
            >
              {FIVE_C_LABELS[c]}
            </span>
          ))}
        </div>
      )}
      {(() => {
        const summary = nodeSummary(selectedNode);
        return summary ? <p className="mt-3 break-words text-sm leading-relaxed text-ink">{summary}</p> : null;
      })()}
      <div className="mt-4 flex flex-col gap-2">
        <button
          type="button"
          onClick={toggleFocusMode}
          className={`rounded-md border px-3 py-1.5 text-xs font-semibold transition-colors ${
            focusMode ? "border-forest bg-forest text-paper" : "border-border bg-card text-ink hover:bg-muted-surface"
          }`}
        >
          {focusMode ? "Show full graph" : "Focus this neighborhood"}
        </button>
        <Link
          href={`/nodes/${selectedNode.id}`}
          className="rounded-md border border-border bg-card px-3 py-1.5 text-center text-xs font-semibold text-ink hover:bg-muted-surface"
        >
          Open {selectedNode.id} page
        </Link>
      </div>

      {(() => {
        const neighborIds = Array.from(neighborsOf.get(selectedNode.id) ?? []);
        const neighborNodes = neighborIds
          .map((id) => getNodeById(id))
          .filter((n): n is GraphNode => !!n)
          .sort((a, b) => a.title.localeCompare(b.title));
        if (neighborNodes.length === 0) return null;
        return (
          <div className="mt-4 border-t border-border pt-3">
            <p className="text-xs font-semibold text-muted-ink">Connected nodes ({neighborNodes.length})</p>
            <ul className="mt-2 space-y-1">
              {neighborNodes.map((n) => {
                const isExpanded = expandedNeighbors.has(n.id);
                const summary = isExpanded ? nodeSummary(n) : null;
                return (
                  <li key={n.id} className="rounded-md border border-border">
                    <button
                      type="button"
                      onClick={() => toggleNeighborExpanded(n.id)}
                      aria-expanded={isExpanded}
                      className="flex w-full items-center gap-1.5 px-2 py-1.5 text-left text-xs hover:bg-muted-surface"
                    >
                      <span aria-hidden className="w-3 shrink-0 text-muted-ink">
                        {isExpanded ? "▾" : "▸"}
                      </span>
                      <span className="inline-flex shrink-0 items-center gap-1 text-muted-ink">
                        <NodeTypeIcon type={n.type} />
                        {NODE_TYPE_LABELS[n.type]}
                      </span>
                      <span className="min-w-0 truncate">{n.title}</span>
                    </button>
                    {isExpanded && (
                      <div className="border-t border-border px-2 py-2">
                        <p className="break-words text-sm leading-relaxed text-ink">{summary ?? "No summary available."}</p>
                        <button
                          type="button"
                          onClick={() => selectNode(n.id)}
                          className="mt-2 text-xs font-semibold text-forest hover:underline"
                        >
                          Show {n.id} in the graph
                        </button>
                      </div>
                    )}
                  </li>
                );
              })}
            </ul>
          </div>
        );
      })()}
    </div>
  ) : null;

  return (
    // No card borders (JP, 2026-12-13): the canvas fills the page left of the
    // panel, and the two are set apart only by the hairline splitter.
    <div
      ref={shellRef}
      style={{ ["--panel-w" as string]: `${panelWidth}px` }}
      className="relative flex h-full flex-col bg-paper lg:grid lg:grid-cols-[minmax(0,1fr)_9px_var(--panel-w)] lg:grid-rows-[minmax(0,1fr)]"
    >
      <div ref={containerRef} className="relative min-h-0 min-w-0 flex-1 overflow-hidden">
        <ForceGraph2D
          ref={fgRef}
          graphData={graphData}
          nodeId="id"
          nodeLabel={(n: FGNode) => `${NODE_TYPE_LABELS[n.type]}: ${n.title}`}
          nodeCanvasObject={nodeCanvasObject}
          nodePointerAreaPaint={(rawNode: FGNode, color: string, ctx: CanvasRenderingContext2D, globalScale: number) => {
            const node = rawNode as PositionedFGNode;
            // At least 6 screen pixels of hit area: with the whole graph in view a
            // dot is 2 to 4 pixels wide and clicks missed it (JP, 2026-12-12).
            const r = Math.max(nodeRadius(node), 6 / (globalScale || 1) - 2);
            ctx.fillStyle = color;
            ctx.beginPath();
            ctx.arc(node.x, node.y, r + 2, 0, 2 * Math.PI, false);
            ctx.fill();
          }}
          onNodeHover={(n: FGNode | null) => setHoverId(n ? n.id : null)}
          // Click opens the node page, as the panel text says; Cmd/Ctrl-click opens it
          // in a new tab; Shift-click previews it in the side panel without leaving
          // the graph (needed for "Focus this neighborhood") (JP, 2026-12-12).
          onNodeClick={(n: FGNode, ev: MouseEvent) => {
            if (ev.shiftKey) {
              selectNode(n.id === selectedId ? null : n.id);
              return;
            }
            const url = `/nodes/${n.id}`;
            if (ev.metaKey || ev.ctrlKey) window.open(url, "_blank", "noopener");
            else router.push(url);
          }}
          onBackgroundClick={() => selectNode(null)}
          onEngineStop={handleEngineStop}
          // Low floor so zoomToFit ("Fit to view") can actually zoom out
          // far enough to fit the full graph — a higher floor (e.g. 0.55)
          // silently clamps zoomToFit before it reaches the bbox-fitting scale.
          minZoom={0.05}
          onRenderFramePre={onRenderFramePre}
          linkColor={(l: FGLink) => {
            const s = linkEndpointId(l.source);
            const t = linkEndpointId(l.target);
            const touchesHighlight = highlightId && (s === highlightId || t === highlightId);
            return touchesHighlight ? linkColorsRef.current.strong : linkColorsRef.current.faint;
          }}
          linkWidth={(l: FGLink) => {
            const s = linkEndpointId(l.source);
            const t = linkEndpointId(l.target);
            const touchesHighlight = highlightId && (s === highlightId || t === highlightId);
            return touchesHighlight ? 1.4 : 0.5;
          }}
          linkDirectionalArrowLength={3}
          linkDirectionalArrowRelPos={1}
          width={graphWidth || undefined}
          height={graphHeight}
          cooldownTicks={100}
          backgroundColor="rgba(0,0,0,0)"
        />

        {/* Below lg the panel is hidden behind this button so the canvas keeps
            the whole viewport width. */}
        <button
          type="button"
          onClick={() => setPanelOpen((o) => !o)}
          aria-expanded={panelOpen}
          aria-controls="graph-panel"
          className="absolute left-3 top-3 z-30 rounded-full border border-muted-ink/70 bg-card px-3 py-1 text-xs font-semibold text-ink shadow-sm focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest lg:hidden"
        >
          {panelOpen ? "Close filters" : "Filters"}
        </button>

        {/* Over the canvas rather than in the panel: they belong to the graph.
            Bottom-right keeps them clear of the node tooltip, which follows the cursor. */}
        <div className={`absolute bottom-3 right-3 z-10 items-center gap-1.5 ${panelOpen ? "hidden lg:flex" : "flex"}`}>
          <span className="group relative">
          <button
            type="button"
            onClick={zoomToFit}
            aria-describedby="graph-fit-tip"
            aria-keyshortcuts="F"
            className={overlayButtonClass}
          >
            <span className="sr-only">Fit the whole graph in view</span>
            <svg
              width="15"
              height="15"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth={2}
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden
            >
              {/* arrows pulling inward: gather the graph back into the frame */}
              <path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" />
              <path d="M9.5 9.5l-4-4M14.5 9.5l4-4M9.5 14.5l-4 4M14.5 14.5l4 4" />
            </svg>
            <Kbd className="!px-1 !py-0" aria-hidden>F</Kbd>
          </button>
          <span role="tooltip" id="graph-fit-tip" className={tooltipClass}>
            Fit to view
          </span>
          </span>
          <span className="group relative">
          <button
            type="button"
            onClick={toggleFullscreen}
            aria-pressed={isFullscreen}
            aria-describedby="graph-fullscreen-tip"
            aria-keyshortcuts="Shift+F"
            className={overlayButtonClass}
          >
            <span className="sr-only">{isFullscreen ? "Exit full screen" : "View the graph full screen"}</span>
            <svg
              width="15"
              height="15"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth={2}
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden
            >
              {isFullscreen ? (
                <path d="M9 3v6H3M15 21v-6h6M3 15h6v6M21 9h-6V3" />
              ) : (
                <path d="M3 9V3h6M21 9V3h-6M3 15v6h6M21 15v6h-6" />
              )}
            </svg>
            <Kbd className="!px-1 !py-0" aria-hidden>⇧F</Kbd>
          </button>
          <span role="tooltip" id="graph-fullscreen-tip" className={tooltipClass}>
            {isFullscreen ? "Exit full screen" : "Full screen"}
          </span>
          </span>
        </div>
      </div>

      {/* Splitter: a hairline with a wider grab area. Hidden below lg, where the
          panel is an overlay and there is no width to trade. */}
      <div
        role="separator"
        aria-orientation="vertical"
        aria-label="Resize the side panel"
        aria-valuenow={panelWidth}
        aria-valuemin={PANEL_MIN}
        aria-valuemax={PANEL_MAX}
        tabIndex={0}
        onPointerDown={onHandlePointerDown}
        onPointerMove={onHandlePointerMove}
        onPointerUp={endHandleDrag}
        onPointerCancel={endHandleDrag}
        onKeyDown={onHandleKeyDown}
        className="group hidden cursor-col-resize touch-none select-none justify-center focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-[-2px] focus-visible:outline-forest lg:flex"
      >
        <span className="h-full w-px bg-border transition-colors group-hover:w-[3px] group-hover:bg-forest/60" />
      </div>

      <aside
        id="graph-panel"
        aria-label="Graph filters"
        className={`${
          panelOpen ? "absolute inset-0 z-20 block pt-14" : "hidden"
        } min-h-0 min-w-0 overflow-y-auto bg-paper px-4 pb-6 lg:static lg:z-auto lg:block lg:px-5 lg:pt-5`}
      >
        {preview ?? filtersAndHelp}
      </aside>
    </div>
  );
}
