// Direction C (?d=c): atlas. A plate with one dot per node, in rings by type
// (questions at the centre, sources on the outside), a legend with hanging
// old-style numerals and small-capital labels, and a calm single column.
import Link from "next/link";
import { NODE_TYPE_PLURAL } from "@/lib/ui";
import type { NodeType } from "@/lib/data-shared";
import { OVERARCHING_RQ, fmt, type HomeData } from "./home-data";
import { HeroButtons, QuestionText } from "./shared";

const ORDER: NodeType[] = ["QUE", "CLM", "EVD", "CVT", "SRC"];
// The graph page's dot colours, so the plate matches /graph; the legend
// carries every count in text.
const DOT: Record<NodeType, string> = {
  QUE: "var(--color-node-question)",
  CLM: "var(--color-node-claim)",
  EVD: "var(--color-node-evidence)",
  CVT: "var(--color-node-caveat)",
  SRC: "var(--color-node-source)",
};
const ROLE: Record<NodeType, string> = {
  QUE: "What the synthesis asks",
  CLM: "Answers drawn from the papers",
  EVD: "Findings that support the claims",
  CVT: "Limits that qualify the evidence",
  SRC: "The papers themselves",
};

const STEP = 8.5; // distance between dots along a track and between tracks
const GAP = 10; // extra space between one type's ring and the next

type Dot = { x: number; y: number; type: NodeType };

/** Lays each type's dots on concentric tracks, filling outward. */
function layoutPlate(counts: HomeData["counts"]) {
  const dots: Dot[] = [];
  const bands: { type: NodeType; inner: number; outer: number }[] = [];
  let r = 0;
  for (const type of ORDER) {
    let left = counts[type];
    const inner = r;
    let track = r === 0 ? STEP : r + STEP;
    while (left > 0) {
      const fits = Math.max(1, Math.floor((2 * Math.PI * track) / STEP));
      const n = Math.min(fits, left);
      // A part-filled last track is spread evenly around the full circle.
      const offset = (track / STEP) * 0.7;
      for (let i = 0; i < n; i++) {
        const a = offset + (2 * Math.PI * i) / n;
        dots.push({ x: track * Math.cos(a), y: track * Math.sin(a), type });
      }
      left -= n;
      r = track;
      track += STEP;
    }
    bands.push({ type, inner, outer: r });
    r += GAP;
  }
  return { dots, bands, radius: r };
}

function Plate({ counts }: { counts: HomeData["counts"] }) {
  const { dots, bands, radius } = layoutPlate(counts);
  const size = Math.ceil(radius + 8);
  return (
    <svg
      viewBox={`${-size} ${-size} ${size * 2} ${size * 2}`}
      className="h-auto w-full"
      role="img"
      aria-label={`One dot per node: ${ORDER.map((t) => `${counts[t]} ${NODE_TYPE_PLURAL[t].toLowerCase()}`).join(", ")}, in rings from the centre outward.`}
    >
      {bands.map((b) => (
        <circle key={b.type} r={b.outer + GAP / 2} fill="none" style={{ stroke: "var(--color-border)" }} strokeWidth={0.75} />
      ))}
      <line x1={-size} y1={0} x2={size} y2={0} style={{ stroke: "var(--color-border)" }} strokeWidth={0.5} strokeDasharray="2 4" />
      <line x1={0} y1={-size} x2={0} y2={size} style={{ stroke: "var(--color-border)" }} strokeWidth={0.5} strokeDasharray="2 4" />
      {dots.map((d, i) => (
        <circle key={i} cx={d.x.toFixed(1)} cy={d.y.toFixed(1)} r={d.type === "SRC" ? 3.2 : 2.6} style={{ fill: DOT[d.type] }} />
      ))}
    </svg>
  );
}

const smallCaps = { fontVariantCaps: "small-caps", letterSpacing: "0.04em" } as const;
const oldstyle = { fontVariantNumeric: "oldstyle-nums proportional-nums" } as const;

export default function HomeDirectionC({ data }: { data: HomeData }) {
  const { counts } = data;
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-5xl px-5 pb-24 pt-14 sm:px-8">
      <section className="mx-auto max-w-3xl text-center">
        <div className="mx-auto h-[3px] w-12 bg-forest" aria-hidden />
        <h1 className="mt-7 font-heading text-[32px] font-normal leading-[1.15] tracking-[-0.015em] text-balance sm:text-[46px]">
          <QuestionText text={OVERARCHING_RQ} />
        </h1>
        <HeroButtons className="mt-8 justify-center" />
      </section>

      <section className="mt-16 border-t border-border pt-12" aria-labelledby="atlas-heading">
        <div className="grid items-center gap-10 md:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
          <figure className="mx-auto w-full max-w-[420px]">
            <Plate counts={counts} />
            <figcaption className="mt-3 text-center font-heading text-[15px] italic text-muted-ink">
              Each dot is one node in the graph.
            </figcaption>
          </figure>

          <div>
            <h2 id="atlas-heading" className="font-heading text-[26px] font-normal leading-tight">
              What we know now
            </h2>
            <p className="mt-2 max-w-[30rem] text-[16px] leading-relaxed text-muted-ink">
              Read the plate from the centre outward: evidence backs claims, claims answer questions, and caveats qualify
              evidence. Sources sit on the outer ring.
            </p>
            {/* Numerals hang in a right-aligned column to the left of the labels. */}
            <ul className="mt-6 divide-y divide-border border-y border-border">
              {ORDER.map((t) => (
                <li key={t}>
                <Link href={`/nodes?type=${t}`} className="group grid grid-cols-[4.5rem_minmax(0,1fr)] items-baseline gap-x-4 py-3">
                  <span className="text-right font-heading text-[30px] leading-none" style={oldstyle}>
                    {fmt(counts[t])}
                  </span>
                  <span>
                    <span className="flex items-center gap-2 text-[17px] font-semibold group-hover:underline" style={smallCaps}>
                      <span aria-hidden className="inline-block size-2.5 rounded-full" style={{ background: DOT[t] }} />
                      {NODE_TYPE_PLURAL[t]}
                    </span>
                    <span className="block text-[15px] text-muted-ink">{ROLE[t]}</span>
                  </span>
                </Link>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      <section className="mt-16" aria-labelledby="claims-c">
        <h2 id="claims-c" className="text-center font-heading text-[26px] font-normal">
          Claims with the most supporting evidence
        </h2>
        <ol className="mx-auto mt-8 max-w-3xl space-y-3">
          {data.bestSupported.map(({ node }, idx) => (
            <li key={node.id} className="relative">
              <span
                aria-hidden
                className="absolute -left-12 top-4 hidden w-8 text-right font-heading text-[26px] text-muted-ink lg:block"
                style={oldstyle}
              >
                {idx + 1}
              </span>
              <Link
                href={`/nodes/${node.id}`}
                className="block rounded-md border border-border bg-card px-5 py-4 transition-colors hover:border-forest/40"
              >
                <span className="text-[15px] text-muted-ink" style={smallCaps}>
                  <span className="lg:hidden">{idx + 1}. </span>Claim <span className="mono text-[14px]" style={{ fontVariantCaps: "normal", letterSpacing: 0 }}>{node.id}</span>
                </span>
                <p className="mt-1 font-heading text-[19px] leading-snug">{node.title}</p>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </main>
  );
}
