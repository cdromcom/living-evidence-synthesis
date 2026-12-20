import ContributeForm from "@/components/ContributeForm";

export const metadata = {
  title: "Contribute | Living Evidence Synthesis",
  description:
    "Draft a new node and open a pull request on GitHub, or review existing nodes.",
};

const STEPS = [
  {
    title: "Extract",
    body: (
      <>
        Read the source paper and draft the node following the{" "}
        <a
          href="https://github.com/oasisresearchlab/language-and-health-open-synthesis/blob/review-app-prototype/discourse-extraction/node-spec.md"
          target="_blank"
          rel="noreferrer"
          className="link-quiet"
        >
          discourse-extraction node spec
        </a>
        : Evidence must be grounded in a verbatim quote plus a locator (page
        number); Claims must generalize across evidence rather than restate a
        single source, in the present tense, with correct support/oppose
        polarity; Caveats attach to a specific Evidence node, not a Claim.
      </>
    ),
  },
  {
    title: "File it correctly",
    body: (
      <>
        Each node type lives in its own folder under <code>vault/sysrev/dgraph/</code>{" "}
        (<code>questions/</code>, <code>claims/</code>, <code>evidence/</code>,{" "}
        <code>caveats/</code>, <code>source/</code>) with a{" "}
        <code>PREFIX - Title.md</code> filename and YAML frontmatter including{" "}
        <code>NodeFormality: draft</code> to mark it as an unreviewed AI
        proposal.
      </>
    ),
  },
  {
    title: "Link it",
    body: (
      <>
        Wire the node into the graph with Obsidian <code>[[wikilinks]]</code>{" "}
        in the appropriate section (e.g. a Claim’s “Supporting
        Evidence” heading, an Evidence node’s “Caveats”
        heading). This is what this site’s build step parses into typed
        edges.
      </>
    ),
  },
  {
    title: "Human review",
    body: (
      <>
        A human curator checks the draft against the source and, once
        satisfied, promotes <code>NodeFormality</code> to{" "}
        <code>ReadyForInternal</code>. This propose-then-commit step is
        required; nothing is treated as reviewed until a human has made that
        call. (For accuracy checks on already-published nodes, use the live{" "}
        <a href="/review" className="link-quiet">
          review
        </a>{" "}
        layer instead. Sign in and leave a verdict on any node’s page.)
      </>
    ),
  },
  {
    title: "Rebuild",
    body: (
      <>
        Re-run this site’s parser (
        <code>node scripts/build-graph.mjs</code>) against the updated vault
        to regenerate the graph data and pick up the new node and its edges.
      </>
    ),
  },
];

export default function ContributePage() {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-3xl px-4 py-12 sm:px-6 sm:py-16">
      <header className="space-y-4">
        <h1 className="type-title text-balance font-heading font-semibold tracking-tight">
          Add a node to the graph
        </h1>
        <p className="max-w-[36em] text-muted-ink">
          Adding a node uses your GitHub account, because it ends in a pull
          request: sign in with GitHub in the box below, draft the node, and
          we’ll fork this repo into your account and commit your draft on a
          branch. You review and open the pull request yourself; nothing is
          published without that final click. (Reviewing existing nodes uses
          the emailed sign-in code instead, from any node page.)
        </p>
      </header>

      <div className="mt-10">
        <ContributeForm />
      </div>

      <hr className="my-10 border-border" />

      <ol className="space-y-6">
        {STEPS.map((step, i) => (
          <li key={step.title} className="flex gap-4">
            <span className="mono flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-accent-wash text-xs font-semibold text-forest">
              {i + 1}
            </span>
            <div>
              <h2 className="type-h3 font-semibold text-ink">{step.title}</h2>
              <p className="mt-1 max-w-[36em] text-sm text-muted-ink">
                {step.body}
              </p>
            </div>
          </li>
        ))}
      </ol>

      <hr className="my-10 border-border" />

      <p className="max-w-[36em] text-sm text-muted-ink">
        For the full spec (verbatim-grounding rules, the methods-context
        What/How/Who facets required on every Evidence node, and the
        review-verdict vocabulary), see the{" "}
        <a
          href="https://github.com/oasisresearchlab/language-and-health-open-synthesis/tree/review-app-prototype"
          target="_blank"
          rel="noreferrer"
          className="link-quiet"
        >
          oasisresearchlab/language-and-health-open-synthesis
        </a>{" "}
        repository, branch <code>review-app-prototype</code>.
      </p>
    </main>
  );
}
