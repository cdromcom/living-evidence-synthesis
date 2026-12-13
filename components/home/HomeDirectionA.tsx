// Direction A (?d=a): editorial. The question set like a journal title, with a
// drawn figure of the five node types and the links between them.
import Link from "next/link";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import { NODE_TYPE_LABELS } from "@/lib/ui";
import { OVERARCHING_RQ, fmt, type HomeData } from "./home-data";
import { HeroButtons, QuestionText } from "./shared";

const FILL = {
  QUE: "var(--color-node-question)",
  CLM: "var(--color-node-claim)",
  EVD: "var(--color-node-evidence)",
  CVT: "var(--color-node-caveat)",
  SRC: "var(--color-node-source)",
} as const;
const STROKE = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
} as const;

// The figure is drawn on a 420-unit-wide canvas; at 360 px on a phone the
// smallest text (17 units) still renders at about 12 to 14 px.
function GraphFigure({ data }: { data: HomeData }) {
  const { counts, links } = data;
  const X = 150; // the vertical spine
  const R = 15;
  const rows = { QUE: 40, CLM: 150, EVD: 262, SRC: 392 } as const;
  const cvt = { x: 360, y: rows.EVD };

  const node = (type: keyof typeof FILL, x: number, y: number) => (
    <circle cx={x} cy={y} r={R} style={{ fill: FILL[type], stroke: STROKE[type] }} strokeWidth={2} />
  );
  const countLabel = (type: "QUE" | "CLM" | "EVD" | "SRC", label: string) => (
    <g>
      <text x={X - R - 14} y={rows[type] + 6} textAnchor="end" className="font-heading" style={{ fontSize: 32, fontWeight: 600, fill: "var(--color-ink)", fontVariantNumeric: "lining-nums tabular-nums" }}>
        {fmt(counts[type])}
      </text>
      <text x={X - R - 14} y={rows[type] + 29} textAnchor="end" style={{ fontSize: 18, fill: "var(--color-muted-ink)" }}>
        {label}
      </text>
    </g>
  );
  const edgeLabel = (y: number, verb: string, detail: string, x = X + 14, anchor: "start" | "end" = "start") => (
    <g textAnchor={anchor}>
      <text x={x} y={y} style={{ fontSize: 18, fill: "var(--color-ink)", fontStyle: "italic" }} className="font-heading">
        {verb}
      </text>
      <text x={x} y={y + 21} style={{ fontSize: 17, fill: "var(--color-muted-ink)" }}>
        {detail}
      </text>
    </g>
  );

  return (
    <svg viewBox="0 0 420 440" className="h-auto w-full" role="img" aria-labelledby="fig-a-title">
      <title id="fig-a-title">
        {`Diagram: ${counts.EVD} evidence items support ${counts.CLM} claims, which answer ${counts.QUE} questions; ${counts.CVT} caveats qualify the evidence; evidence is derived from ${counts.SRC} sources.`}
      </title>
      <defs>
        <marker id="arrow-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" style={{ fill: "var(--color-muted-ink)" }} />
        </marker>
      </defs>
      <g style={{ stroke: "var(--color-muted-ink)" }} strokeWidth={1.5} fill="none">
        {/* evidence -> claim, claim -> question (arrows point up) */}
        <line x1={X} y1={rows.EVD - R - 4} x2={X} y2={rows.CLM + R + 6} markerEnd="url(#arrow-a)" />
        <line x1={X} y1={rows.CLM - R - 4} x2={X} y2={rows.QUE + R + 6} markerEnd="url(#arrow-a)" strokeDasharray="4 4" />
        {/* evidence -> source (arrow points down) */}
        <line x1={X} y1={rows.EVD + R + 4} x2={X} y2={rows.SRC - R - 6} markerEnd="url(#arrow-a)" />
        {/* caveat -> evidence (arrow points left) */}
        <line x1={cvt.x - R - 4} y1={cvt.y} x2={X + R + 6} y2={rows.EVD} markerEnd="url(#arrow-a)" />
      </g>
      {edgeLabel(rows.QUE + 50, "answer", "not stored as links")}
      {edgeLabel(rows.CLM + 38, "support", `${fmt(links.supports)} links`)}
      {edgeLabel(rows.EVD - 34, "qualify", `${fmt(links.qualifies)} links`, cvt.x - R - 8, "end")}
      {edgeLabel(rows.EVD + 62, "derived from", `${fmt(links.derivedFrom)} links`)}
      {node("QUE", X, rows.QUE)}
      {node("CLM", X, rows.CLM)}
      {node("EVD", X, rows.EVD)}
      {node("SRC", X, rows.SRC)}
      {node("CVT", cvt.x, cvt.y)}
      {countLabel("QUE", "questions")}
      {countLabel("CLM", "claims")}
      {countLabel("EVD", "evidence")}
      {countLabel("SRC", "sources")}
      <text x={cvt.x} y={cvt.y + R + 32} textAnchor="middle" className="font-heading" style={{ fontSize: 32, fontWeight: 600, fill: "var(--color-ink)" }}>
        {fmt(counts.CVT)}
      </text>
      <text x={cvt.x} y={cvt.y + R + 54} textAnchor="middle" style={{ fontSize: 18, fill: "var(--color-muted-ink)" }}>
        caveats
      </text>
    </svg>
  );
}

export default function HomeDirectionA({ data }: { data: HomeData }) {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 pb-24 pt-12 sm:px-6">
      <section className="grid items-start gap-x-14 gap-y-10 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)]">
        <div className="lg:pt-6">
          <p className="font-heading text-[17px] italic text-muted-ink">The question this synthesis follows</p>
          <div className="mt-4 h-px w-16 bg-ink" aria-hidden />
          <h1 className="mt-6 font-heading text-[34px] font-semibold leading-[1.08] tracking-[-0.025em] text-balance sm:text-[52px]">
            <QuestionText text={OVERARCHING_RQ} />
          </h1>
          <p className="mt-6 max-w-[34rem] text-[17px] leading-relaxed text-muted-ink">
            Each finding in the graph is a node. Evidence from the papers supports claims, claims answer questions, and caveats
            qualify the evidence.
          </p>
          <HeroButtons className="mt-8" />
        </div>

        <figure className="rounded-lg border border-border bg-card px-3 pb-5 pt-6 sm:px-8">
          <GraphFigure data={data} />
          <figcaption className="mt-4 border-t border-border pt-3 font-heading text-[15px] italic leading-snug text-muted-ink">
            Figure 1. The five node types and the links between them, counted from the current graph. The dashed line
            follows the method: claims answer questions, but the graph does not store these as links.
          </figcaption>
        </figure>
      </section>

      <section className="mt-20" aria-labelledby="claims-a">
        <div className="flex items-baseline justify-between gap-4 border-t-2 border-ink pt-4">
          <h2 id="claims-a" className="type-h2 font-semibold">
            Claims with the most supporting evidence
          </h2>
          <Link href="/nodes?type=CLM" className="hidden shrink-0 text-[15px] text-forest underline-offset-4 hover:underline sm:inline">
            All {data.counts.CLM} claims
          </Link>
        </div>
        <ol className="mt-6 grid gap-4 md:grid-cols-2">
          {data.bestSupported.map(({ node }, idx) => (
            <li key={node.id}>
              <Link
                href={`/nodes/${node.id}`}
                className="flex h-full items-start gap-5 rounded-lg border border-border bg-card p-5 transition-colors hover:border-forest/40"
              >
                <span className="font-heading text-[40px] font-semibold leading-[0.9] text-muted-ink" style={{ fontVariantNumeric: "oldstyle-nums" }}>
                  {idx + 1}
                </span>
                <div className="min-w-0 flex-1">
                  <NodeTypeBadge type={node.type} id={node.id} />
                  <p className="mt-2 font-heading text-[19px] leading-snug" title={`${NODE_TYPE_LABELS[node.type]} node ${node.id}`}>
                    {node.title}
                  </p>
                </div>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </main>
  );
}
