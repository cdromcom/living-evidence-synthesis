// Homepage (Option B, JP 2026-12-13): the node counts as a treemap above their figures (JP, 2026-12-21: the stacked
// bar became a treemap and the sources-by-year chart came off the page). Boxes are HTML, not scaled SVG.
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

type Tile = { t: NodeType; x: number; y: number; w: number; h: number };

/** Squarified treemap (Bruls, Huizing and van Wijk) of the node counts, in percent of a box `aspect` times as wide as tall. */
function treemap(counts: HomeData["counts"], aspect: number): Tile[] {
  const items = TYPES.map((t) => ({ t, v: counts[t] })).filter((i) => i.v > 0).sort((a, b) => b.v - a.v);
  const total = items.reduce((s, i) => s + i.v, 0);
  const out: Tile[] = [];
  let x = 0, y = 0, w = aspect, h = 1; // work in units where the box is aspect × 1
  let rest = items.map((i) => ({ ...i, a: (i.v / total) * aspect }));
  const worst = (row: { a: number }[], side: number) => {
    const s = row.reduce((n, r) => n + r.a, 0);
    const mx = Math.max(...row.map((r) => r.a)), mn = Math.min(...row.map((r) => r.a));
    return Math.max((side * side * mx) / (s * s), (s * s) / (side * side * mn));
  };
  while (rest.length) {
    const side = Math.min(w, h);
    let row = [rest[0]];
    let k = 1;
    while (k < rest.length && worst([...row, rest[k]], side) <= worst(row, side)) row = [...row, rest[k++]];
    rest = rest.slice(k);
    const s = row.reduce((n, r) => n + r.a, 0);
    if (w >= h) {
      const cw = s / h; let cy = y;
      for (const r of row) { const ch = r.a / cw; out.push({ t: r.t, x, y: cy, w: cw, h: ch }); cy += ch; }
      x += cw; w -= cw;
    } else {
      const ch = s / w; let cx = x;
      for (const r of row) { const cw = r.a / ch; out.push({ t: r.t, x: cx, y, w: cw, h: ch }); cx += cw; }
      y += ch; h -= ch;
    }
  }
  return out.map((o) => ({ ...o, x: (o.x / aspect) * 100, w: (o.w / aspect) * 100, y: o.y * 100, h: o.h * 100 }));
}

function Composition({ counts }: { counts: HomeData["counts"] }) {
  const tiles = treemap(counts, 2.5);
  return (
    <div>
      <div className="relative w-full overflow-hidden rounded-[3px]" style={{ aspectRatio: "5 / 2" }} aria-hidden>
        {tiles.map(({ t, x, y, w, h }) => (
          <Link
            key={t}
            href={`/nodes?type=${t}`}
            tabIndex={-1}
            className="absolute border-[1.5px] border-paper transition-opacity hover:opacity-80"
            style={{ left: `${x}%`, top: `${y}%`, width: `${w}%`, height: `${h}%`, background: FILL[t] }}
          />
        ))}
      </div>
      <ul className="mt-5 grid grid-cols-2 gap-x-6 gap-y-5 sm:grid-cols-5">
        {TYPES.map((t) => (
          <li key={t}>
            <Link href={`/nodes?type=${t}`} className="group block border-l-[3px] pl-3" style={{ borderColor: FILL[t] }}>
              <span className="block font-heading text-[34px] font-semibold leading-none tabular-nums">{fmt(counts[t])}</span>
              <span className="mt-1.5 flex items-center gap-1.5 text-sm text-muted-ink group-hover:text-ink group-hover:underline">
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
        <div className="mt-6">
          <Composition counts={data.counts} />
        </div>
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
                <span className="mono w-6 shrink-0 pt-0.5 text-right text-xs text-muted-ink">{idx + 1}</span>
                <div className="min-w-0 flex-1">
                  <span className="flex items-center gap-1.5 text-xs text-muted-ink">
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
