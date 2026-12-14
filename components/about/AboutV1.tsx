// About, direction 1: "One claim, drawn". The research question as the
// headline, a real claim drawn as a small graph beside it, the same claim read
// from paper to question, then the five kinds of page with their counts.
import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import type { NodeType } from "@/lib/data-shared";
import { QuestionText } from "@/components/home/shared";
import type { AboutData } from "./about-data";
import MiniGraph from "./MiniGraph";
import { AnnotatedPage, FILL, MethodsAndTools, NextLinks, NotHere, TypeDefinitions, TypeIcon, fmt } from "./shared";

const LINK = "text-forest underline underline-offset-2";

function Step({ type, id, title, children }: { type: NodeType; id: string; title: string; children: React.ReactNode }) {
  return (
    <li className="relative min-w-0 pl-5 lg:pl-0 lg:pt-6">
      {/* Coloured tick: on the left on phones, along the top on wide screens. */}
      <span className="absolute left-0 top-1 h-[calc(100%-0.5rem)] w-[3px] rounded-full lg:top-0 lg:h-[3px] lg:w-full" style={{ background: FILL[type] }} aria-hidden />
      <p className="flex items-center gap-1.5 text-[14px] text-muted-ink">
        <TypeIcon type={type} />
        {NODE_TYPE_LABELS[type]} <span className="mono">{id}</span>
      </p>
      <Link href={`/nodes/${id}`} className="mt-1.5 block font-heading text-[19px] font-semibold leading-snug hover:text-forest hover:underline">
        {title}
      </Link>
      <div className="mt-2 text-[14px] leading-relaxed text-muted-ink">{children}</div>
    </li>
  );
}

function Verb({ children }: { children: string }) {
  return (
    <li aria-hidden className="flex items-center gap-1.5 py-1 pl-5 text-[13px] text-muted-ink lg:-mt-3 lg:flex-col lg:justify-start lg:gap-0 lg:px-3 lg:pt-0">
      <ArrowDown className="h-3.5 w-3.5 lg:hidden" />
      <span className="whitespace-nowrap">{children}</span>
      <ArrowRight className="hidden h-4 w-4 lg:block" />
    </li>
  );
}

function Kind({ type, count, className = "" }: { type: NodeType; count: number; className?: string }) {
  return (
    <Link href={`/nodes?type=${type}`} className={`group block ${className}`}>
      <span className="flex items-center gap-1.5 text-[15px] text-muted-ink group-hover:text-ink">
        <TypeIcon type={type} size={16} />
        <span className="group-hover:underline">{NODE_TYPE_PLURAL[type]}</span>
      </span>
      <span className="mt-1 block font-heading text-[44px] font-semibold leading-none tracking-[-0.02em] tabular-nums sm:text-[56px]">{fmt(count)}</span>
    </Link>
  );
}

function Rel({ verb, links, className = "" }: { verb: string; links: number; className?: string }) {
  return (
    <div className={`flex items-center gap-3 text-[13px] text-muted-ink md:flex-col md:items-stretch md:gap-1 md:px-3 md:text-center ${className}`}>
      <ArrowDown className="h-4 w-4 md:hidden" aria-hidden />
      <span>{verb}</span>
      <span className="hidden items-center md:flex" aria-hidden>
        <span className="h-px flex-1 bg-muted-ink/75" />
        <ArrowRight className="-ml-1 h-3.5 w-3.5" />
      </span>
      <span className="tabular-nums">{fmt(links)} links</span>
    </div>
  );
}

export default function AboutV1({ data }: { data: AboutData }) {
  const ex = data.example;
  const { counts, links } = data;
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 pb-24 pt-12 sm:px-6 lg:pt-16">
      <header className="grid items-center gap-12 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] lg:gap-14">
        <div>
          <h1 className="text-[34px] font-semibold leading-[1.06] tracking-[-0.03em] text-balance sm:text-[50px] lg:text-[60px]">
            <QuestionText text={data.question} />
          </h1>
          <p className="mt-8 max-w-[32rem] text-[17px] leading-relaxed">
            LIVES (Living Evidence Synthesis) answers this question from published benchmarks. Every question, claim,
            piece of evidence, caveat, and source has its own page.
          </p>
          <NextLinks className="mt-8" />
        </div>
        <figure>
          <div className="pt-8">
            <MiniGraph nodes={ex.nodes} edges={ex.edges} />
          </div>
          <figcaption className="mt-4 max-w-[30rem] text-[14px] leading-relaxed text-muted-ink">
            Claim{" "}
            <Link href={`/nodes/${ex.claim.id}`} className={`mono ${LINK}`}>
              {ex.claim.id}
            </Link>{" "}
            with the {ex.claim.evidence} evidence pages that support it, the {ex.claim.caveats} caveats on them and the question it
            answers, all inside the frame of the paper they come from. Point at a dot, or tab to it, to read its title.
          </figcaption>
        </figure>
      </header>

      <section className="mt-24" aria-labelledby="walk-heading">
        <h2 id="walk-heading" className="type-h2 font-semibold">
          One claim, read from the paper up
        </h2>
        <ol className="mt-8 grid gap-y-2 lg:grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)_auto_minmax(0,1fr)_auto_minmax(0,1fr)]">
          <Step type="SRC" id={ex.source.id} title={ex.source.title}>
            {ex.source.cite}. {ex.source.evidence} evidence pages come from this paper.
          </Step>
          <Verb>is quoted in</Verb>
          <Step type="EVD" id={ex.evidence.id} title={ex.evidence.title}>
            <q className="italic">{ex.evidence.quote.text}</q> <span className="whitespace-nowrap">({ex.evidence.quote.page})</span>
          </Step>
          <Verb>supports</Verb>
          <Step type="CLM" id={ex.claim.id} title={ex.claim.title}>
            Supported by {ex.claim.evidence} evidence pages, which carry {ex.claim.caveats} caveats.
          </Step>
          <Verb>answers</Verb>
          <Step type="QUE" id={ex.question.id} title={ex.question.title}>
            {ex.question.claims} claims answer this question.
          </Step>
        </ol>
      </section>

      <section className="mt-24" aria-labelledby="types-heading">
        <h2 id="types-heading" className="type-h2 font-semibold">
          The five kinds of page, counted
        </h2>
        <p className="mt-1 text-[15px] text-muted-ink">Each number links to the list of those pages.</p>
        {/* Sources are the master node: each source frames the caveats, evidence, claims and questions drawn from it. */}
        <div className="relative mt-12 rounded-2xl border-[1.75px] px-5 pb-6 pt-10 md:px-8" style={{ borderColor: FILL.SRC }}>
          <div className="absolute -top-5 left-5 bg-paper px-2 md:left-8">
            <Link href="/nodes?type=SRC" className="group flex items-baseline gap-2">
              <span className="font-heading text-[34px] font-semibold leading-none tabular-nums">{fmt(counts.SRC)}</span>
              <span className="flex items-center gap-1.5 text-[15px] text-muted-ink group-hover:text-ink group-hover:underline">
                <TypeIcon type="SRC" size={16} />
                {NODE_TYPE_PLURAL.SRC}
              </span>
            </Link>
          </div>
          <div className="grid gap-4 md:grid-cols-[auto_minmax(0,1fr)_auto_minmax(0,1fr)_auto_minmax(0,1fr)_auto] md:items-center">
            <Kind type="CVT" count={counts.CVT} />
            <Rel verb="qualify" links={links.qualifies} />
            <Kind type="EVD" count={counts.EVD} />
            <Rel verb="support" links={links.supports} />
            <Kind type="CLM" count={counts.CLM} />
            <Rel verb="answer" links={links.answers} />
            <Kind type="QUE" count={counts.QUE} />
          </div>
        </div>
        <TypeDefinitions />
      </section>

      <section className="mt-24" aria-labelledby="read-heading">
        <h2 id="read-heading" className="type-h2 mb-8 font-semibold">
          How to read a page
        </h2>
        <AnnotatedPage ex={ex} />
      </section>

      <section className="mt-24" aria-labelledby="not-heading">
        <h2 id="not-heading" className="type-h2 mb-6 font-semibold">
          What this site does not do
        </h2>
        <NotHere />
      </section>

      <div className="mt-20">
        <MethodsAndTools />
      </div>
    </main>
  );
}
