import Link from "next/link";
import { NODE_TYPE_ORDER, getCounts, type NodeType } from "@/lib/data";
import { ArrowRight, Bot, Camera, Cpu, FileText, GitPullRequest, Keyboard, ListChecks, Lock, PanelRight, ScanSearch, UserCheck } from "lucide-react";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import Kbd from "@/components/Kbd";

export const metadata = {
  title: "About — LIVES",
  description:
    "What LIVES is, how the discourse graph is built from papers, who checks it, and how to read a page.",
};

const TYPE_DESCRIPTIONS: Record<string, { name: string; text: string }> = {
  QUE: {
    name: "Question",
    text: "The unknown a body of work addresses. A question can have many claims answering it, some competing and some complementary.",
  },
  CLM: {
    name: "Claim",
    text: "A generalization across evidence, written in the present tense, that goes beyond any one paper. It links to the evidence that supports it and, where there is any, the evidence that argues against it.",
  },
  EVD: {
    name: "Evidence",
    text: "One observation from one paper, written in the past tense and tied to a verbatim quote and a page number. It is the smallest unit in the graph.",
  },
  CVT: {
    name: "Caveat",
    text: "A limit on one piece of evidence. Either the authors state it themselves or a reviewer infers it.",
  },
  SRC: {
    name: "Source",
    text: "A paper. Every evidence node comes from exactly one source, and the source page summarizes the paper and appraises its quality.",
  },
};

const FLOW = [
  { Icon: FileText, label: "A paper" },
  { Icon: Bot, label: "AI models extract findings" },
  { Icon: ScanSearch, label: "Other models check them" },
  { Icon: UserCheck, label: "A person reviews" },
];

const CHAIN: ({ type: NodeType } | { edge: string })[] = [
  { type: "CVT" },
  { edge: "qualifies" },
  { type: "EVD" },
  { edge: "supports or refutes" },
  { type: "CLM" },
  { edge: "answers" },
  { type: "QUE" },
];

const READ = [
  { Icon: Camera, text: "Every finding has a quote, a page number and a screenshot from the paper" },
  { Icon: ListChecks, text: "Show Quality Signals rates the paper, not the single finding" },
  { Icon: PanelRight, text: "Details, screenshots and linked pages open in the right sidebar" },
];

function KindNode({ type, count }: { type: NodeType; count: number }) {
  return (
    <Link href={`/nodes?type=${type}`} className="flex flex-col items-center gap-1 rounded-md px-2 py-1 hover:bg-muted-surface">
      <NodeTypeBadge type={type} plural />
      <span className="font-heading text-xl font-semibold tabular-nums">{count}</span>
    </Link>
  );
}

function Edge({ label }: { label: string }) {
  return (
    <span className="flex flex-col items-center px-2 text-xs text-muted-ink">
      {label}
      <span className="flex w-full items-center">
        <span className="h-px flex-1 bg-border" />
        <ArrowRight className="-ml-1 h-3.5 w-3.5" aria-hidden />
      </span>
    </span>
  );
}

export default function AboutPage() {
  const counts = getCounts();
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-5xl px-4 py-12 sm:px-6">
      <header className="max-w-3xl">
        <h1 className="text-4xl font-semibold leading-[1.1] tracking-[-0.025em] sm:text-5xl">
          A living synthesis of how well AI models can evaluate scholarly work
        </h1>
        <p className="mt-5 max-w-[36em] text-lg leading-relaxed text-ink/85">
          LIVES (Living Evidence Synthesis) publishes what benchmarks show about AI models evaluating scholarly work
          as a discourse graph, where every question, claim, piece of evidence, caveat and source has its own page.
        </p>
      </header>

      <section className="mt-14" aria-labelledby="how-heading">
        <h2 id="how-heading" className="type-h2 font-semibold">
          How a paper becomes pages
        </h2>
        <ol className="mt-6 flex flex-col gap-3 sm:flex-row sm:items-start sm:gap-0">
          {FLOW.map(({ Icon, label }, i) => (
            <li key={label} className="flex items-center gap-3 sm:flex-1 sm:flex-col sm:gap-2 sm:text-center">
              <div className="flex w-full items-center gap-3 sm:gap-0">
                <span className="hidden h-px flex-1 bg-border sm:block" style={{ visibility: i === 0 ? "hidden" : "visible" }} />
                <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-border text-forest">
                  <Icon className="h-5 w-5" aria-hidden />
                </span>
                <span className="hidden h-px flex-1 bg-border sm:block" style={{ visibility: i === FLOW.length - 1 ? "hidden" : "visible" }} />
                <span className="text-[15px] sm:hidden">{label}</span>
              </div>
              <span className="hidden text-[15px] sm:block">{label}</span>
            </li>
          ))}
        </ol>
        <p className="mt-6 flex flex-wrap items-center gap-2 text-sm text-muted-ink">
          Each page starts as
          <span className="rounded-full border border-border px-2.5 py-0.5 font-medium text-ink">Initial AI draft</span>
          <ArrowRight className="h-4 w-4" aria-label="then" />
          <span className="rounded-full border border-border px-2.5 py-0.5 font-medium text-ink">Reviewed</span>
          <Link href="/review" className="ml-1 text-forest underline underline-offset-2">
            Review status
          </Link>
        </p>
      </section>

      <section className="mt-14" aria-labelledby="types-heading">
        <h2 id="types-heading" className="type-h2 font-semibold">
          The five kinds of page
        </h2>
        {/* The graph's structure, drawn: caveats qualify evidence, evidence supports or refutes claims, claims answer questions; evidence comes from a source. */}
        <div className="mt-6 overflow-x-auto">
          <div className="grid min-w-[40rem] grid-cols-[auto_1fr_auto_1fr_auto_1fr_auto] items-center gap-y-3">
            {CHAIN.map((step, i) =>
              "type" in step ? (
                <KindNode key={step.type} type={step.type} count={counts[step.type]} />
              ) : (
                <Edge key={i} label={step.edge} />
              )
            )}
            <span className="col-start-3 flex justify-center">
              <span className="h-6 w-px bg-border" />
            </span>
            <span className="col-start-3 -mt-3 text-center text-xs text-muted-ink">comes from</span>
            <span className="col-start-3 -mt-1 flex justify-center">
              <KindNode type="SRC" count={counts.SRC} />
            </span>
          </div>
        </div>
        <details className="group mt-5">
          <summary className="cursor-pointer text-sm text-forest hover:underline">What each kind means</summary>
          <dl className="mt-3 divide-y divide-border border-y border-border">
            {NODE_TYPE_ORDER.map((t) => (
              <div key={t} className="grid gap-2 py-3 sm:grid-cols-[8rem_1fr] sm:gap-6">
                <dt className="flex items-center">
                  <NodeTypeBadge type={t} />
                </dt>
                <dd className="max-w-[36em] text-sm text-ink/90">{TYPE_DESCRIPTIONS[t].text}</dd>
              </div>
            ))}
          </dl>
        </details>
      </section>

      <section className="mt-14 grid gap-10 lg:grid-cols-2" aria-labelledby="read-heading">
        <div>
          <h2 id="read-heading" className="type-h2 font-semibold">
            How to read a page
          </h2>
          <ul className="mt-4 space-y-3 text-[15px]">
            {READ.map(({ Icon, text }) => (
              <li key={text} className="flex items-start gap-3">
                <Icon className="mt-0.5 h-5 w-5 shrink-0 text-muted-ink" aria-hidden />
                <span>{text}</span>
              </li>
            ))}
            <li className="flex items-start gap-3">
              <Keyboard className="mt-0.5 h-5 w-5 shrink-0 text-muted-ink" aria-hidden />
              <span>
                <Kbd>?</Kbd> shows shortcuts, <Kbd>⌘K</Kbd> searches
              </span>
            </li>
          </ul>
        </div>
        <div>
          <h2 className="type-h2 font-semibold">What this site does not do</h2>
          <ul className="mt-4 space-y-3 text-[15px]">
            <li className="flex items-start gap-3">
              <Lock className="mt-0.5 h-5 w-5 shrink-0 text-muted-ink" aria-hidden />
              <span>No editing here: it is a read-only copy of the research vault</span>
            </li>
            <li className="flex items-start gap-3">
              <GitPullRequest className="mt-0.5 h-5 w-5 shrink-0 text-muted-ink" aria-hidden />
              <span>
                <Link href="/contribute" className="text-forest underline underline-offset-2">
                  Contribute
                </Link>{" "}
                opens a pull request for a curator to review
              </span>
            </li>
            <li className="flex items-start gap-3">
              <Cpu className="mt-0.5 h-5 w-5 shrink-0 text-muted-ink" aria-hidden />
              <span>No AI calls on the site: drafting happens offline</span>
            </li>
          </ul>
        </div>
      </section>

      <details className="mt-16 border-t border-border pt-5">
        <summary className="cursor-pointer type-h3 font-semibold">Methods and tools</summary>
        <div className="mt-3 max-w-[36em] space-y-3 text-sm text-ink/90 [&_a]:text-forest [&_a]:underline [&_a]:underline-offset-2">
          <p>
            Pages are extracted and synthesized with Claude Code. The method is adapted from the{" "}
            <a href="https://github.com/oasisresearchlab/language-and-health-open-synthesis/blob/review-app-prototype/discourse-extraction/node-spec.md" target="_blank" rel="noopener noreferrer">
              discourse-extraction spec
            </a>{" "}
            of the OASIS Research Lab. The live review layer for accuracy checks uses Supabase, and you must sign in to
            use it.
          </p>
          <p>
            <i>AI writing check</i> (since August 2026). Run with{" "}
            <a href="https://www.pangram.com" target="_blank" rel="noopener noreferrer">
              Pangram
            </a>{" "}
            (model v3.3.2) on the full PDF text of selected sources, with the reference list removed. Show Quality
            Signals on each checked source page gives its result and a link to the dashboard.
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
    </main>
  );
}
