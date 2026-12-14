"use client";

// One real claim and the pages around it, drawn as dots and lines in the
// darker -fg node colours, so each dot reaches 3:1 on the page. Titles show
// on hover or keyboard focus only. Columns follow the structure diagram:
// caveats, evidence, claim, question. The source is the master node: a frame
// around every other dot, since each of them comes from that paper (JP, 2026-12-13).
// Lines draw in once on load (skipped with reduced motion).
import { useState } from "react";
import NodeTypeIcon from "@/components/NodeTypeIcon";
import { NODE_TYPE_ICON_VAR, NODE_TYPE_LABELS } from "@/lib/ui";
import type { NodeType } from "@/lib/data-shared";
import type { ExampleEdge, ExampleNode } from "./about-data";

const W = 600;
const H = 340;
// The source frame.
const FX = 16;
const FY = 16;
const COL_X: Record<NodeType, number> = { CVT: 70, EVD: 250, CLM: 430, QUE: 550, SRC: 250 };
const R: Record<NodeType, number> = { QUE: 17, CLM: 15, EVD: 11, CVT: 9, SRC: 14 };
const STEP: Record<NodeType, number> = { CVT: 62, EVD: 70, CLM: 0, QUE: 70, SRC: 0 };
// Reveal order, bottom up: source, evidence, claim, question, then caveats.
const DELAY: Record<NodeType, number> = { SRC: 0, EVD: 0.25, CLM: 0.55, QUE: 0.8, CVT: 1.05 };
const FILL: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

type Placed = ExampleNode & { x: number; y: number };

function layout(nodes: ExampleNode[]): Map<string, Placed> {
  const out = new Map<string, Placed>();
  const byType = new Map<NodeType, ExampleNode[]>();
  for (const n of nodes.filter((n) => n.type !== "SRC")) byType.set(n.type, [...(byType.get(n.type) ?? []), n]);
  for (const [type, list] of byType) {
    list.forEach((n, i) => {
      const y = 160 + (i - (list.length - 1) / 2) * STEP[type];
      out.set(n.id, { ...n, x: COL_X[type], y });
    });
  }
  return out;
}

function edgePath(a: Placed, b: Placed): string {
  const mx = (a.x + b.x) / 2;
  return `M${a.x},${a.y} C${mx},${a.y} ${mx},${b.y} ${b.x},${b.y}`;
}

export default function MiniGraph({ nodes, edges }: { nodes: ExampleNode[]; edges: ExampleEdge[] }) {
  const placed = layout(nodes);
  const source = nodes.find((n) => n.type === "SRC");
  const shown = edges.filter((e) => placed.has(e.from) && placed.has(e.to));
  const [active, setActive] = useState<string | null>(null);
  const near = new Set<string>();
  if (active) {
    near.add(active);
    for (const e of shown) {
      if (e.from === active) near.add(e.to);
      if (e.to === active) near.add(e.from);
    }
  }
  const act = active ? placed.get(active) : undefined;

  return (
    <div className="relative">
      <svg viewBox={`0 0 ${W} ${H}`} className="block h-auto w-full overflow-visible" role="group" aria-label="Claim and the pages linked to it">
        <rect
          x={FX}
          y={FY}
          width={W - 2 * FX}
          height={H - 2 * FY}
          rx={18}
          fill="none"
          stroke="var(--color-node-source-fg)"
          strokeWidth={1.75}
          className="about-pop"
          style={{ animationDelay: "0s", transformOrigin: "center" }}
        />
        {shown.map((e, i) => {
          const a = placed.get(e.from)!;
          const b = placed.get(e.to)!;
          const on = active && (e.from === active || e.to === active);
          const delay = Math.max(DELAY[a.type], DELAY[b.type]);
          return (
            <path
              key={i}
              d={edgePath(a, b)}
              pathLength={1}
              fill="none"
              stroke={on ? "var(--color-ink)" : "var(--color-muted-ink)"}
              strokeOpacity={active && !on ? 0.18 : on ? 0.9 : 0.75}
              strokeWidth={on ? 2 : 1.25}
              className="about-draw"
              style={{ animationDelay: `${delay}s` }}
            />
          );
        })}
        {Array.from(placed.values()).map((n) => {
          const dim = active !== null && !near.has(n.id);
          return (
            <a
              key={n.id}
              href={`/nodes/${n.id}`}
              aria-label={`${NODE_TYPE_LABELS[n.type]} ${n.id}: ${n.title}`}
              onMouseEnter={() => setActive(n.id)}
              onMouseLeave={() => setActive(null)}
              onFocus={() => setActive(n.id)}
              onBlur={() => setActive(null)}
              className="about-pop outline-none"
              style={{ animationDelay: `${DELAY[n.type] + 0.15}s`, transformOrigin: `${n.x}px ${n.y}px`, outline: "none" }}
            >
              {/* Larger invisible hit area than the dot. */}
              <circle cx={n.x} cy={n.y} r={R[n.type] + 10} fill="transparent" />
              {active === n.id && <circle cx={n.x} cy={n.y} r={R[n.type] + 5} fill="none" stroke="var(--color-forest)" strokeWidth={2} />}
              <circle
                cx={n.x}
                cy={n.y}
                r={R[n.type]}
                fill={FILL[n.type]}
                stroke="var(--color-paper)"
                strokeWidth={2.5}
                opacity={dim ? 0.3 : 1}
              />
            </a>
          );
        })}
      </svg>

      {/* Column names, in HTML so they stay at 13 px on phones. */}
      {(["CVT", "EVD", "CLM", "QUE"] as NodeType[]).map((t) => (
        <span
          key={t}
          aria-hidden
          className="pointer-events-none absolute top-0 flex -translate-x-1/2 -translate-y-full items-center gap-1 whitespace-nowrap pb-1 text-[13px] text-muted-ink"
          style={{ left: `${(COL_X[t] / W) * 100}%` }}
        >
          <span style={{ color: NODE_TYPE_ICON_VAR[t] }} className="inline-flex">
            <NodeTypeIcon type={t} />
          </span>
          {t === "CVT" ? "Caveats" : t === "EVD" ? "Evidence" : NODE_TYPE_LABELS[t]}
        </span>
      ))}
      {source && (
        <a
          href={`/nodes/${source.id}`}
          aria-label={`Source ${source.id}: ${source.title}`}
          className="absolute flex -translate-y-1/2 items-center gap-1 whitespace-nowrap bg-paper px-1.5 text-[13px] text-muted-ink hover:text-ink hover:underline"
          style={{ left: `${((FX + 14) / W) * 100}%`, top: `${((H - FY) / H) * 100}%` }}
        >
          <span style={{ color: NODE_TYPE_ICON_VAR.SRC }} className="inline-flex">
            <NodeTypeIcon type="SRC" />
          </span>
          Source <span className="mono">{source.id}</span>
        </a>
      )}

      {act && (
        <div
          role="status"
          className="pointer-events-none absolute z-10 w-[min(18rem,80vw)] rounded-md border border-border bg-card px-3 py-2 text-[13px] leading-snug shadow-sm"
          style={{
            left: `${(act.x / W) * 100}%`,
            top: `${(act.y / H) * 100}%`,
            transform: `translate(${act.x > W * 0.6 ? "calc(-100% - 16px)" : act.x < W * 0.3 ? "16px" : "-50%"}, ${act.x >= W * 0.3 && act.x <= W * 0.6 ? "calc(-100% - 18px)" : "-50%"})`,
          }}
        >
          <span className="flex items-center gap-1.5 text-muted-ink">
            <span style={{ color: NODE_TYPE_ICON_VAR[act.type] }} className="inline-flex">
              <NodeTypeIcon type={act.type} />
            </span>
            {NODE_TYPE_LABELS[act.type]} <span className="mono">{act.id}</span>
          </span>
          <span className="mt-0.5 block font-medium text-ink">{act.title}</span>
        </div>
      )}
    </div>
  );
}
