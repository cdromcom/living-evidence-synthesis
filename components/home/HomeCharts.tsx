// Homepage (Option B, JP 2026-12-13): the node counts as one proportional bar
// with each count hung from the left edge of its segment, then sources by
// publication year as a stacked area chart. Text is HTML, not scaled SVG, so it
// stays at its set size on phones.
import Link from "next/link";
import NodeTypeIcon from "@/components/NodeTypeIcon";
import { NODE_TYPE_PLURAL } from "@/lib/ui";
import type { NodeType } from "@/lib/data-shared";
import { OVERARCHING_RQ, fmt, type HomeData } from "./home-data";
import { HeroButtons, QuestionText } from "./shared";

const TYPES: NodeType[] = ["QUE", "CLM", "EVD", "CVT", "SRC"];
// Marks use the darker -fg colours in light mode so thin bars reach 3:1 on the page.
const MARK: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};
const FILL: Record<NodeType, string> = {
  QUE: "var(--color-node-question)",
  CLM: "var(--color-node-claim)",
  EVD: "var(--color-node-evidence)",
  CVT: "var(--color-node-caveat)",
  SRC: "var(--color-node-source)",
};

function Composition({ counts }: { counts: HomeData["counts"] }) {
  const total = TYPES.reduce((s, t) => s + counts[t], 0);
  // Each count hangs from the left edge of its bar segment by a line that
  // touches the bar. Labels sit on two rows so narrow neighbours do not
  // overlap and no long line crosses a label: questions, evidence and sources
  // low, claims and caveats high. A label near the right end sits to the left
  // of its line. Phones are too narrow for this, so they keep a two-column grid.
  const marks = TYPES.map((t, i) => {
    const before = TYPES.slice(0, i).reduce((sum, u) => sum + counts[u], 0);
    const left = (before / total) * 100;
    return { t, left, row: t === "CLM" || t === "CVT" ? 0 : 1, flip: left > 82 };
  });
  return (
    <div>
      <div className="flex h-4 w-full overflow-hidden rounded-[3px]" aria-hidden>
        {TYPES.map((t, i) => (
          <div key={t} style={{ flexGrow: counts[t], background: FILL[t] }} className={i ? "border-l-[3px] border-paper" : ""} />
        ))}
      </div>
      <ul className="relative hidden h-[164px] sm:block">
        {marks.map(({ t, left, row, flip }) => (
          <li key={t} className="absolute top-0" style={flip ? { right: `${100 - left}%` } : { left: `${left}%` }}>
            <Link
              href={`/nodes?type=${t}`}
              className={`group flex ${flip ? "flex-row-reverse text-right" : ""}`}
            >
              <span aria-hidden className="block w-[3px] shrink-0" style={{ background: FILL[t], height: row ? 96 : 20 }} />
              <span className={`block px-2.5 ${row ? "pt-[76px]" : "pt-0"}`}>
                <span className="block font-heading text-[34px] font-semibold leading-none tabular-nums">{fmt(counts[t])}</span>
                <span className={`mt-1.5 flex items-center gap-1.5 whitespace-nowrap text-[15px] text-muted-ink group-hover:text-ink group-hover:underline ${flip ? "justify-end" : ""}`}>
                  <span style={{ color: MARK[t] }} className="inline-flex">
                    <NodeTypeIcon type={t} />
                  </span>
                  {NODE_TYPE_PLURAL[t].toLowerCase()}
                </span>
              </span>
            </Link>
          </li>
        ))}
      </ul>
      <ul className="mt-5 grid grid-cols-2 gap-x-6 gap-y-5 sm:hidden">
        {TYPES.map((t) => (
          <li key={t}>
            <Link href={`/nodes?type=${t}`} className="group block border-l-[3px] pl-3" style={{ borderColor: FILL[t] }}>
              <span className="block font-heading text-[30px] font-semibold leading-none tabular-nums">{fmt(counts[t])}</span>
              <span className="mt-1.5 flex items-center gap-1.5 text-[15px] text-muted-ink group-hover:text-ink group-hover:underline">
                <span style={{ color: MARK[t] }} className="inline-flex">
                  <NodeTypeIcon type={t} />
                </span>
                {NODE_TYPE_PLURAL[t].toLowerCase()}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

function SourceYears({ data }: { data: HomeData["sourcesByYear"] }) {
  const { series, undated } = data;
  const max = Math.max(...series.map((r) => r.reviewed + r.other));
  const W = 600;
  const H = 160;
  const x = (i: number) => (i / (series.length - 1)) * W;
  const y = (v: number) => H - (v / max) * H;
  const lower = series.map((r, i) => `${x(i)},${y(r.reviewed)}`).join(" ");
  const upper = series.map((r, i) => `${x(i)},${y(r.reviewed + r.other)}`).join(" ");
  const back = series.map((r, i) => `${x(i)},${y(r.reviewed)}`).reverse().join(" ");
  const reviewedTotal = series.reduce((s, r) => s + r.reviewed, 0);
  const otherTotal = series.reduce((s, r) => s + r.other, 0);
  return (
    <figure className="rounded-lg border border-border bg-card p-5">
      <figcaption className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-2">
        <h3 className="type-h3 font-semibold">Sources by publication year</h3>
        <span className="flex flex-wrap gap-x-4 gap-y-1 text-[14px] text-muted-ink">
          <span className="flex items-center gap-1.5">
            <span aria-hidden className="inline-block h-3 w-3 rounded-[2px]" style={{ background: FILL.SRC }} />
            Peer reviewed ({reviewedTotal})
          </span>
          <span className="flex items-center gap-1.5">
            <span aria-hidden className="inline-block h-3 w-3 rounded-[2px]" style={{ background: FILL.SRC, opacity: 0.4 }} />
            Preprint or status not reported ({otherTotal})
          </span>
        </span>
      </figcaption>
      <div
        className="relative mt-6 h-40"
        role="img"
        aria-label={`Sources by year: ${series.map((r) => `${r.year}, ${r.reviewed + r.other} (${r.reviewed} peer reviewed)`).join("; ")}.`}
      >
        <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" className="absolute inset-0 h-full w-full overflow-visible" aria-hidden>
          <polygon points={`0,${H} ${lower} ${W},${H}`} fill={FILL.SRC} />
          <polygon points={`${upper} ${back}`} fill={FILL.SRC} fillOpacity={0.4} />
          <polyline points={upper} fill="none" stroke={MARK.SRC} strokeWidth={2} vectorEffect="non-scaling-stroke" />
        </svg>
        {series.map((r, i) => (
          <span
            key={r.year}
            className="absolute -translate-x-1/2 -translate-y-full pb-1 text-[13px] font-medium tabular-nums text-ink"
            style={{ left: `${(i / (series.length - 1)) * 100}%`, top: `${(y(r.reviewed + r.other) / H) * 100}%` }}
          >
            {r.reviewed + r.other}
          </span>
        ))}
      </div>
      <div className="relative mt-1.5 h-5 border-t border-ink/60" aria-hidden>
        {series.map((r, i) => (
          <span key={r.year} className="absolute top-1 -translate-x-1/2 text-[13px] tabular-nums text-muted-ink" style={{ left: `${(i / (series.length - 1)) * 100}%` }}>
            {r.year}
          </span>
        ))}
      </div>
      {undated > 0 && (
        <p className="mt-3 text-[14px] text-muted-ink">
          {undated} {undated === 1 ? "source has" : "sources have"} no reported year.
        </p>
      )}
    </figure>
  );
}

export default function HomePageContent({ data }: { data: HomeData }) {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 pb-24 pt-12 sm:px-6">
      <section className="max-w-4xl">
        <h1 className="text-[30px] font-semibold leading-[1.12] tracking-[-0.02em] text-balance sm:text-[42px]">
          <QuestionText text={OVERARCHING_RQ} />
        </h1>
        <HeroButtons className="mt-7" />
      </section>

      <section className="mt-12" aria-labelledby="corpus-b">
        <h2 id="corpus-b" className="type-h2 font-semibold">
          What we know now
        </h2>
        <p className="mt-1 max-w-[40rem] text-[15px] text-muted-ink">
          Evidence backs claims, claims answer questions, and caveats qualify evidence.
        </p>
        <div className="mt-6">
          <Composition counts={data.counts} />
        </div>
      </section>

      <section className="mt-6" aria-label="Sources by publication year">
        <SourceYears data={data.sourcesByYear} />
      </section>

      <section className="mt-14" aria-labelledby="claims-b">
        <h2 id="claims-b" className="type-h2 font-semibold">
          Claims with the most supporting evidence
        </h2>
        <ol className="mt-4 grid gap-3 md:grid-cols-2">
          {data.bestSupported.map(({ node }, idx) => (
            <li key={node.id}>
              <Link
                href={`/nodes/${node.id}`}
                className="flex h-full items-start gap-4 rounded-lg border border-border bg-card p-4 transition-colors hover:border-forest/40"
              >
                <span className="mono w-6 shrink-0 pt-0.5 text-right text-[14px] text-muted-ink">{idx + 1}</span>
                <div className="min-w-0 flex-1">
                  <span className="flex items-center gap-1.5 text-[14px] text-muted-ink">
                    <span style={{ color: MARK.CLM }} className="inline-flex">
                      <NodeTypeIcon type="CLM" />
                    </span>
                    Claim <span className="mono">{node.id}</span>
                  </span>
                  <p className="mt-1 font-medium leading-normal">{node.title}</p>
                </div>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </main>
  );
}
