// Homepage (Option B, JP 2026-12-13): the node counts as one proportional bar,
// then sources by publication year as a small bar chart. Charts are HTML boxes, not scaled SVG, so their text stays
// at its set size on phones.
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
  return (
    <div>
      <div className="flex h-4 w-full gap-[3px] overflow-hidden rounded-[3px]" aria-hidden>
        {TYPES.map((t) => (
          <div key={t} style={{ flexGrow: counts[t], background: FILL[t] }} />
        ))}
      </div>
      <ul className="mt-5 grid grid-cols-2 gap-x-6 gap-y-5 sm:grid-cols-5">
        {TYPES.map((t) => (
          <li key={t}>
            <Link href={`/nodes?type=${t}`} className="group block border-l-[3px] pl-3" style={{ borderColor: FILL[t] }}>
              <span className="block font-heading text-[34px] font-semibold leading-none tabular-nums">{fmt(counts[t])}</span>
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

function SourceYears({ rows }: { rows: HomeData["sourcesByYear"] }) {
  const dated = rows.filter((r) => /^\d{4}$/.test(r.year));
  const undated = rows.filter((r) => !/^\d{4}$/.test(r.year)).reduce((s, r) => s + r.sources, 0);
  const max = Math.max(...dated.map((r) => r.sources));
  return (
    <figure className="rounded-lg border border-border bg-card p-5">
      <figcaption>
        <h3 className="type-h3 font-semibold">Sources by publication year</h3>
      </figcaption>
      <div
        className="mt-4 flex h-24 items-end gap-2"
        role="img"
        aria-label={`Sources by year: ${dated.map((r) => `${r.year}, ${r.sources}`).join("; ")}.`}
      >
        {dated.map((r) => (
          <div key={r.year} className="flex h-full flex-1 flex-col justify-end">
            <span className="mb-1 text-center text-[12px] tabular-nums text-muted-ink">{r.sources}</span>
            <div className="rounded-t-[2px]" style={{ height: `${(r.sources / max) * 70}%`, background: MARK.SRC }} />
          </div>
        ))}
      </div>
      <div className="flex gap-2 border-t border-ink/60 pt-1.5" aria-hidden>
        {dated.map((r) => (
          <span key={r.year} className="flex-1 text-center text-[12px] tabular-nums text-muted-ink">
            {r.year}
          </span>
        ))}
      </div>
      {undated > 0 && <p className="mt-2 text-[14px] text-muted-ink">{undated} {undated === 1 ? "source has" : "sources have"} no reported year.</p>}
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

      <section className="mt-10 grid gap-4 md:grid-cols-2" aria-label="Charts">
        <SourceYears rows={data.sourcesByYear} />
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
