// About, direction 2: "From paper to page". The pipeline as one wide journey
// with counts at each stop, every page in the graph as one dot, then one real
// finding followed from its paper to its question.
import Link from "next/link";
import { ArrowDown, FileText, ListChecks, ScanSearch, UserCheck, type LucideIcon } from "lucide-react";
import { NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import type { NodeType } from "@/lib/data-shared";
import { QuestionText } from "@/components/home/shared";
import type { AboutData } from "./about-data";
import { AnnotatedPage, MethodsAndTools, NextLinks, NotHere, TypeDefinitions, TypeIcon, fmt } from "./shared";

const LINK = "text-forest underline underline-offset-2";

// Dots use the darker -fg colours so each dot reaches 3:1 on the page.
const DOT: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

type Stop = { Icon: LucideIcon; n: number; label: string; note: React.ReactNode; action?: string };

function Journey({ stops }: { stops: Stop[] }) {
  return (
    <ol className="grid gap-0 xl:grid-cols-4">
      {stops.map(({ Icon, n, label, note, action }, i) => (
        <li key={label} className="relative pb-10 pl-14 xl:pb-0 xl:pl-0 xl:pr-6">
          {/* The line to the next stop: down on phones, across on wide screens. */}
          {i < stops.length - 1 && (
            <>
              <span className="absolute bottom-0 left-[21px] top-12 w-px bg-border xl:hidden" aria-hidden />
              <span className="absolute left-14 right-2 top-[22px] hidden h-px bg-border xl:block" aria-hidden />
            </>
          )}
          <span className="absolute left-0 top-0 flex h-11 w-11 items-center justify-center rounded-full border border-forest text-forest xl:static">
            <Icon className="h-5 w-5" aria-hidden />
          </span>
          {action && (
            <span className="absolute left-14 top-[2px] hidden max-w-[calc(100%-4.5rem)] bg-paper pr-2 text-[13px] leading-tight text-muted-ink xl:block">
              {action}
            </span>
          )}
          <p className="font-heading text-[64px] font-semibold leading-none tracking-[-0.03em] tabular-nums xl:mt-6 xl:text-[88px]">
            {fmt(n)}
          </p>
          <p className="mt-2 text-[17px] font-medium">{label}</p>
          <div className="mt-1 max-w-[17rem] text-[14px] leading-relaxed text-muted-ink">{note}</div>
          {action && (
            <p className="mt-4 flex items-center gap-1.5 text-[13px] text-muted-ink xl:hidden">
              <ArrowDown className="h-3.5 w-3.5" aria-hidden />
              {action}
            </p>
          )}
        </li>
      ))}
    </ol>
  );
}

const PITCH = 10; // px between dot centres
const COLS = 16;

/** One dot per page of a type, 16 to a row, the short row on top. */
function DotBlock({ type, count }: { type: NodeType; count: number }) {
  const full = Math.floor(count / COLS);
  const rest = count % COLS;
  const dots = `radial-gradient(circle, ${DOT[type]} 3.4px, transparent 3.9px)`;
  return (
    <Link
      href={`/nodes?type=${type}`}
      className="group flex w-[160px] flex-col justify-end rounded-sm"
      aria-label={`${fmt(count)} ${NODE_TYPE_PLURAL[type].toLowerCase()}: open the list`}
    >
      <span aria-hidden className="flex flex-col">
        {rest > 0 && <span style={{ width: rest * PITCH, height: PITCH, backgroundImage: dots, backgroundSize: `${PITCH}px ${PITCH}px` }} />}
        <span style={{ width: COLS * PITCH, height: full * PITCH, backgroundImage: dots, backgroundSize: `${PITCH}px ${PITCH}px` }} />
      </span>
      <span aria-hidden className="mt-3 block border-t border-ink/50 pt-2 font-heading text-[34px] font-semibold leading-none tabular-nums">
        {fmt(count)}
      </span>
      <span aria-hidden className="mt-1 flex items-center gap-1.5 text-[15px] text-muted-ink group-hover:text-ink group-hover:underline">
        <TypeIcon type={type} />
        {NODE_TYPE_PLURAL[type]}
      </span>
    </Link>
  );
}

function Walk({ type, id, title, verb, children }: { type: NodeType; id: string; title: string; verb?: string; children: React.ReactNode }) {
  return (
    <li className="relative grid grid-cols-[2rem_minmax(0,1fr)] gap-x-4">
      <span className="relative flex justify-center" aria-hidden>
        <span className="mt-1 h-4 w-4 rounded-full ring-4 ring-paper" style={{ background: DOT[type] }} />
        {verb && <span className="absolute bottom-0 top-6 w-[2px] bg-border" />}
      </span>
      <div className="pb-10">
        <p className="flex items-center gap-1.5 text-[14px] text-muted-ink">
          <TypeIcon type={type} />
          {NODE_TYPE_LABELS[type]} <span className="mono">{id}</span>
        </p>
        <Link href={`/nodes/${id}`} className="mt-1 block max-w-[36rem] font-heading text-[22px] font-semibold leading-snug hover:text-forest hover:underline">
          {title}
        </Link>
        <div className="mt-2 max-w-[38rem] text-[15px] leading-relaxed text-muted-ink">{children}</div>
        {verb && <p className="mt-5 text-[13px] text-muted-ink">{verb}</p>}
      </div>
    </li>
  );
}

export default function AboutV2({ data }: { data: AboutData }) {
  const ex = data.example;
  const { counts } = data;
  const stops: Stop[] = [
    {
      Icon: FileText,
      n: counts.SRC,
      label: "papers",
      note: "Benchmark studies, each with its own source page",
      action: "AI models extract findings",
    },
    {
      Icon: ScanSearch,
      n: counts.EVD,
      label: "evidence pages",
      note: `${fmt(data.evidenceWithScreenshot)} of them show a screenshot of the quoted page`,
      action: "Models appraise each paper",
    },
    {
      Icon: ListChecks,
      n: data.signals,
      label: "quality signals",
      note: `${data.signalKinds} kinds, recorded on the ${counts.SRC} source pages`,
      action: "A person reviews",
    },
    {
      Icon: UserCheck,
      n: data.notReviewed,
      label: "pages waiting for review",
      note: (
        <>
          <span className="block">
            {data.statuses.map(([s, n]) => (
              <span key={s} className="block">
                {fmt(n)} marked “{s}”
              </span>
            ))}
          </span>
          <Link href="/review" className={LINK}>
            Review status
          </Link>
        </>
      ),
    },
  ];
  const order: NodeType[] = ["CVT", "EVD", "CLM", "QUE", "SRC"];

  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 pb-24 pt-12 sm:px-6 lg:pt-16">
      <header className="max-w-4xl">
        <h1 className="text-[36px] font-semibold leading-[1.05] tracking-[-0.03em] text-balance sm:text-[52px] lg:text-[68px]">
          How a benchmark paper becomes pages you can check
        </h1>
        <p className="mt-6 max-w-[38rem] text-[17px] leading-relaxed">
          LIVES (Living Evidence Synthesis) gathers what benchmarks show on one question:{" "}
          <span className="font-heading text-[19px] italic">
            <QuestionText text={data.question} />
          </span>
        </p>
      </header>

      <section className="mt-16 lg:mt-20" aria-label="From paper to page, with counts">
        <Journey stops={stops} />
      </section>

      <section className="mt-24" aria-labelledby="dots-heading">
        <h2 id="dots-heading" className="type-h2 font-semibold">
          All {fmt(data.totalPages)} pages, one dot each
        </h2>
        <p className="mt-1 text-[15px] text-muted-ink">Caveats qualify evidence, evidence supports claims, and claims answer questions.</p>
        <div className="mt-10 flex flex-wrap items-end gap-x-10 gap-y-12">
          {order.map((t) => (
            <DotBlock key={t} type={t} count={counts[t]} />
          ))}
        </div>
        <TypeDefinitions />
      </section>

      <section className="mt-24 grid gap-10 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]" aria-labelledby="walk2-heading">
        <div>
          <h2 id="walk2-heading" className="type-h2 font-semibold">
            Follow one finding
          </h2>
          <p className="mt-2 max-w-[22rem] text-[15px] text-muted-ink">From the paper it was quoted from to the question it helps answer. Each title opens its page.</p>
        </div>
        <ol>
          <Walk type="SRC" id={ex.source.id} title={ex.source.title} verb="is quoted in">
            {ex.source.cite}. {ex.source.evidence} evidence pages come from this paper.
          </Walk>
          <Walk type="EVD" id={ex.evidence.id} title={ex.evidence.title} verb="supports">
            <blockquote className="border-l-2 border-border pl-4 font-heading text-[18px] italic leading-relaxed text-ink">
              “{ex.evidence.quote.text}”
            </blockquote>
            <p className="mt-2">{ex.evidence.quote.cite}</p>
          </Walk>
          <Walk type="CLM" id={ex.claim.id} title={ex.claim.title} verb="answers">
            Supported by {ex.claim.evidence} evidence pages, which carry {ex.claim.caveats} caveats.
          </Walk>
          <Walk type="QUE" id={ex.question.id} title={ex.question.title}>
            {ex.question.claims} claims answer this question.
          </Walk>
        </ol>
      </section>

      <section className="mt-16" aria-labelledby="read2-heading">
        <h2 id="read2-heading" className="type-h2 mb-8 font-semibold">
          How to read a page
        </h2>
        <AnnotatedPage ex={ex} />
      </section>

      <section className="mt-24" aria-labelledby="not2-heading">
        <h2 id="not2-heading" className="type-h2 mb-6 font-semibold">
          What this site does not do
        </h2>
        <NotHere />
        <div className="mt-10">
          <NextLinks />
        </div>
      </section>

      <div className="mt-20">
        <MethodsAndTools />
      </div>
    </main>
  );
}
