[Overview](../README.md) | [Architecture](architecture.md) | [Getting started](getting-started.md) | [Rendering and prompts](rendering-and-prompts.md) | [Review and build](review-and-build.md) | **Source pages**

---

# Source page design (SRC nodes)

Each SRC node file (`vault/sysrev/dgraph/source/*.md`, 36 on 2026-12-13)
becomes one page at `/nodes/SRC-<n>`. This page describes it from top to
bottom. What every node page shares (the right sidebar, camera buttons, the
contents tab, the "About this node" line, and the keys) is described in
[Rendering and prompts](rendering-and-prompts.md).

## From top to bottom

1. **Header.** The Source type chip with the node ID, the curation status
   ("Test, not validated" on all 36 SRC pages today), and the paper's APA
   title as the page title. The vault files are named by citekey; the page shows `apaTitle`
   instead.
2. **Toggle row.** Two buttons with key caps:
   - **Show Citation** (<kbd>C</kbd>) opens the full APA 7 citation with a
     copy button (`components/SourceCitation.tsx`). Printing always shows it.
   - **Show Quality Signals** (<kbd>Q</kbd>) opens the quality signals panel
     on its own line under the row (`components/CollapsibleSignalBlock.tsx`,
     `components/TopBadges.tsx`, `components/QualitySignalsTable.tsx`). The
     panel is a nutrition-style table: one row per signal, grouped under
     Transparency, Openness, Rigor (with its bands, Validity, Design, and
     Analyses, nested under one heading), and Integrity, in two columns.
     Each row has a colour dot in its own column, so the dots line up, and
     the rating in words beside it; colour is never the only cue. Hovering a
     signal name shows the whole scale the rating comes from, with this
     paper's level marked (`components/ScaleTooltip.tsx`, scales in
     `lib/scales.ts`). Clicking a row opens it in the right sidebar with the
     raters' detail, where every justification starts closed
     (`components/QualitySignalDetail.tsx`), the matching rows of the
     appraisal tables, and the full tables. The signals are parsed from the
     `tags:` frontmatter (`rigor/*`, `top/*`, `appraisal/*`, `integrity/*`,
     and so on) by small getters in `lib/data-shared.ts`.
3. **Summary.** The `[!success] Summary` callout renders as a box with a
   plain "Summary" label: Question, Method, Results, Claims, and Caveats in
   one or two sentences each.
4. **Sections.** The H3 headings of the vault file (Questions, Methods,
   Evidence, Claims, Caveats) become top-level sections, each with its own
   chevron. On SRC pages every section starts closed (`OPEN_SECTIONS.SRC` is
   empty in `lib/markdown.ts`).
   - **Questions** lists the QUE nodes the paper asks.
   - **Methods** lists labelled fields (Design, Population (P), Index test
     (I), Reference test (R), Diagnosis of interest (D), Outcome (O),
     Timeframe (T), Procedure), each with sub-points that carry superscript
     citations, plus the sample-flow tables and the **Tools** table (Type and
     Tool columns). When the paper's prompts are coded in
     `lib/promptTactics.ts`, the Tools table ends with a row of Type
     "Prompts" whose cell is the "N prompts reported" disclosure
     (`movePromptsIntoTools` in `components/NodeArticle.tsx`; see
     [Rendering and prompts](rendering-and-prompts.md#prompt-tactics-prompts)
     for which four SRC pages have one today).
   - **Evidence** lists the paper's findings, each linking to its EVD page,
     with camera buttons for the grounding screenshots. Findings with no EVD
     page of their own go into one closed list at the end of the section,
     "N more findings without an evidence page" (`tuckUnlinkedFindings`).
   - **Claims** and **Caveats** list the CLM and CVT nodes drawn from the
     paper.
5. **Layout B.** From Methods to the end of the article, SRC pages use
   layout B by default (`markLayout` in `components/NodeArticle.tsx`, CSS in
   `app/globals.css` under "Source-page layout experiments"). When the
   article is at least 44 rem wide, Methods fields and Evidence items run in
   two columns, each field's label is the first line of its block, and
   Claims and Caveats sit side by side when they are next to each other.
   Narrower, the page falls back to one column. `?layout=a` (spec sheet:
   labels in a left column) and `?layout=c` (running head: each section's
   heading stays in a left column while you scroll) are kept for comparison;
   any other value, such as `?layout=none`, turns the layout off.
6. **Appraisal tables in the sidebar.** The vault file ends with three tables:
   **Quality signals**, **Quality appraisal** (risk of bias by domain), and
   **TRIPOD-LLM reporting** (one row per checklist item, with a quote and
   locator as its evidence). They are cut out of the article
   (`splitRailTables` in `lib/markdown.ts`) and shown only in the right
   sidebar under "Full tables", opened by a quality-signal row or a link such
   as `#tripod-llm-reporting` or `#qa-data-leakage`. The tables' ratings use
   one family of muted single-colour icons instead of emoji. Printing puts
   the three tables back at the end of the page.
7. **About this node.** The AI use and Properties blocks at the end of the
   file become the one-line footer "About this node: AI draft (models),
   date, status · Created · Updated · Properties · References". References
   cite the TRIPOD-LLM guideline (Gallifant et al. 2025, *Nature Medicine*)
   when the source has a TRIPOD-LLM appraisal, the Crossref retraction check
   when a critique status is recorded, and the model used to curate the trust
   signals when `curatedWithModel` is set.

The right sidebar, when no panel is open, shows "Review this node" (closed
until clicked) and the Linked nodes box.

## Background on three Openness and Integrity signals

The three sections below record how these signals were set up in 2026-08,
when the corpus had 27 sources. The counts dated 2026-08 describe that corpus,
not the 36 current sources; the state on 2026-12-13 is given at the end of
each section.

### AI Writing Check (Pangram)

Since 2026-08, sources get an independent check of whether their own full PDF
prose reads as AI-generated, via [Pangram](https://www.pangram.com), run from
`pipeline/scripts/pangram_check.py` in the vault. In 2026-08 it ran only on
sources meeting either of two triggers: a "Statistic Accuracy: Issues found"
verdict, or a Data Repo Check or Code Check of "No repository claimed". It is
unrelated to the TOP "AI disclosure" transparency signal (whether authors
*say* they used AI). Results are tagged `integrity/ai-writing-check/*` on the
source (see `getAiWritingCheck` in `lib/data-shared.ts`), shown in the panel as an "AI
writing check" row with the labels Human-written, AI-assisted, AI-generated,
or Not checked, and cited with the paper's own Pangram result rather than a
quote from the paper. Pangram's AI-*image* detector is a research preview with
no documented stable API and is not used here.

On 2026-12-13, 17 of the 36 SRC nodes carry the `integrity/ai-writing-check`
tag that the Show Quality Signals panel reads, while the Quality signals table
in the vault files lists an AI Writing Check row (model `pangram-4`) for 35.

### Code Quality (howfairis)

Since 2026-08, every source whose data-availability statement links to a
GitHub or GitLab repository gets that repository checked against the
[fair-software.eu](https://fair-software.eu) five-criteria checklist (open
repository, license, package-registry listing such as PyPI, npm, or Conda,
citation metadata such as CITATION.cff or Zenodo, and a quality-checklist
badge) via [`howfairis`](https://github.com/fair-software/howfairis), a local
CLI tool requiring no API key. This is a different question from the Dataset
and Code availability rows, which only ask whether the link still resolves:
Code Quality asks whether the repository follows baseline open-source-software
practice once you are there. In 2026-08, 13 of 27 sources had a GitHub or
GitLab repository to check (the rest hosted code on HuggingFace or OSF, which
howfairis does not support, or released no code at all), and every one of the
13 scored 1 or 2 of 5, with none reaching a package-registry listing, citation
file, or quality badge. Tagged `top/code-quality-fair/{0-5}` on the source
(see `getCodeQualityFair` in `lib/data-shared.ts`) and shown as a **Code
FAIRness** row. On 2026-12-13, 22 of the 36 SRC nodes carry the tag.

### Data Quality (FAIR-Checker, hybrid-scored)

In 2026-08, every source with a checkable, released dataset got a "Data
Quality" score on a 0 to 24 scale via
[FAIR-Checker](https://fair-checker.france-bioinformatique.fr), a
schema.org-based FAIR assessor with 12 metrics scored 0 to 2 each. Unlike
howfairis, FAIR-Checker's REST API works against any platform (GitHub, OSF,
HuggingFace) on one scale, which is why it was chosen for this signal. A raw
FAIR-Checker score says little about GitHub-hosted data: GitHub pages carry
none of the schema.org metadata the tool looks for, so every GitHub-hosted
dataset tested scored an identical 4 of 24 regardless of content. To keep the
scale comparable across platforms, GitHub- and GitLab-hosted datasets got a
documented **+2 top-up** if the repository has a real LICENSE file, reusing
the license result from Code Quality. OSF and HuggingFace datasets, which do
carry structured metadata, kept their FAIR-Checker score. In 2026-08, 14 of
27 sources had a checkable dataset: two OSF projects scored 16 of 24, two
HuggingFace dataset cards 9 of 24, and ten GitHub-hosted datasets 4 of 24 (no
license) or 6 of 24 (license present). The per-source breakdown is in
`pipeline/misc/data_quality_2026-08.md` in the vault. Tagged
`top/data-quality-fair/{0-24}` on the source (see `getDataQualityFair` in
`lib/data-shared.ts`) and shown as a **Dataset FAIRness** row.

On 2026-12-13 no SRC node carries a `top/data-quality-fair` tag, so every
Dataset FAIRness row in the panel reads "unscored" or "NA". The Quality
signals table in the vault files reports Data Quality differently now, for
example "1 of 5 (repository data check)" for a GitHub-hosted dataset.

### Availability and FAIRness rows

Availability and FAIRness are separate rows, **Dataset** and **Dataset
FAIRness**, **Code** and **Code FAIRness**, and both rows of a pair appear
whenever the source has an availability check or a score
(`artifactRows` in `components/TopBadges.tsx`). The availability row reads
"live", "partially reachable", "dead link", or "none claimed". The FAIRness
row has three states rather than two: a score (`16 of 24`), `unscored` when
the link resolves but nothing has been scored yet, and `NA` only when the
authors claim no artifact at all. Reporting a live but unscored repository as
"NA" would make it look like an absent one.

---

**Licence and takedown.** Code is MIT (`LICENSE`); original vault content is CC BY 4.0 while quotes and screenshots keep their source papers' licences (`vault/pipeline/legal/LICENSE-CONTENT.md`, `docs/PERMISSIONS.md`). Takedown route: open an issue at https://github.com/cdromcom/living-evidence-synthesis/issues. Not legal advice.
