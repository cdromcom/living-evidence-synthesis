[Overview](../README.md) | [Architecture](architecture.md) | [Getting started](getting-started.md) | **Rendering and prompts** | [Review and build](review-and-build.md) | [Source pages](source-pages.md)

---

# Rendering and prompts

## How a node body is rendered

`lib/markdown.ts` turns each node's markdown into the page you see. Beyond
callouts and mermaid, it does seven things worth knowing about:

- **Figure and table crops.** Obsidian `![[crop.png]]` embeds become real
  images pointing at `/vault-img/`, each in a collapsed `<details>` captioned
  from the filename's own `<citekey>-<what>-p<page>` convention ("Evidence
  excerpt · p. 3"). Collapsed because an EVD embeds three or four full-width
  screenshots and inline they push the prose that cites them off screen. An
  embed whose file was never committed renders as a named placeholder rather
  than a broken image.
- **Maths.** `$…$` and `$$…$$` render through KaTeX at build time; no maths
  runtime ships to the browser. The delimiter rule requires no whitespace
  immediately inside the `$`, which is what separates real LaTeX from the
  corpus's many dollar amounts (`$0.038 per paper versus o3 at $0.321`).
- **Field lists.** Runs of `**Label:**` (EVD Methods Context) or `**Label.**`
  (SRC structured abstracts) become a description list with the labels
  aligned, instead of a stack of paragraphs that reads as one block.
- **Long quotes.** Verbatim quotes inside Methods Context run to a median of
  ~336 characters, several per subsection, so past 200 characters they
  collapse to their opening words plus citation. Quotes in Description stay
  visible — there, the quote *is* the evidence.
- **Table captions.** An italic line directly above a table becomes its
  `<caption>`, so a table lifted from a paper says whose it is. Do not use
  this on the Quality-appraisal or TRIPOD tables: those are ours.
- **Interactive mermaid diagrams.** After a diagram renders (client-side
  only, since mermaid needs a browser — `components/NodeArticle.tsx`), it's
  wrapped in a toolbar with a "Fit to view" toggle (scales a diagram wider
  than the article column down to fit) and a "Full screen" toggle, also
  triggered by clicking the diagram itself, which defaults to Fit to view on
  entry. Mermaid's own light-page background is stripped from the rendered
  SVG so the diagram matches the site's theme instead of showing through as
  a mismatched rectangle.
- **Nested evidence on Questions.** A Question's supporting Claims keep their
  evidence folded behind a count — QUE-001 has 8 claims and 32 evidence
  nodes, and the claims are the answer.


## Prompt tactics (`/prompts`)

A cross-corpus view of *how* each source paper prompted its model, coded across
eleven dimensions: shot count (and whether it was varied), whether input or
output type was iterated, role-playing, detailed procedure, repeated runs, and
three properties of the run itself — disclosed temperature, reasoning/thinking
model, retrieval augmentation. Each row expands to the prompt the paper reports
verbatim, its TRIPOD locator, and a link to the Source node.

The coding lives in `lib/promptTactics.ts` as committed data, not derived from
frontmatter: it is a curator judgement per paper, read off TRIPOD-LLM items 9a,
6c and 6d plus the Methods section. If a source's prompt description changes,
that file has to be updated by hand alongside it — there is no build step that
would notice the drift.

Two findings the page is built around: only three of the 27 sources vary shot
count as an experimental condition, and the 27 produce 23 distinct combinations
of tactics, so there is no shared methodology to speak of.

The prompts themselves are available wherever the question comes up, not only on
that page. `components/PromptDetail.tsx` renders every prompt fragment a paper
reports — 76 across the corpus, one entry per TRIPOD-LLM row (9a prompt design,
6d output instruction, 9b prompt development, and 6c only where that row quotes
prompt text rather than sampling parameters) — behind one collapsed disclosure,
plus (Woelfle only, so far) the full system/user prompt Box 1 prints verbatim on
p.6, above the TRIPOD excerpts as the more readable record. It appears on
Evidence pages showing the parent paper's prompts, since "what did they
actually type at the model" is the same question a reader has when weighing a
finding — inline in Methods Context right after the Procedure entry it belongs
beside, not stacked above the abstract. The fragments were already on the page,
spread across four rows of a TRIPOD table that is itself collapsed: recoverable,
but not findable.

On a Source page the same disclosure is inline too, as its own "Prompt" entry
in the Methods field list, placed directly before "At a glance" — next to the
flowchart's own "Prompt template" step, rather than at the top of the page.
(Every source in the corpus currently has an "At a glance" diagram; one
without it falls back to the top-of-page placement, rendered by the same
`<PromptDetail>` used on Evidence pages.) Node bodies are injected via
`dangerouslySetInnerHTML`, so neither inline placement can host a React
component directly — `lib/promptBlock.ts` renders the identical markup as a
server-side HTML string, reading the same `lib/promptTactics.ts` data as
`PromptDetail.tsx` so the two can differ in placement but never in content.
The nesting itself (finding the right spot in the field list and, for
Sources, folding the diagram into its own "At a glance" entry so the two line
up on the same left edge) is `lib/markdown.ts`'s `insertAfterProcedure`,
`insertBeforeAtAGlance`, and `nestAtAGlanceDiagram`.
