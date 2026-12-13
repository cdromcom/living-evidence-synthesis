// Direction B (?d=b): data-forward. The node counts as one proportional bar,
// then small charts built from the graph: evidence per claim, links by kind,
// and sources by publication year. Charts are HTML boxes, not scaled SVG, so
// their text stays at its set size on phones.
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
      <p className="mt-4 text-[15px] text-muted-ink">{fmt(total)} nodes in all.</p>
    </div>
  );
}

function EvidencePerClaim({ rows, totalClaims }: { rows: HomeData["evidencePerClaim"]; totalClaims: number }) {
  const max = Math.max(...rows.map((r) => r.claims));
  const oneToThree = rows.filter((r) => r.evidence >= 1 && r.evidence <= 3).reduce((s, r) => s + r.claims, 0);
  const none = rows.find((r) => r.evidence === 0)?.claims ?? 0;
  return (
    <figure className="flex flex-col rounded-lg border border-border bg-card p-5">
      <figcaption>
        <h3 className="type-h3 font-semibold">How much evidence backs each claim</h3>
        <p className="mt-1 text-[15px] text-muted-ink">
          {oneToThree} of {totalClaims} claims rest on one to three evidence items; {none} have none yet.
        </p>
      </figcaption>
      <div
        className="mt-6 flex min-h-44 flex-1 items-end gap-[3px]"
        role="img"
        aria-label={`Bar chart of claims by number of supporting evidence items: ${rows.map((r) => `${r.evidence} items, ${r.claims} claims`).join("; ")}.`}
      >
        {rows.map((r) => (
          <div key={r.evidence} className="flex h-full flex-1 flex-col justify-end">
            {r.claims > 0 && (
              <span className="mb-1 text-center text-[12px] tabular-nums text-muted-ink max-sm:hidden">{r.claims}</span>
            )}
            <div
              className="rounded-t-[2px]"
              style={{ height: `${(r.claims / max) * 82}%`, minHeight: r.claims ? 2 : 0, background: MARK.EVD }}
            />
          </div>
        ))}
      </div>
      <div className="flex gap-[3px] border-t border-ink/60 pt-1.5" aria-hidden>
        {rows.map((r) => (
          <span key={r.evidence} className="flex-1 text-center text-[12px] tabular-nums text-muted-ink">
            {r.evidence % 3 === 0 ? r.evidence : ""}
          </span>
        ))}
      </div>
      <p className="mt-1 text-center text-[14px] text-muted-ink">Evidence items supporting the claim</p>
    </figure>
  );
}

function LinkBars({ links }: { links: HomeData["links"] }) {
  const rows = [
    { label: "Caveat qualifies evidence", n: links.qualifies, color: MARK.CVT },
    { label: "Evidence supports claim", n: links.supports, color: MARK.CLM },
    { label: "Evidence derived from source", n: links.derivedFrom, color: MARK.SRC },
  ];
  const max = Math.max(...rows.map((r) => r.n));
  return (
    <figure className="rounded-lg border border-border bg-card p-5">
      <figcaption>
        <h3 className="type-h3 font-semibold">Links between nodes</h3>
      </figcaption>
      <ul className="mt-4 space-y-3.5">
        {rows.map((r) => (
          <li key={r.label}>
            <div className="flex items-baseline justify-between gap-3 text-[15px]">
              <span>{r.label}</span>
              <span className="font-medium tabular-nums">{fmt(r.n)}</span>
            </div>
            <div className="mt-1.5 h-2 rounded-full bg-muted-surface">
              <div className="h-2 rounded-full" style={{ width: `${(r.n / max) * 100}%`, background: r.color }} />
            </div>
          </li>
        ))}
      </ul>
    </figure>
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

export default function HomeDirectionB({ data }: { data: HomeData }) {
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
          What the graph contains
        </h2>
        <p className="mt-1 max-w-[40rem] text-[15px] text-muted-ink">
          Evidence backs claims, claims answer questions, and caveats qualify evidence. Each bar is sized by its count.
        </p>
        <div className="mt-6">
          <Composition counts={data.counts} />
        </div>
      </section>

      <section className="mt-10 grid gap-4 lg:grid-cols-[minmax(0,1.5fr)_minmax(0,1fr)]" aria-label="Charts">
        <EvidencePerClaim rows={data.evidencePerClaim} totalClaims={data.counts.CLM} />
        <div className="grid gap-4">
          <LinkBars links={data.links} />
          <SourceYears rows={data.sourcesByYear} />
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
