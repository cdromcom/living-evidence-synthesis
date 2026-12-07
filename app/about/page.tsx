import type { ReactNode } from "react";
import Link from "next/link";
import { NODE_TYPE_ORDER, getCounts } from "@/lib/data";
import NodeTypeBadge from "@/components/NodeTypeBadge";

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

const STEPS = [
  {
    title: "Papers are read by AI models",
    text: "Models extract what each paper asked, did and found, with a quote and page for every finding.",
  },
  {
    title: "Other models check the extraction",
    text: "Separate models verify each finding against the paper and score the paper's reporting and validity.",
  },
  {
    title: "A person reviews it",
    text: "A human reviewer compares the pages with the paper before anything counts as reviewed.",
  },
];

const CREDITS: { signal: string; text: ReactNode }[] = [
  {
    signal: "AI writing check",
    text: (
      <>
        <a href="https://www.pangram.com" target="_blank" rel="noopener noreferrer">
          Pangram
        </a>{" "}
        (model v3.3.2), run on the full text of selected papers with the reference list removed. Each source page
        reports its own result.
      </>
    ),
  },
  {
    signal: "Code quality",
    text: (
      <>
        <a href="https://github.com/fair-software/howfairis" target="_blank" rel="noopener noreferrer">
          howfairis
        </a>{" "}
        (fair-software.eu criteria), run on a paper’s released code repository where one exists.
      </>
    ),
  },
  {
    signal: "Data quality",
    text: (
      <>
        <a href="https://fair-checker.france-bioinformatique.fr" target="_blank" rel="noopener noreferrer">
          FAIR-Checker
        </a>{" "}
        (12 semantic-web FAIR metrics), run on a paper’s released dataset where one exists. Datasets on GitHub or
        GitLab get 2 extra points for a license file, because FAIR-Checker cannot see repository files there.
      </>
    ),
  },
];

export default function AboutPage() {
  const counts = getCounts();
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-5xl px-4 py-12 sm:px-6">
      <header className="max-w-3xl">
        <p className="text-sm font-medium text-forest">About LIVES</p>
        <h1 className="mt-2 text-4xl font-semibold leading-[1.1] tracking-[-0.025em] sm:text-5xl">
          A living synthesis of how well AI models can evaluate scholarly work
        </h1>
        <p className="mt-5 max-w-[62ch] text-lg leading-relaxed text-ink/85">
          LIVES (Living Evidence Synthesis) asks how accurately, quickly and cost-effectively AI models evaluate
          scholarly work in benchmarks. The answer is published as a discourse graph: every question, claim, piece of
          evidence, caveat and source paper has its own page that you can cite and link to.
        </p>
        <p className="mt-4 max-w-[62ch] rounded-md border-l-4 border-forest bg-secondary-surface px-4 py-3 text-sm">
          <strong>Status: test, not validated.</strong> AI models wrote these pages and a person has not yet read all
          of them. Check a finding against its quote and page number before you rely on it.
        </p>
      </header>

      <section className="mt-14" aria-labelledby="how-heading">
        <h2 id="how-heading" className="text-2xl font-semibold">
          How a paper becomes pages
        </h2>
        <ol className="mt-5 grid gap-6 sm:grid-cols-3">
          {STEPS.map((s, i) => (
            <li key={s.title} className="border-t-2 border-forest pt-3">
              <p className="font-heading text-3xl font-semibold leading-none text-forest">{i + 1}</p>
              <h3 className="mt-2 text-lg font-semibold">{s.title}</h3>
              <p className="mt-1 text-sm text-muted-ink">{s.text}</p>
            </li>
          ))}
        </ol>
        <p className="mt-5 max-w-[68ch] text-sm text-muted-ink">
          The AI proposes and a person decides. Each node carries a status: <strong>Initial AI draft</strong> until a
          reviewer checks it, then <strong>Reviewed</strong>. The{" "}
          <Link href="/review" className="text-forest underline underline-offset-2">
            review page
          </Link>{" "}
          shows the current counts and how reviewers mark a field as correct, edited, wrong or missing.
        </p>
      </section>

      <section className="mt-14" aria-labelledby="types-heading">
        <h2 id="types-heading" className="text-2xl font-semibold">
          The five kinds of page
        </h2>
        <p className="mt-1 max-w-[68ch] text-muted-ink">
          Evidence supports or refutes claims, claims answer questions, and caveats qualify evidence. Every page
          comes from one of the first four kinds or from a source paper.
        </p>
        <dl className="mt-6 divide-y divide-border border-y border-border">
          {NODE_TYPE_ORDER.map((t) => (
            <div key={t} className="grid gap-2 py-4 sm:grid-cols-[11rem_1fr_5rem] sm:gap-6">
              <dt className="flex items-center gap-2">
                <NodeTypeBadge type={t} />
                <span className="font-medium">{TYPE_DESCRIPTIONS[t].name}</span>
              </dt>
              <dd className="max-w-[62ch] text-sm text-ink/90">{TYPE_DESCRIPTIONS[t].text}</dd>
              <dd className="text-sm sm:text-right">
                <Link href={`/nodes?type=${t}`} className="text-forest underline underline-offset-2">
                  {counts[t]} pages
                </Link>
              </dd>
            </div>
          ))}
        </dl>
      </section>

      <section className="mt-14 grid gap-10 lg:grid-cols-2" aria-labelledby="read-heading">
        <div>
          <h2 id="read-heading" className="text-2xl font-semibold">
            How to read a page
          </h2>
          <ul className="mt-4 space-y-3 text-sm text-ink/90">
            <li>
              <strong>Quote and page.</strong> Each piece of evidence shows a screenshot of the quote with its page
              number in the paper.
            </li>
            <li>
              <strong>Quality signals.</strong> Source and evidence pages show checks on the paper’s reporting,
              openness and validity. A signal describes the paper, not the finding, so every finding from one paper
              shares it.
            </li>
            <li>
              <strong>Links.</strong> Links come from the wikilinks in each page, for example evidence linked to the
              claim it supports. The{" "}
              <Link href="/graph" className="text-forest underline underline-offset-2">
                graph view
              </Link>{" "}
              draws all of them.
            </li>
          </ul>
        </div>
        <div>
          <h2 className="text-2xl font-semibold">What this site does not do</h2>
          <ul className="mt-4 space-y-3 text-sm text-ink/90">
            <li>It is a read-only copy of the research vault. Nothing is edited here.</li>
            <li>
              The{" "}
              <Link href="/contribute" className="text-forest underline underline-offset-2">
                Contribute
              </Link>{" "}
              page signs you in with GitHub and opens a pull request. A curator still has to review it.
            </li>
            <li>It makes no AI model calls of its own. Drafting happens offline, before a page reaches the site.</li>
          </ul>
        </div>
      </section>

      <footer className="mt-16 border-t border-border pt-5" aria-labelledby="notes-heading">
        <h2 id="notes-heading" className="text-base font-semibold">
          Notes
        </h2>
        <div className="mt-3 max-w-[68ch] space-y-3 text-sm leading-[1.45] text-ink/90 [&_a]:text-forest [&_a]:underline [&_a]:underline-offset-2">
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
            (model v3.3.2) on the full PDF text of selected sources, with the reference list removed. The Quality
            appraisal table on each checked source page gives its result and a link to the dashboard.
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
            repository files on GitHub or GitLab, so datasets hosted there get 2 extra points for a license file. The
            Quality appraisal table on each source page gives the exact score and method.
          </p>
        </div>
      </footer>
    </main>
  );
}
