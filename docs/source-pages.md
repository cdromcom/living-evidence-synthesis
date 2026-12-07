[Overview](../README.md) | [Architecture](architecture.md) | [Getting started](getting-started.md) | [Rendering and prompts](rendering-and-prompts.md) | [Review and build](review-and-build.md) | **Source pages**

---

# Source page design (SRC nodes)

Each `SRC` node page (`vault/sysrev/dgraph/source/*.md`) renders its trust signals as a
**nutrition-style panel** behind the "Show Quality Signals" button
(`components/QualitySignalsTable.tsx`): one row per signal, grouped under
Transparency / Openness / Rigor / Integrity, with Rigor's bands (Validity,
Design, Analyses, Interpretation) nested under a single heading rather than
repeating it. Each row carries a colour dot in its own column, so the dots
form a rule you can run an eye down, and a status word beside it — colour is
never the only encoding. Hovering a signal name opens the **whole scale** it
is drawn from, every level with its colour and meaning, the paper's own value
marked (`components/ScaleTooltip.tsx`, scales defined once in
`lib/scales.ts`). Pages also use muted single-color status icons instead of
categorical emoji, and — for papers with a TRIPOD-LLM appraisal table — a
quote-plus-locator citation in the final column (`*"quote"* \`§/page\`` or
literal `Not reported`) instead of a paraphrase.

A Source page opens with only the **Question** expanded; Methods, Findings,
Claim supported, Caveats and the appraisal tables start collapsed, and the
Abstract's subsections are indented under it so the hierarchy reads at a
glance. Other node types keep every section open, because their bodies *are*
the content rather than chapters around it (`AccordionPolicy` in
`lib/markdown.ts`). The chip/icon/table styling lives in `lib/markdown.ts`,
`components/TopBadges.tsx`, and `app/globals.css`; the underlying signals
are parsed from `tags:` frontmatter (`rigor/*`, `top/*`, `appraisal/*`,
etc.) by small getters in `lib/data.ts`. Page footers cite the TRIPOD-LLM
guideline (Gallifant et al. 2025, *Nature Medicine*) and, when present,
the LLM model/version/date used to curate that page's trust signals
(`curatedWithModel`/`curatedWithModelDate` frontmatter).

This treatment has been piloted on one source
(`@louAAAR10AssessingAIs2025.md`, SRC-011) and not yet rolled out to the
other source files.

### AI Writing Check (Pangram)

Since 2026-08, sources meeting either of two triggers — a "Statistic
Accuracy: Issues found" verdict, or a Data Repo Check / Code Check of "No
repository claimed" — also get an independent AI-generated-text recheck of
their own full PDF prose via [Pangram](https://www.pangram.com) (model
v3.3.2, bulk file-upload endpoint), run from `misc/scripts/pangram_check.py`
in the vault repo. This is not a full-corpus sweep and is unrelated to the
TOP "AI disclosure" transparency signal (whether authors *say* they used
AI) — it's a forensic check of whether the prose itself reads as
AI-generated. Results are tagged `integrity/ai-writing-check/*` on the
source, surfaced as an "AI writing check" row alongside every
other trust signal, and cited with the paper's own Pangram dashboard link
rather than a quote from the paper (see `getAiWritingCheck` in
`lib/data.ts`). Pangram's AI-*image* detector is a research preview with
no documented stable API and is not used here.

### Code Quality (howfairis)

Since 2026-08, every source whose data-availability statement links to a
GitHub or GitLab repository gets that repo checked against the
[fair-software.eu](https://fair-software.eu) 5-criteria checklist — open
repository, license, package-registry listing (PyPI/npm/Conda/etc.),
citation metadata (CITATION.cff/Zenodo), and a quality-checklist badge —
via [`howfairis`](https://github.com/fair-software/howfairis), a local
CLI tool requiring no API key. This is a different question from the
existing Dataset/Code availability rows (which only ask "does the
link still resolve"): Code Quality asks whether the repo follows
baseline open-source-software hygiene once you're there. As of 2026-08,
13 of 27 sources have a GitHub/GitLab repo to check (the rest host code
on HuggingFace/OSF, which howfairis doesn't support, or release no code
at all) — every one of the 13 scored 1/5 or 2/5, with none reaching a
package-registry listing, citation file, or quality badge. Tagged
`top/code-quality-fair/{0-5}` on the source (see `getCodeQualityFair` in
`lib/data.ts`), surfaced as a **Code FAIRness** row alongside every other trust signal.

### Data Quality (FAIR-Checker, hybrid-scored)

Since 2026-08, every source with a checkable, released dataset gets a
"Data Quality" score on a 0-24 scale, via
[FAIR-Checker](https://fair-checker.france-bioinformatique.fr) (a
semantic-web/schema.org-based FAIR assessor, 12 metrics scored 0-2 each).
Unlike Code Quality, FAIR-Checker's REST API works against any platform —
GitHub, OSF, HuggingFace — on one consistent scale, which is why it was
chosen over `howfairis` for this signal. But a raw FAIR-Checker score is
uninformative for GitHub-hosted data: GitHub pages carry none of the
schema.org metadata the tool looks for, so every GitHub-hosted dataset
tested flatlined at an identical 4/24 regardless of actual content. To
keep the scale meaningful across platforms, GitHub/GitLab-hosted datasets
get a documented **+2 top-up** if the repo has a real LICENSE file — reusing
the license-detection result already computed for Code Quality, since
`howfairis` reads repo content directly in a way FAIR-Checker's
page-metadata approach cannot. OSF and HuggingFace datasets, which do carry
real structured metadata, keep their native FAIR-Checker score unchanged.
As of 2026-08, 14 of 27 sources have a checkable dataset: two OSF projects
scored 16/24, two HuggingFace dataset cards scored 9/24, and ten
GitHub-hosted datasets split between 4/24 (no license) and 6/24 (license
present). Full per-source breakdown in `misc/data_quality_2026-08.md` in
the vault. Tagged `top/data-quality-fair/{0-24}` on the source (see
`getDataQualityFair` in `lib/data.ts`), surfaced as a **Dataset FAIRness**
row alongside every other trust signal.

Availability and FAIRness are shown as separate rows — **Dataset** / **Dataset
FAIRness** and **Code** / **Code FAIRness** — and both always render. The
FAIRness row distinguishes three states rather than two: a score (`16 of 24`),
`unscored` when the link resolves but nothing has been scored yet, and `NA`
only when the authors claim no artifact at all. That distinction matters:
nine artifact pairs in the corpus are live-but-unscored, and reporting those
as "not applicable" made a working, scoreable repository look like an absent
one.

---

**Licence and takedown.** Code is MIT (`LICENSE`); original vault content is CC BY 4.0 while quotes and screenshots keep their source papers' licences (`vault/pipeline/legal/LICENSE-CONTENT.md`, `docs/PERMISSIONS.md`). Takedown route: open an issue at https://github.com/cdromcom/living-evidence-synthesis/issues. Not legal advice.
