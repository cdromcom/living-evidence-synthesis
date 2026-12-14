// Pieces both About page directions use: the type definitions, the annotated
// miniature of a real evidence page, the next links,
// and the closed Methods and tools section.
import Link from "next/link";
import { ChevronDown } from "lucide-react";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import NodeTypeIcon from "@/components/NodeTypeIcon";
import Kbd from "@/components/Kbd";
import { NODE_TYPE_ORDER, type NodeType } from "@/lib/data-shared";
import { NODE_TYPE_ICON_VAR, NODE_TYPE_PLURAL } from "@/lib/ui";
import type { AboutData } from "./about-data";

export const fmt = (n: number) => n.toLocaleString("en-US");

export const FILL: Record<NodeType, string> = {
  QUE: "var(--color-node-question-fg)",
  CLM: "var(--color-node-claim-fg)",
  EVD: "var(--color-node-evidence-fg)",
  CVT: "var(--color-node-caveat-fg)",
  SRC: "var(--color-node-source-fg)",
};

export function TypeIcon({ type, size = 14 }: { type: NodeType; size?: number }) {
  return (
    <span style={{ color: NODE_TYPE_ICON_VAR[type] }} className="inline-flex">
      <NodeTypeIcon type={type} size={size} />
    </span>
  );
}

const TYPE_TEXT: Record<NodeType, string> = {
  QUE: "The unknown a body of work addresses. A question can have many claims answering it.",
  CLM: "A generalization across evidence, in the present tense. It links to the evidence for it and, where there is any, against it.",
  EVD: "One observation from one paper, in the past tense, tied to a verbatim quote and a page number.",
  CVT: "A limit on one piece of evidence, stated by the authors or inferred by a reviewer.",
  SRC: "A paper. Every evidence page comes from exactly one source, and the source page appraises the paper.",
};

export function TypeDefinitions() {
  return (
    <details className="group mt-6">
      <summary className="inline-flex cursor-pointer items-center gap-1 text-[15px] text-forest hover:underline">
        <ChevronDown className="h-4 w-4 -rotate-90 transition-transform group-open:rotate-0" aria-hidden />
        What each kind of page means
      </summary>
      <dl className="mt-4 grid max-w-4xl gap-x-10 gap-y-4 sm:grid-cols-2">
        {NODE_TYPE_ORDER.map((t) => (
          <div key={t}>
            <dt>
              <NodeTypeBadge type={t} />
            </dt>
            <dd className="mt-1.5 max-w-[34em] text-[15px] leading-relaxed text-ink/90">{TYPE_TEXT[t]}</dd>
          </div>
        ))}
      </dl>
    </details>
  );
}

/** Numbered marker on the miniature: hover or focus shows its note in a card. */
function Marker({ n, note, className = "" }: { n: number; note: React.ReactNode; className?: string }) {
  return (
    <span className={`group absolute z-10 ${className}`}>
      <button
        type="button"
        aria-describedby={`about-note-${n}`}
        className="flex h-6 w-6 cursor-help items-center justify-center rounded-full bg-forest text-[12px] font-semibold text-paper ring-2 ring-paper transition-transform hover:scale-110 focus-visible:scale-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest"
      >
        {n}
      </button>
      <span
        id={`about-note-${n}`}
        role="tooltip"
        className="pointer-events-none invisible absolute left-1/2 top-8 z-20 w-64 -translate-x-1/2 rounded-lg border border-border bg-card px-3 py-2 text-left text-[13px] font-normal leading-snug text-ink opacity-0 shadow-md transition-opacity group-focus-within:visible group-focus-within:opacity-100 group-hover:visible group-hover:opacity-100"
      >
        {note}
      </span>
    </span>
  );
}

/**
 * "How to read a page": a drawn miniature of a real evidence page (text from
 * the data), with numbered markers and the notes beside it.
 */
export function AnnotatedPage({ ex }: { ex: AboutData["example"] }) {
  const ev = ex.evidence;
  const notes: React.ReactNode[] = [
    <>Evidence pages start as Initial AI draft until a person reviews them.</>,
    <>
      Show Quality Signals <Kbd>Q</Kbd> rates the paper, not the single finding.
    </>,
    <>The tabs switch between the revised quote, the original quote, and a screenshot of the page in the paper.</>,
    <>Linked pages open in the right sidebar.</>,
  ];
  return (
    <div className="grid items-start gap-10 lg:grid-cols-[minmax(0,1.35fr)_minmax(0,1fr)]">
      {/* The miniature: outline only, no fill, so it reads as a drawing of a page. */}
      <figure className="relative" aria-label={`Drawing of the page for evidence ${ev.id}`}>
        <div className="rounded-lg border border-border">
          <div className="flex items-center gap-1.5 border-b border-border px-3 py-2" aria-hidden>
            <span className="h-2 w-2 rounded-full bg-border" />
            <span className="h-2 w-2 rounded-full bg-border" />
            <span className="h-2 w-2 rounded-full bg-border" />
            <span className="mono ml-2 truncate text-[12px] text-muted-ink">/nodes/{ev.id}</span>
          </div>
          <div className="grid gap-5 p-4 sm:grid-cols-[minmax(0,1fr)_9.5rem] sm:p-5">
            <div className="min-w-0">
              <div className="relative flex flex-wrap items-center gap-2">
                <Marker n={1} note={notes[0]} className="-left-3 -top-3 sm:-left-4" />
                <NodeTypeBadge type="EVD" id={ev.id} />
                <span className="rounded-full border border-border px-2 py-0.5 text-xs font-semibold text-muted-ink">Initial AI draft</span>
              </div>
              <p className="mt-2 font-heading text-[19px] font-semibold leading-snug">{ev.title}</p>
              <div className="relative mt-2 inline-flex items-center gap-1.5 rounded-full border border-border py-0.5 pl-2.5 pr-1 text-[12px]">
                <Marker n={2} note={notes[1]} className="-right-8 -top-2" />
                Show Quality Signals <Kbd className="!px-1 !py-0">Q</Kbd>
              </div>
              <div className="relative mt-4 flex flex-wrap gap-1 text-[12px] text-muted-ink">
                <Marker n={3} note={notes[2]} className="-left-3 -top-3 sm:-left-4" />
                <span className="rounded-full border border-border px-2 py-0.5 font-medium text-ink">Revised Quote</span>
                <span className="px-2 py-0.5">Original Quote</span>
                <span className="px-2 py-0.5">Original Screenshot</span>
              </div>
              <p className="mt-2 line-clamp-3 text-[13px] leading-relaxed text-ink/85">{ev.finding}</p>
            </div>
            <div className="relative border-t border-border pt-3 sm:border-l sm:border-t-0 sm:pl-4 sm:pt-0">
              <Marker n={4} note={notes[3]} className="-top-3 right-0 sm:-left-3 sm:right-auto" />
              <p className="font-heading text-[13px] font-semibold">Linked nodes</p>
              <ul className="mt-2 space-y-1.5" aria-hidden>
                {(["CLM", "CVT", "SRC"] as NodeType[]).map((t) => (
                  <li key={t} className="flex items-center gap-1 text-[12px]">
                    <TypeIcon type={t} size={12} />
                    {NODE_TYPE_PLURAL[t]}
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>
        <figcaption className="mt-2 text-[13px] text-muted-ink">
          Drawn from the page for evidence{" "}
          <Link href={`/nodes/${ev.id}`} className="mono text-forest underline underline-offset-2">
            {ev.id}
          </Link>
        </figcaption>
      </figure>
      <ol className="space-y-4 text-[15px] leading-relaxed">
        {notes.map((note, i) => (
          <li key={i} className="flex gap-3">
            <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full border border-forest text-[12px] font-semibold text-forest">
              {i + 1}
            </span>
            <span>{note}</span>
          </li>
        ))}
      </ol>
    </div>
  );
}

const LINK = "text-forest underline underline-offset-2";

/** Where to go next: the graph, the node lists, review status and contributing. */
export function NextLinks({ className = "" }: { className?: string }) {
  return (
    <nav aria-label="Where to go next" className={`${className} flex flex-wrap items-center gap-x-6 gap-y-3 text-[15px]`}>
      {/* No prefetch: /graph loads the whole graph (about 4 MB). */}
      <Link href="/graph" prefetch={false} className="rounded-md bg-forest px-4 py-2 font-medium text-paper hover:opacity-90">
        Explore the graph
      </Link>
      <Link href="/nodes" className={LINK}>
        Browse all nodes
      </Link>
      <Link href="/review" className={LINK}>
        Review status
      </Link>
      <Link href="/contribute" className={LINK}>
        Contribute
      </Link>
    </nav>
  );
}

export function MethodsAndTools() {
  return (
    <details className="border-t border-border pt-5">
      <summary className="cursor-pointer type-h3 font-semibold">Methods and tools</summary>
      <div className="mt-3 max-w-[36em] space-y-3 text-[15px] leading-relaxed text-ink/90 [&_a]:text-forest [&_a]:underline [&_a]:underline-offset-2">
        <p>
          Pages are extracted and synthesized with Claude Code. The method is adapted from the{" "}
          <a href="https://github.com/oasisresearchlab/language-and-health-open-synthesis/blob/review-app-prototype/discourse-extraction/node-spec.md" target="_blank" rel="noopener noreferrer">
            discourse-extraction spec
          </a>{" "}
          of the OASIS Research Lab. The live review layer for accuracy checks uses Supabase, and you must sign in to use
          it.
        </p>
        <p>
          <i>AI writing check</i> (since August 2026). Run with{" "}
          <a href="https://www.pangram.com" target="_blank" rel="noopener noreferrer">
            Pangram
          </a>{" "}
          (model v3.3.2) on the full PDF text of selected sources, with the reference list removed. Show Quality Signals on
          each checked source page gives its result and a link to the dashboard.
        </p>
        <p>
          <i>Code quality</i> (since August 2026). Run with{" "}
          <a href="https://github.com/fair-software/howfairis" target="_blank" rel="noopener noreferrer">
            howfairis
          </a>{" "}
          (fair-software.eu criteria) on each source’s released GitHub or GitLab repository, where one exists.
        </p>
        <p>
          <i>Data quality</i> (since August 2026). Run with{" "}
          <a href="https://fair-checker.france-bioinformatique.fr" target="_blank" rel="noopener noreferrer">
            FAIR-Checker
          </a>{" "}
          (12 semantic-web FAIR metrics) on each source’s released dataset, where one exists. FAIR-Checker cannot see
          repository files on GitHub or GitLab, so datasets hosted there get 2 extra points for a license file. Show
          Quality Signals on each source page gives the exact score and method.
        </p>
      </div>
    </details>
  );
}
