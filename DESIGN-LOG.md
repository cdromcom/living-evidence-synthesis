# Design log: winter break phase (December 2026 to January 2027)

What changed in the site's design and in the pipeline rules behind it, newest first, with the reason for each change.
The rules that come out of these changes are in `docs/design/site-design-rules.md` (site code) and in
`vault/pipeline/skills/Skill.md`, section "Rules from the design review" (pipeline). Add a dated entry here for every
later design change.

## 2026-12-20: design review fixes (branch `design-review-fixes-2026-12-20`)

Source: the LIVES design review of 2026-12-20, checked against the Design and UI study guide, and JP's decisions on it
the same day. JP's decisions override the review where they differ: no change to the 1 to 5 keyboard hints on the
type chips; keyboard hints stay at every width; links stay quiet rather than purple; type, chips and buttons scale up;
the Synthesis canvas follows dark mode; sources only from 2023 onward; a hover card on the home bar chart; subtle shades from the main palette, not traffic-light colours, in the Quality table; fix the pipeline files so later runs do not repeat the errors.

### Data and trust

| Review fix | What changed | Files |
| --- | --- | --- |
| 1. Old node IDs open a 404 (17 Narratives links, about 70 of 73 review rows) | Every retired ID (343 from earlier extractions in `lib/node-ids.json`, plus the 37 pre-2023 nodes) now has a page: what the node was, why it is gone, and up to three current nodes with similar wording (matched by shared title words, labelled as unchecked). Verdicts are not moved onto new nodes, because each judged a specific text. Narratives is unlisted from the sitemap, marked "written for an earlier version of the graph", and stays out of the menu. A real 404 page has a search box and ways back in. The build now warns when Narratives or the Prompts data cite retired IDs. | `lib/retired.ts`, `components/RetiredNodePage.tsx`, `app/nodes/[id]/page.tsx`, `app/not-found.tsx`, `app/narratives/page.tsx`, `app/sitemap.ts`, `scripts/build-graph.mjs` |
| 2. Question pages say "Supported By: None recorded" while claims answer them | On question pages, an empty stance section next to one that lists claims is hidden: 17 "Supported By: None recorded" sections above refuting claims (QUE-075 among them) and 31 empty "Refuted By" sections. The one question section with no claim either way says so in one line. The pipeline stops writing the empty section, and a merge bug that dropped the first claim of a second paper's stance list is fixed. | `lib/markdown.ts` (`dropEmptyStanceSections`), `vault/pipeline/scripts/write_nodes.py`, `vault/pipeline/templates/T - Question.md` |
| 3. Review counts and node status disagree | Signed in, the Review page shows "Human-checked so far": current nodes with at least one verdict, per type, and how many verdicts sit on retired IDs. Rows for retired IDs are marked "retired" and open the retired page. Each node page shows a "Checked: N verdicts from M reviewers" pill beside the vault status. The vault-status table is renamed "Draft status in the vault" and says it is frozen at the last export. Signed out, the verdict cards are a legend, not disabled buttons. | `components/LiveReviewPanel.tsx`, `components/LiveNodeStatus.tsx`, `app/review/page.tsx` |
| 5. "Weighted Evidence 50%" on every claim | A claim shows "Weighted Evidence: not rated yet" until a person rates it (`TruthValueRatedBy`). New claims are written with empty `TruthValue` and `TruthValueRatedBy` instead of 0.5. | `components/ClaimTruthValue.tsx`, `app/nodes/[id]/page.tsx`, `scripts/build-graph.mjs`, `vault/pipeline/scripts/write_nodes.py` |
| 6. Effect sizes buried in prose; CLM-096 is a grid read as a list | Evidence pages show their headline result as a stat (for example "0.17, weighted kappa, 95% CI 0.02 to 0.32"); 192 of the 397 current EVDs have one the parser can read; the rest need the first-sentence rule on their next rewrite. Claim pages draw their evidence on one axis with intervals when three or more items share a measure (CLM-096: 18 weighted kappas). The pipeline now writes the effect size first. | `lib/keyResult.ts`, `components/KeyResultStat.tsx`, `components/ClaimResultsPlot.tsx`, Skill.md rule 4 |
| 7. Verdict scale out of order; "Edit" overlaps "Edit: Minor issues" | Verdicts run Correct, Edit: Minor issues, Edit: Major issues, Wrong, Missing, N/A. Plain "Edit" is no longer offered; old Edit verdicts keep their label. Missing uses "+" instead of a refresh arrow. Existing verdicts are unchanged (42 of 73 are plain Edit; some "Minor" verdicts carry notes that start "Major:"): re-grading them is JP's call. | `lib/ui.ts`, `components/ReviewWidget.tsx`, `components/LiveReviewPanel.tsx` |
| Sources before 2023 | The review covers 2023 onward. Three sources were older: SciFact (Wadden et al. 2020), SciFact-Open (Wadden et al. 2022) and Wahle et al. 2022. They and the 34 pages drawn only from them (2 QUE, 7 CLM, 13 EVD, 12 CVT) moved to `vault/sysrev/dgraph/archive/pre-2023/` (list in its README). The graph goes from 913 to 876 nodes and 3,037 to 2,934 edges. `write_src.py` and `write_nodes.py` now stop on a pre-2023 paper, and `build-graph.mjs` refuses to build with a pre-2023 source page. The home chart starts at 2023. 2023+ papers that use SciFact as a dataset still name it in their Methods Context; that is their method, not a LIVES source. | `vault/sysrev/dgraph/archive/pre-2023/`, `lib/graph-data.generated.json`, `lib/quality-signal-detail.generated.json`, `lib/data-shared.ts` (`REVIEW_START_YEAR`), pipeline scripts above |
| Prompts says 27 sources, home says 36 | The Prompts audit covers the 27 sources of the first corpus, and only 4 of them are in the current graph; the page now says so. | `app/prompts/page.tsx` |

### Look and feel

| Change | Why | Files |
| --- | --- | --- |
| Type scale up about 7%: caption 14 to 15 px, body 17 to 18, h2 24 to 26, title 28/32 to 30/36; Tailwind `text-xs`, `text-sm`, `text-base` mapped to 15, 16, 18 px; fixed pixel sizes replaced by the scale; measure 40 to 42 rem | JP: "things look small right now"; same ratios, so the hierarchy is unchanged | `app/globals.css`, many components |
| Quiet links everywhere (`link-quiet`, `.prose-node a`): body colour, purple and underline on hover or focus; no underline switch (removed later the same day, see below) | JP: underlined, coloured links look cluttered | `app/globals.css`, link classes across components |
| Quality and Prompts in the main menu; Pipeline linked from About and the footer | Review fix 8 | `components/Header.tsx`, `components/NavIcon.tsx`, `components/about/shared.tsx`, `components/Footer.tsx` |
| Home chart: bars from 2023, zero bars for empty years, and a hover or focus card per bar listing that year's sources with links to their SRC pages; Escape closes it, a click pins it | JP's request; Tufte, even axis | `components/home/SourceYearsChart.tsx`, `components/home/home-data.ts` |
| Quality table: level marks (○ ◐ ● –) beside the rating words, and a light wash of the accent purple that deepens with concern (none, 8%, 18%), with a legend | JP: no traffic-light colours in the 410 rows; explore subtle shades from the main palette | `components/EvidenceQualityTable.tsx` |
| Synthesis canvas gets the site theme (`?theme=` and a `lives:theme` message on every switch) | JP: inherit dark mode. The canvas is a separate app (dg-tldraw-web-view) that forces light mode; it shows dark once that app reads the theme: cdromcom/dg-tldraw-web-view#1 adds that, the LIVES type colours and a 2023-onward node store, and takes effect where the canvas is deployed from it | `components/SynthesisCanvas.tsx` |
| Prompts unit chart wraps on phones, label above the squares; rare tactics are hollow squares instead of amber (the question colour); the methods note is no longer set in mono | Review fixes 10 and 11 | `components/PromptTacticsExplorer.tsx`, `app/prompts/page.tsx` |
| Help button moves above the graph's zoom controls and the Synthesis panel, and is a little smaller on phones | Review fix 10; JP: move it as needed | `app/globals.css` |
| Signed-in header shows initials, not the full email | The address pushed the search hint onto two lines | `components/AuthStatus.tsx` |
| List page sorts by Connections first and clamps titles with CSS (two lines) instead of cutting them at a fixed length | Quick wins | `components/NodesExplorer.tsx` |
| Graph lays out 80 ticks before the first frame | It drifted for seconds after load (fix 12; fit-to-view on settle was already there) | `components/GraphExplorer.tsx` |
| Contribute explains that adding a node uses GitHub while reviewing uses the emailed code | Fix 14, mixed messages | `app/contribute/page.tsx` |
| Pipeline page says batches of up to five, matching `max_papers` | It said four in the text and three in the diagram | `vault/Welcome.md` |

### Not done in this pass

- The 1 to 5 shortcut hints on type chips (JP: leave them).
- Turning Contribute into a guided checklist (fix 14, 1 to 2 days) and the graph's first-view labels (fix 12, beyond warm-up).
- Re-grading old verdicts, and rebuilding the Narratives essays and the Prompts audit from the current corpus.
- The badge-noise change ("Initial AI draft" on every node), which needs JP's call on what to show instead.

### Suggested next: keyboard shortcuts

- **Go to pages:** `g` then a letter, as in Linear and GitHub: `g h` home, `g g` graph, `g l` list, `g s` synthesis, `g q` quality, `g p` prompts, `g r` review.
- **Move through a claim's evidence:** `j` and `k` (or `[` and `]`) for the next and previous evidence item of the same claim, from any evidence page.
- **Open the paper:** `o` on an evidence or source page opens the source's DOI or PDF.
- **Filter in place:** `/` focuses the filter box on List and Quality, `x` exports the Quality table.
- **Review faster:** with the review form open, `Enter` saves and `n` goes to the next unchecked node of the same paper.
- **Settings:** `t` switches light and dark, `u` switches link underlines.
- **Charts:** arrow keys move between bars on the home chart, Escape closes the card (Escape already works).
- **Command menu (Ctrl K):** add the guide's five commands: jump to node, filter by type, toggle AI-drafted, open paper, show my reviews.

### Suggested next: accessibility for different readers

- **Text size:** an A− / A+ control in the footer that scales the type tokens (one variable now), for low-vision readers.
- **Reduced motion:** stop the graph's physics and the hover transitions when the system asks for reduced motion.
- **Reading comfort:** an option for wider letter, word and line spacing (WCAG 1.4.12), which helps many dyslexic readers.
- **A text view of the graph:** a "same nodes as a list" link on /graph for screen-reader and keyboard users.
- **Plain-language glossary:** tooltips for PIRD-OT, RoB 2, kappa and the verdict names, for readers outside evidence synthesis.
- **High contrast:** test Windows high-contrast (forced colours) mode, where the type colours disappear and only the icons remain.
- **Screenshots in dark mode:** dim the white PDF crops slightly so they don't glare.
- **Touch:** check every control reaches 44 px on phones; the review form's verdict pills already do.

## Follow-up, 2026-12-20 evening: source count and missing-value words

| What | Change |
| --- | --- |
| Home charts disagreed (33 vs 32 sources) | There are 33 sources from 2023 on. SRC-058 (Zhang et al., mediation analysis) had `apaYear: "Not reported"`, so it fell out of the year chart. Its year (2026) and journal (JAMIA) come from its own OpenAlex check in `peerReviewNote`; its landing link is the arXiv page (2510.10762), since the journal DOI was not extracted. The year chart's total now counts sources without a year too. |
| "Not reported" read as a value | 10 source pages had `doi: "Not reported"`, and 11 had a "https://doi.org/Not reported" link. `lib/apa.ts` and `SourceCredibility.tsx` now treat "Not reported" and "not available" as missing and only link a DOI that starts with "10.". |
| Pipeline | `src_sections.py` drops those words before writing Properties, takes a missing year and venue from the OpenAlex note and then the citekey, and builds a DOI link only from a real DOI. `build-graph.mjs` warns about any SRC without a four-digit year. |

## Follow-up, 2026-12-20 evening: toolbar, links and the pipeline page

| What | Change | Files |
| --- | --- | --- |
| Cards/Table toggle | The toggle was a square box, taller than and out of line with the Sort menu. Type chips, the status and sort menus and the toggle are now all pills of one height (`h-9`). | `components/NodesExplorer.tsx` |
| "Underline links" switch | Removed from the footer and everywhere else at JP's request ("I don't want it anywhere"). Links stay quiet: body colour, purple and underline on hover or focus. | `components/Footer.tsx`, `app/layout.tsx`, `app/globals.css`; `components/LinkStyleToggle.tsx` deleted |
| Data pipeline page | The long Welcome.md section and its Mermaid diagram are replaced by three headline numbers and six stages to step through (click, or arrow keys). Each stage lists its steps with an icon for model, script or person, the tools named, and any loop back. Module Q sits below. Works in light and dark and on phones. | `app/pipeline/page.tsx`, `components/PipelineExplorer.tsx`, `lib/pipeline-stages.ts` |

## Follow-up, 2026-12-20 night: quieter reading

| What | Change | Files |
| --- | --- | --- |
| Headline effect size on evidence pages | Removed at JP's request ("awful and unneeded"). The number stays in the Evidence text and in the claim's plot. | `app/nodes/[id]/page.tsx`; `components/KeyResultStat.tsx` deleted |
| Line under "Methods" | The divider above a section's first sub-section (the line between "Methods" and "What?") is gone, with a little more room below the heading. | `app/globals.css` |
| Node link labels | Links show only the node's words. The ID, pipeline key and Primary/Secondary tier (for example "EVD-490 · E-F1 · Primary") show in a small tooltip on hover or keyboard focus, and stay readable for screen readers. Applies to links in page text, the "Primary: …" bold items, and the linked-nodes rail. | `lib/dgLabel.ts`, `lib/markdown.ts`, `components/LinkedNodes.tsx`, `app/globals.css` |
| Results at a glance | Now a **forest-and-trees plot**: "Forest-and-trees plot (k = N EVDs, metric)". One panel per metric when the evidence reports different ones, each on its own axis, and never a pooled estimate (not a meta-analysis). Row labels drop the tier and the words every row shares, in a narrower column. The footer is one line. | `components/ClaimResultsPlot.tsx` |

## Follow-up, 2026-12-20 late: plots, labels, duplicates, statuses, Prompts

| What | Change | Files |
| --- | --- | --- |
| Forest-and-trees plot | Metric names in lower case ("weighted kappa"). Full row labels that wrap instead of being cut off, in a wider column. The value column and the footer are gone: pointing at or tabbing to a dot shows its value, interval, stance and what the line means. No line across each row, only the dot and its interval (no moiré); row dividers stay. Every claim uses this one component. | `components/ClaimResultsPlot.tsx` |
| Link previews | Removed: no tooltip and no `title` preview on node links. IDs and tiers stay hidden, for screen readers only. | `lib/dgLabel.ts`, `components/LinkedNodes.tsx`, `app/globals.css` |
| Repeated entries | A section lists each node once. 293 repeated entries on 108 pages (CLM-096's Refutes Question(s) showed QUE-032 twice) are dropped when the page is drawn; `write_nodes.py` no longer writes them and `build-graph.mjs` reports any that remain. | `lib/markdown.ts` (`dedupeNodeLinks`), `vault/pipeline/scripts/write_nodes.py` (`uniq_links`), `scripts/build-graph.mjs` |
| Linked nodes rail | The relation words became a small icon at the end of each statement (check for supports, cross for refutes, and so on), named for screen readers. | `components/LinkedNodes.tsx` |
| Statuses | Two labels sitewide: "AI draft" and "Human validated". All 876 nodes are AI drafts today: 843 were "Initial AI draft" and the 33 sources were "Test, not validated". None is human validated yet. The All nodes menu reads All statuses, AI draft, Human validated, which keeps it narrow so the toolbar fits on one row. | `scripts/build-graph.mjs`, `lib/ui.ts`, `components/NodesExplorer.tsx`, About and help text |
| Prompts page | Two short lines replace three paragraphs. The tactic chart uses larger paper outlines, shaded where a source uses the tactic, in the same order in every row; pointing at a paper lights that source in every row and names it with its tactics, and a click opens it in the grid. | `app/prompts/page.tsx`, `components/PromptTacticsExplorer.tsx` |

## Follow-up, 2026-12-20 late night: full labels, toolbar, Prompts

| What | Change | Files |
| --- | --- | --- |
| Forest-and-trees plot labels | Each row shows the full evidence statement (only the Primary/Secondary tier is dropped): on one line on wide screens, wrapped on medium ones, and stacked above its dot and interval on phones. Hard rule from JP (2026-12-21): no scrolling inside Weighted Evidence tables or plots, ever, in either direction; the sideways scroll first tried here was removed, and the media wrapper never scrolls on a plot (`.plot-media`). | `components/ClaimResultsPlot.tsx` |
| Cards/Table toggle | Moved, with the sort menu, onto the search row, so the filter row can't push it onto a line of its own. "Sort: Connections" is now "Sort: Links". The search box is the same height as the controls. | `components/NodesExplorer.tsx` |
| Prompts page | Retitled "Prompting across sources". The grid note is about half as long. A plan to code every included paper is in `docs/plans/prompting-across-sources.md`, waiting for JP. | `app/prompts/page.tsx`, `components/PromptTacticsExplorer.tsx` |
| Media buttons | Tables and Original Screenshots site-wide: Copy, Download, Full screen, in that order, icons only (each keeps its name for screen readers and as its tooltip). The forest-and-trees plots get the same three buttons. The last leftover link tooltip (`data-tip`) is removed. | `components/media-tools.ts`, `components/PlotMedia.tsx`, `components/ClaimResultsPlot.tsx`, `app/globals.css` |
| Filter row (2026-12-21) | The Clear filters button is gone. The Cards/Table toggle and the sort menu moved down to the right end of the filter row, flush with the chips; below 1024 px the toggle shows icons only so everything fits. Supersedes the search-row placement above. | `components/NodesExplorer.tsx` |
| Prompting across sources, every current source (2026-12-21) | JP approved coding the 33 current sources (not the 23 retired ones), about USD 5 to 10. New `prompt_tactics.py`: Gemini 4 Neon and Opus 5.5 code the 11 tactics from TRIPOD 9a, 6c, 6d and the Methods; Sol settles disagreements; every "used" needs a quote found in the PDF or the page's own quotes; `--pilot` compares 5 papers with the hand coding; `--cap` stops the run above USD 10; three papers per batch go to `spot-check.csv`. The page switches to the model coding once it covers every current source. The pipeline page lists the step. | `vault/pipeline/scripts/prompt_tactics.py`, `lib/promptTactics.generated.json`, `app/prompts/page.tsx`, `lib/pipeline-stages.ts`, `docs/plans/prompting-across-sources.md` |
| Prompts hover card (2026-12-21) | Pointing at a paper opens a card beside it with the source, whether it uses that row's tactic, and all its tactics. The line under the chart is now for screen readers only. | `components/PromptTacticsExplorer.tsx` |

## Follow-up, 2026-12-21: menus, icons, synthesis plot, quotes, one column

| What | Change | Files |
| --- | --- | --- |
| Format menus | Opening a Copy or Download menu closes any other open one on the page, so only one set of options shows. | `components/media-tools.ts` |
| Full screen | Solid page background in both themes, not a see-through card colour. | `app/globals.css` |
| Footer | The network icon (as Graph in the menu) before "Discourse graph". | `components/Footer.tsx` |
| Linked nodes rail | The relation icon is joined to the statement's last word, so it can't wrap onto a line of its own. The rail starts at 18rem instead of 16rem. | `components/LinkedNodes.tsx`, `components/NodeLayout.tsx` |
| Synthesis plot | Renamed "Synthesis plot: k = N EVDs, metric". Rows that share a condition such as "Maximal prompt" sit under a small group heading, and each row drops that prefix (screen readers still hear it). | `components/ClaimResultsPlot.tsx` |
| Paraphrased quotes | Audit of every question page: 4 of 48 have "Also stated as" wordings, 5 in all. The Paraphrased Quote tab now shows the question once; each other wording stays as the label of its own quote in the Original Quote tab. One wording only repeated the question (novelty question): its heading is removed from the vault and the generator no longer writes such headings. | `lib/markdown.ts`, `vault/pipeline/scripts/write_nodes.py`, the novelty question page |
| One column | Source pages lay out Methods and every section after it in one column (the grid layout B was the default). Key Papers Asking Question lists one paper per line. | `components/NodeArticle.tsx`, `app/globals.css` |

## Follow-up, 2026-12-21: making the rules stick

| What | Change | Files |
| --- | --- | --- |
| Design-rule check | `npm run check:design` fails on data a run writes that breaks a rule (pre-2023 source, missing year, "Not reported" in citation fields or citations, page below 1, duplicate link in a section, repeated question wording, a status other than the two) and on site code that drops a rule. It runs in the "Regenerate graph data" workflow after every vault change, and Skill.md rule 13 has a run do it before a pull request. | `scripts/check-design-rules.mjs`, `package.json`, `.github/workflows/regenerate-graph.yml`, `vault/pipeline/skills/Skill.md` |
| Vault clean-up the check found | 100 duplicate question links on 79 claim pages (each wording of a merged question had its own line), 2 more "Also stated as" headings that repeat the page's question, 10 source DOIs stored as "Not reported" (now empty), and 23 pages citing "Zhang et al. Not reported" (now 2026, the year fixed on 2026-12-20). | `vault/sysrev/dgraph/**` |
| Still open | The 23 pages from Zhang et al. 2026 (SRC-058) show page numbers below 1 ("p. -22"): the printed-page map for that PDF is off. Rerunning `pdf_pages.py` on that PDF fixes it; until then the check stays red. | |

## Follow-up, 2026-12-21: section names, APA plot, grouped lists

| What | Change | Files |
| --- | --- | --- |
| Section names | On the site: "Papers Claiming" (was Key Papers Making This Claim), "Papers Asking" (Key Papers Asking Question), "Support Questions", "Refute Questions", "Answer Questions", "Support Claims", "Refute Claims". The vault keeps its headings, because build-graph.mjs, reverse_links.py, check_links.py and vault_to_gsheet.py find sections by them. | `lib/markdown.ts` |
| Synthesis plot, APA 7th edition | Bold "Figure 1", then the title in italics at heading size; a rule above and below the plot body, no lines between rows; group headings in italics; the axis label ("Weighted kappa, with 95% CI") under the scale. | `components/ClaimResultsPlot.tsx` |
| Grouped lists | New `group_lists.py` (Sonnet 5.5 proposes, a person reviews, `--apply` writes): lists of 6 or more linked nodes get 2 to 6 subtype headings. 236 lists on 180 pages qualify; about USD 0.52. Samples, drafted by Claude rather than Sonnet, are applied to two pages for JP to judge: Abdalla et al. 2023 (Evidence by detector, Caveats by kind) and CLM-096 (Supporting Evidence by bias domain, Caveats by kind). | `vault/pipeline/scripts/group_lists.py`, `docs/plans/grouping-samples.json`, templates, Skill.md rules 14 and 15, `lib/pipeline-stages.ts`, `app/globals.css` |

## Follow-up, 2026-12-21 night: plots without titles

| What | Change | Files |
| --- | --- | --- |
| Synthesis plot | JP: remove the titles and footers, never italicize titles, axis labels below the bottommost line. The "Figure 1" line and the italic title are gone (the name stays for screen readers only), so is the per-panel heading; group headings are bold, not italic; the tick labels and the axis label now sit below the bottom rule, in their own table body. Supersedes the APA 7th edition styling earlier the same day. | `components/ClaimResultsPlot.tsx` |
| No italic titles | Group headings in long lists are bold, not italic. The design-rule check now fails on any heading, caption or group heading set in italics, on a visible plot title or "Figure" label, and on a plot scale above the bottom rule. Skill.md rule 16. | `app/globals.css`, `scripts/check-design-rules.mjs`, `vault/pipeline/skills/Skill.md` |
| Grouping as a human-AI step | JP approved the sample groupings and ran `group_lists.py --apply`. Skill.md rule 14 and the pipeline page now name it as a step where a model proposes and a person approves before anything is written. | `vault/pipeline/skills/Skill.md`, `lib/pipeline-stages.ts` |

## Follow-up, 2026-12-21 late night: footnotes, plot titles, source layout

| What | Change | Files |
| --- | --- | --- |
| Superscript citations | Bracketed author-year citations and locators such as "(Table 1, p. 5)" outside quotes and headings now render as superscript markers with the citation on hover, numbered after the page's own markers; a node link whose words end in a locator moves it to a marker after the link. About 50 markers on 41 pages today. | `lib/markdown.ts` |
| Plot titles | Replaces the no-title rule: each synthesis plot panel has a short lowercase title naming the metric and grouping rule ("weighted kappa, grouped by prompt"). The axis-label footer is gone; each dot's hover note stacks value, 95% CI (en dash), metric and stance on separate lines. | `components/ClaimResultsPlot.tsx` |
| Evidence Quality page | The long paragraph under the title is now a tooltip of two short paragraphs. | `app/quality/page.tsx` |
| No rule after Caveats | Removed from 26 source pages, the source template and `write_src.py`. `group_lists.py` no longer pulls a rule or other trailing lines into a group. | `vault/sysrev/dgraph/source/*.md`, `vault/pipeline/templates/T - Source.md`, `vault/pipeline/scripts/write_src.py`, `vault/pipeline/scripts/group_lists.py` |
| Papers Claiming | The paper links show bare, with no Info box (Papers Asking the same). | `lib/markdown.ts` |
| Footer | "What is a discourse graph?" is now "About". | `components/Footer.tsx` |
| Page numbers | The 23 Zhang et al. 2026 pages cited pages below 1 because the page map read stray digits as page numbers (28 too low). All 233 references now use the PDF page, and `pdf_pages.py` falls back to PDF positions whenever a page number would be below 1. | `vault/sysrev/dgraph/**`, `vault/pipeline/scripts/pdf_pages.py` |
| Rules | Skill.md rules 16 (rewritten), 17 and 18; the design-rule check tests plot titles, the footer, the citation conversion, bare paper links and the rule after Caveats. | `vault/pipeline/skills/Skill.md`, `scripts/check-design-rules.mjs`, `docs/design/site-design-rules.md` |

## Follow-up, 2026-12-20 night: grouped lists by Opus 5.5

| What | Change | Files |
| --- | --- | --- |
| Parser | `group_lists.py` matched from the first `{` to the last `}` of a reply. When a model wrote an answer, noticed a one-item group and wrote a corrected one, the two answers were joined and the list was rejected: 45 of 232 lists for Sonnet 5.5, and for Opus 5.5 60 of its 62 rejections had this form. The parser now takes the last answer whose groups have a label and keys, and each run saves every reply in `raw.json`. | `vault/pipeline/scripts/group_lists.py` |
| Model | Sonnet 5.5 and Opus 5.5 grouped the same 232 lists (Opus by batch, effort low). Where both were usable, 96 lists got the same groups and 90 different ones, with 88% of item pairs placed alike; Opus was usable on 230. JP chose Opus 5.5 at effort medium and no Sonnet 5.5 for grouping. Comparison: `vault/pipeline/runs/group-lists/20261220_211519/sonnet_vs_opus.csv`. | `vault/pipeline/scripts/group_lists.py`, `vault/pipeline/scripts/README.md`, `vault/pipeline/skills/Skill.md`, `lib/pipeline-stages.ts` |
| Batch API | `--propose` now submits one batch, saves `job.json` in the run folder and polls each minute (JP: batch API only). The Opus run applied below still used standard calls; the batch path has not run yet. `--estimate` uses the batch price and says it leaves out thinking tokens. | `vault/pipeline/scripts/group_lists.py` |
| Grouped lists | Opus 5.5 (effort medium) proposed groups for all 232 lists; `--apply` wrote all 232 onto 178 pages. Apart from the `#### Label` headings, no line was lost, added or reworded; 26 lists end with "More findings" for findings without a page; in 5 lists Opus changed the item order inside a group. Run: `vault/pipeline/runs/group-lists/20261220_215908/`. | `vault/sysrev/dgraph/**`, `lib/graph-data.generated.json` |
| Superscript colour | Citation markers were muted gray (`--color-muted-ink`) beside white text in the dark theme; they now take the colour of the text around them in both themes (JP, 2026-12-20). | `app/globals.css`, `scripts/check-design-rules.mjs` |
| APA Methods tables | Every table in a source's Methods and an evidence page's Methods Context got APA 7th edition rules (JP, 2026-12-20). On merging main, this gave way to the site-wide APA rule for all body tables from the 2026-12-21 audit, which also covers Methods tables, so there is one table style. | `app/globals.css` |
| Theme keys | L switches to light mode and D to dark mode on every page, with no key-cap hints; every theme switch, from the keys or the toggle, cross-fades over 300 ms through the View Transitions API, and changes at once when reduced motion is asked for (JP, 2026-12-20). | `components/ThemeToggle.tsx`, `app/globals.css` |
| Methods table titles | Methods tables carry no title unless the table and its title are copied from the source PDF or the notes (JP, 2026-12-20). | `vault/pipeline/skills/Skill.md`, `docs/design/site-design-rules.md` |

## Follow-up, 2026-12-21 night: table columns, Quality key

| What | Change | Files |
| --- | --- | --- |
| Node list columns | Type, ID, Status and Links shrink to their contents (status badges no longer wrap) and Title takes the rest. The number column, renamed "Links" to match Sort, is centred. | `components/NodesExplorer.tsx`, `components/StatusBadge.tsx` |
| Number columns everywhere | A column of only small numbers is centred, header included: in the Quality table and in every table figure on node pages. | `components/EvidenceQualityTable.tsx`, `components/media-tools.ts`, `app/globals.css` |
| Quality page | Title is "Quality". The concern key is a vertical list at body size in the left margin, beside the table (above it on narrow screens). The page is a little wider to make room. | `app/quality/page.tsx`, `components/EvidenceQualityTable.tsx` |
| Rules | Skill.md rule 19; design rules; the design check tests all of the above. | `vault/pipeline/skills/Skill.md`, `docs/design/site-design-rules.md`, `scripts/check-design-rules.mjs` |

## Follow-up, 2026-12-21 night: site-wide audit

Jay still saw bracketed citations on source pages. The audit found the cause: the converter added on 2026-12-21 ran on
every page type but skipped most citations. It counted quote marks to tell a quote from running text, and the quote
marks in link titles threw the count off, so about 800 citations on 390 pages (mostly EVD and CVT pages, and some on
QUE, CLM and SRC pages) stayed in brackets. It also skipped table rows that start with a code cell.

| What | Change | Files |
| --- | --- | --- |
| Citations | The converter now protects link targets and titles, code, HTML and quotations by position, not by counting quote marks, and numbers every marker on a page in reading order. It lives in `lib/citations.ts`, which the design check imports and runs on every node; the graph preview strips citations from its plain summaries. | `lib/citations.ts`, `lib/markdown.ts`, `components/GraphExplorer.tsx`, `scripts/check-design-rules.mjs` |
| Papers Claiming | Always a bulleted list, even with one paper (225 lists on CLM and QUE pages). | `lib/markdown.ts` |
| Group labels | Small caps at the ID chip's size, upright, in body lists and in the synthesis plot. | `app/globals.css`, `components/ClaimResultsPlot.tsx` |
| Plot title | Sits in the toolbar row, its foot level with the icons' bottom edge, just above the top rule; the toolbar icons still fade in on hover, the title stays. | `components/PlotMedia.tsx`, `components/ClaimResultsPlot.tsx`, `app/globals.css` |
| Missing screenshot | A drawn torn-photo placeholder with "missing screenshot" in larger text. The drawing is LIVES's own. | `lib/markdown.ts`, `app/globals.css` |
| Body tables | APA 7th edition rules: no vertical lines or cell borders, no shaded header, heavier rules above the header and under the last row. | `app/globals.css` |
| Rules | Skill.md rules 20 and 21; design rules; the design check now runs the citation conversion on all 876 pages and tests every rule above. | `vault/pipeline/skills/Skill.md`, `docs/design/site-design-rules.md`, `scripts/check-design-rules.mjs` |

## Follow-up, 2026-12-21 late night: labels, homepage

| What | Change | Files |
| --- | --- | --- |
| Group labels | Sentence case, muted colour, no small caps. | `app/globals.css` |
| Homepage | Removed the line under "What we know now" and the sources-by-year chart; the node-count bar is a treemap. | `components/home/HomeCharts.tsx` |
| Section name | "Answers Questions" (was "Answer Questions"). | `lib/markdown.ts` |
| Page numbers | 3,106 of 3,122 citations now carry a page, after adding two. Of the other 16, 14 cite another paper and 2 have no clear page in the data. | vault EVD pages |
| Rules | Skill.md rule 22: no new copy without Jay's approval; page numbers whenever known. | `vault/pipeline/skills/Skill.md`, `docs/design/site-design-rules.md` |

## Follow-up, 2026-12-21: LIVES-DP wiring

| What | Change | Files |
| --- | --- | --- |
| Citations in the vault | `cite_hover.py` now converts the same citations as the site (author-year without a page, locators, table cells) and leaves quotations, links, code and HTML alone; it runs last before `build-graph.mjs`. | `vault/pipeline/scripts/cite_hover.py`, `vault/pipeline/skills/Skill.md`, `vault/pipeline/skills/Skill-templates.md` |
| Papers lists | Skill-templates records that the site shows them as a bulleted list (it said two or three columns). | `vault/pipeline/skills/Skill-templates.md` |
| Section name | "Supports Claims" (was "Support Claims"). The vault heading stays "Supports Claim(s)". | `lib/markdown.ts` |

## Follow-up, 2026-12-21: quotes, Paper Showing

| What | Change | Files |
| --- | --- | --- |
| Quotes | Checked all 876 pages: no citation inside quoted text became a superscript. The design check now fails if one does. | `scripts/check-design-rules.mjs`, `vault/pipeline/skills/Skill.md` |
| Section name | An EVD page's "Source" reads "Paper Showing". The vault heading stays "Source". | `lib/markdown.ts` |
| Paper tiles | Papers Claiming, Papers Asking and Paper Showing show one tile per paper (design B): year, title, author and year, venue, all from the source node. | `lib/markdown.ts`, `app/globals.css` |

## Follow-up, 2026-12-21: caveat tiles, plot titles, Refutes Questions

| What | Change | Files |
| --- | --- | --- |
| Paper tiles | A caveat page's Source shows its paper as a tile. The heading stays "Source". | `lib/markdown.ts` |
| Plot titles | A plot with no groups is titled with its metric only; ", one row per finding" is gone. | `components/ClaimResultsPlot.tsx` |
| Section name | A claim page's "Refutes Question(s)" reads "Refutes Questions". | `lib/markdown.ts` |
| Checks | The design check covers all three. | `scripts/check-design-rules.mjs`, `vault/pipeline/skills/Skill.md`, `docs/design/site-design-rules.md` |

## Follow-up, 2026-12-21: hover-only icons, sidebar gap

| What | Change | Files |
| --- | --- | --- |
| Hover-only icons | Copy, Download and Full screen show only on hover or keyboard focus, on every table, synthesis plot and Provenance screenshot. They stay while a format menu is open. Touch screens keep them. | `app/globals.css` |
| Sidebar gap | The gap between the reading column and the sidebar is 7.5rem, 2.5 times the old 3rem. | `components/NodeLayout.tsx` |
| Checks | The design check covers both. | `scripts/check-design-rules.mjs`, `docs/design/site-design-rules.md` |
| Linked nodes | The check marks and crosses are gone. Each type's nodes are grouped by relation under small muted labels (design A). | `components/LinkedNodes.tsx` |

## Follow-up, 2026-12-21: table rules, long tables, Answers Questions

| What | Change | Files |
| --- | --- | --- |
| Table rules | All three APA rules are thin and in one subtle colour, like the old rule under the header. The synthesis plot's rules match. | `app/globals.css`, `components/ClaimResultsPlot.tsx` |
| Long tables | A body table over 8 rows shows its first 8; a chevron under it opens the rest. Full screen, Copy and Download use every row. The synthesis plot is not collapsed. | `components/media-tools.ts`, `app/globals.css` |
| Section name | A claim page's "Refutes Question(s)" reads "Answers Questions". | `lib/markdown.ts` |
| Plot titles | Names and abbreviations keep their capitals: "Cohen's kappa", "F1 score". | `components/ClaimResultsPlot.tsx` |

## Follow-up, 2026-12-21: question groups, slower theme fade

| What | Change | Files |
| --- | --- | --- |
| Question groups | `group_lists.py` now also groups a question's `## Supported By` and `## Refuted By` lists of 6 or more items; on a question page the list ends at the next heading of any level. Opus 5.5 (effort medium, batch API) grouped all 7 such lists, for example QUE-034 Supported By into "Paper claims", "Benchmark performance" and "Component ablations". The other papers' lists under "Also asked in" (QUE-046 "Supported By (Tu et al. 2026)") are not grouped yet. | `vault/pipeline/scripts/group_lists.py`, 7 pages in `vault/sysrev/dgraph/questions` |
| Question rendering | A `#### Label` group heading no longer ends a Supported By block, so a grouped list is not shown as "No claim answers this question yet"; question pages get the small group-heading style, except the other papers' "Supported By (Author Year)" and "Refuted By" headings. | `lib/markdown.ts` |
| Theme fade | The light and dark cross-fade takes 900 ms instead of 300 ms (JP: "3X slower"). | `app/globals.css` |
| Empty question | "No claim answers this question yet" (only QUE-045 today) is shown in the "missing screenshot" box with an empty claim card and a dashed card behind it, drawn for LIVES in the same line style (JP chose option D of four; the others were Lucide, Tabler and Phosphor icons). The dashes are set in CSS because the page's HTML sanitizer drops `stroke-dasharray`. | `lib/markdown.ts`, `app/globals.css`, `docs/design/site-design-rules.md` |

## Follow-up, 2026-12-21: keeping the style in future runs

| What | Change | Files |
| --- | --- | --- |
| Skill.md | Rule 23 lists the site-side style a run must not undo; rules 15 and 20 now match the live section names and the muted group labels. | `vault/pipeline/skills/Skill.md` |
| Design check | Also checks every section name, no hover previews on node links, and the homepage treemap. | `scripts/check-design-rules.mjs` |
| CI | A new "Design check" workflow runs on every pull request and on site-code pushes to main, not only after vault changes. | `.github/workflows/design-check.yml` |
