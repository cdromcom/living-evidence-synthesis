[Overview](../README.md) | [Architecture](architecture.md) | [Getting started](getting-started.md) | **Rendering and prompts** | [Review and build](review-and-build.md) | [Source pages](source-pages.md)

---

# Rendering and prompts

## How a node body is rendered

`renderMarkdown` in `lib/markdown.ts` turns each node's markdown into the
article HTML of its page, then sanitises it. The second argument is the node
type (QUE, CLM, EVD, CVT, or SRC); the pipeline page passes `"open"`, which
keeps every section open and skips the node-page steps below. The vault files
are never changed: every step works on the rendered copy.

### Steps for every node type

- **Callouts.** Obsidian `> [!type] Title` blocks become boxes with a small
  icon per type. `[!type]-` and `[!type]+` become foldable `<details>`
  (closed and open). An unfoldable info or note callout whose title is a
  sentence of four or more words and whose body is plain text renders as a
  muted line under its heading (`section-note`), not as a box. A Source
  page's `[!success] Summary` box renders with a plain "Summary" label.
- **Figure and table crops.** Obsidian `![[crop.png]]` embeds become images
  under `/vault-img/`, each in a closed `<details>` captioned from the
  filename's `<citekey>-<what>-p<page>` convention ("Evidence excerpt · p. 3").
  An embed whose file was never committed renders as a named placeholder
  rather than a broken image.
- **Maths.** `$…$` and `$$…$$` render through KaTeX at build time; no maths
  runtime ships to the browser. The delimiter rule requires no whitespace
  immediately inside the `$`, which separates real LaTeX from the corpus's
  many dollar amounts (`$0.038 per paper versus o3 at $0.321`).
- **Field lists.** Runs of two or more `**Label:**` or `**Label.**`
  paragraphs become a description list with the labels aligned.
- **Long quotes.** In an EVD's Methods Context, a quote paragraph longer than
  200 characters folds to its opening words plus its citation. Quotes in the
  Evidence section stay visible.
- **Table captions.** An italic line directly above a table becomes its
  `<caption>`, so a table lifted from a paper says whose it is. Do not use
  this on the Quality appraisal or TRIPOD-LLM tables: those are ours.
- **Citations.** The vault writes a source citation as
  `<span class="cite" data-cite="Section 2.1, p. 2">1</span>` after the words
  it supports. It shows as a small raised number (never under 12 px:
  `font-size: max(12px, 0.7em)` in `app/globals.css`), and hovering it shows
  the `data-cite` text.
- **Status icons.** The emoji ratings in the appraisal and TRIPOD-LLM tables
  (🟢🟡🔴, ✅⚠️❌➖) become one family of single-colour icons where the shape
  carries the level. Inside the Quality appraisal table the fill tracks risk
  (empty ring for low risk, solid dot for high risk).
- **Row anchors.** Rows of the Quality appraisal table get `id="qa-<slug>"`
  and rows of the TRIPOD-LLM table get `id="tripod-<item>"`, so a quality
  signal or a link can point at one row.
- **Mermaid diagrams.** After a diagram renders (in the browser, in
  `components/NodeArticle.tsx`), it gets a toolbar with "Fit to view" and
  "Full screen"; clicking the diagram also opens full screen, which starts in
  Fit to view. Mermaid's own light background is removed so the diagram
  matches the theme.
- **AI use and Properties.** The `[!info]- AI use: ...` callout (or a
  `provenance-quiet` AI use block on SRC pages) and the Properties block are
  cut from the end of the body (`extractAboutBlocks`). The page shows them in
  the "About this node" line at the bottom (`components/AboutNode.tsx`):
  "AI draft" with the models, date, and check status, then Created, Updated,
  Properties, and References. AI draft, Properties, and References are
  buttons that open their content under the line.

### Sections and which start open

Every H2 becomes a collapsible section (`wrapAccordionSections`), except
`## Source`, which stays a plain link. On CLM, QUE, CVT, and SRC pages every
H3 is a whole section, so it is promoted to an H2 with its own chevron
(`promoteSectionH3s`); only EVD pages keep H3 subsections (What?, How?,
When?, Who? under Methods Context). On a CLM page, a "Claim" section that only
repeats the page title is dropped.

Which sections start open is set per node type in `OPEN_SECTIONS`; every
other section starts closed, and H3 subsections open with their section.

| Node type | Sections open on load |
| --- | --- |
| EVD | Evidence |
| CLM | Claim, Snippet: Quote(s) & Screenshots, Supporting Evidence, Refuting Evidence |
| QUE | Question, Supported By |
| CVT | Caveat, Supporting Quote, Applies To |
| SRC | none |

A link to a section or to a row inside a closed section (`#methods`,
`#qa-data-leakage`) opens every closed section around it and scrolls to it.

### EVD pages: three tabs

`evidenceSwitch` splits the Evidence section into three panels: the finding
in our words, the verbatim quote, and the grounding screenshot. In the
browser, `setupEvidenceSwitches` in `components/NodeArticle.tsx` turns them
into tabs named **Revised Quote**, **Original Quote**, and **Original
Screenshot**, with the first tab selected. A tab with nothing in it is left
out. Left and Right arrows (and Home and End) move between tabs.

### QUE pages: fewer subsections and three tabs

`simplifyQuestionMarkdown` runs on QUE pages before rendering. It drops the
"Overarching Question" subsection and the "Claims that support this question"
notes, puts the "Snippet: Quote(s) & Screenshots" quotes and screenshots up
into the Question section, and keeps only the node link in each Supported By
and Refuted By entry (plus "(refutes)" where an EVD refutes its CLM).
`questionSwitches` then makes the Question section three tabs, **Question**,
**Original Quote**, and **Original Screenshot**; each "Also asked in ..."
section gets Original Quote and Original Screenshot tabs.

The claims under Supported By keep their nested EVD lists unfolded.
`collapseNestedEvidence`, which folds each claim's evidence behind a count,
looks only for a `### Supporting Claims` heading, and no current QUE page has
one.

## The node page around the body

`app/nodes/[id]/page.tsx` builds the page; `components/NodeLayout.tsx` lays it
out in two columns on wide screens: the reading column and a right sidebar.
Running text keeps a 40 rem line length (`--measure`); tables and figures use
the full reading column.

- **Header.** The type chip with the node's ID, the curation status, and the
  title (on SRC pages the paper's APA title, not the citekey).
- **Toggle row.** "Show Citation" (key <kbd>C</kbd>) opens the APA citation
  with a copy button; it appears on SRC pages. "Show Quality Signals" (key
  <kbd>Q</kbd>) appears on SRC and EVD pages only, because a CLM, CVT, or QUE
  can span several papers. Each opens its panel on a full-width line under the
  row. On an EVD page the signals are those of its source paper.
- **Quality signals panel.** One row per signal, grouped under Transparency,
  Openness, Rigor (with its bands nested), and Integrity, each row with a
  colour dot and the rating in words (`components/QualitySignalsTable.tsx`).
  Hovering a signal name shows the whole scale (`components/ScaleTooltip.tsx`).
  Clicking a row opens it in the right sidebar.
- **Right sidebar.** Normally it lists "Review this node" (closed until
  clicked) and the **Linked nodes** box: one row per linked node type with a
  key cap (<kbd>1</kbd> Questions to <kbd>5</kbd> Sources), each opening to
  list its nodes with their relation ("Supports", "Qualifies"; "Mentions" is
  left out). A quality-signal row, a camera button, or a link to one of the
  appraisal tables replaces these with a panel:
  - for a signal row: its rating, a short description, the rater detail
    (`components/QualitySignalDetail.tsx`, where every justification and
    rater screenshot starts closed), the matching rows of the appraisal
    tables, and the full tables;
  - for a table link: the full tables, opened at the linked row;
  - for a camera button: the grounding screenshot with its caption, and Full
    screen, Copy, and Download buttons.

  The panel closes with its × button or <kbd>Esc</kbd>. Its width is changed
  by dragging its left edge (or with the arrow keys on that edge); a
  double-click resets it, and the width is saved in `localStorage`. It is at
  least 16 rem wide, widens to at least 30 rem for a screenshot, and always
  leaves the reading column 28 rem. Below the `lg` breakpoint it opens as a
  bottom sheet.
- **Appraisal tables in the sidebar.** The "Quality signals", "Quality
  appraisal", and "TRIPOD-LLM reporting" sections are cut out of SRC
  articles (`splitRailTables`) and shown only in the sidebar under "Full
  tables". An EVD page shows its source's three tables there, and its links to
  them (for example "the TRIPOD-LLM table of the source page") open the
  sidebar instead of leaving the page. Printing puts the three tables back at
  the end of the page.
- **Camera buttons.** Each foldable grounding-screenshot callout becomes a
  small round camera button at the end of the line it follows (a list item, a
  paragraph, or the last line of a quote box), or after its section's heading
  when it follows a table (`attachGroundingCameras`). The callout itself stays
  in the page, hidden.
- **Contents tab.** A small graph-shaped tab at the left edge of the window
  (`components/SourceToc.tsx`, wide screens only). Pointing at it or tabbing
  into it slides in "On this page", the list of sections plus "About this
  node"; it slides away when the pointer or focus leaves. It covers the
  margin, so the reading column does not shift.
- **Keys.** <kbd>1</kbd> to <kbd>5</kbd>, <kbd>Q</kbd>, and <kbd>C</kbd>
  (`components/NodePageShortcuts.tsx`); they are listed in the help panel's
  Shortcuts tab.

## Prompt tactics (`/prompts`)

A cross-corpus view of *how* each source paper prompted its model, coded across
eleven dimensions: shot count (and whether it was varied), whether input or
output type was iterated, role-playing, detailed procedure, repeated runs, and
three properties of the run itself: disclosed temperature, reasoning or
thinking model, and retrieval augmentation. Each row expands to the prompt the
paper reports verbatim, its TRIPOD-LLM locator, and a link to the SRC node.

The coding lives in `lib/promptTactics.ts` as committed data, not derived from
frontmatter: it is a curator judgement per paper, read off TRIPOD-LLM items 9a,
6c, and 6d plus the Methods section. If a source's prompt description changes,
that file has to be updated by hand alongside it; no build step would notice
the drift.

Two findings the page is built around: only three of the 27 coded sources vary
shot count as an experimental condition, and the 27 produce 23 distinct
combinations of tactics, so there is no shared methodology to speak of.

**Known gap.** The 27 coded sources are the earlier corpus. Of their `srcId`
values only SRC-003 (Bougie & Watanabe), SRC-013 (Sarol et al.), SRC-020
(Tyser et al.), and SRC-021 (Woelfle et al.) still exist in the graph, for the
same papers. The other 23 ids match no SRC node in the graph, so their links
on `/prompts` lead to missing pages, and the other 32 of the 36 current SRC
pages have no coding (some may be the same papers under new ids; this was not
checked).

The prompts also appear where the question comes up, not only on that page.
`components/PromptDetail.tsx` renders every prompt fragment a paper reports
(76 across the 27 coded sources, one entry per TRIPOD-LLM row: 9a prompt
design, 6d output instruction, 9b prompt development, and 6c only where that
row quotes prompt text rather than sampling parameters) behind one closed
disclosure, plus, for Woelfle et al. only, the full system and user prompt
that Box 1 prints verbatim on p. 6. Today this shows on the four SRC pages
above and on their EVD pages.

- **EVD pages** show their parent paper's prompts inside Methods Context,
  after the field list that has a Procedure entry, or at the end of Methods
  Context when there is none (`insertAfterProcedure`).
- **SRC pages** show their own prompts as a row with Type "Prompts" at the end
  of the Methods Tools table (`movePromptsIntoTools` in
  `components/NodeArticle.tsx`, which relocates the hidden `#src-prompts` block
  there after the page loads). With no Tools table the block goes at the end
  of Methods under a "Prompts" label. The older placement before an "At a
  glance" diagram (`insertBeforeAtAGlance`, `nestAtAGlanceDiagram`) is still
  in the code but no current SRC page has an "At a glance" entry.

Node bodies are injected via `dangerouslySetInnerHTML`, so the EVD placement
cannot host a React component: `lib/promptBlock.ts` renders the same markup as
a server-side HTML string, reading the same `lib/promptTactics.ts` data as
`PromptDetail.tsx`, so the two can differ in placement but never in content.
