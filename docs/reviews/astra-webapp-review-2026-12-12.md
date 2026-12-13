> **AI disclosure.** Review written by GPT-6.3 Astra (OpenAI, `gpt-6.3-astra`, Batch API, reasoning effort medium) on 2026-12-12 from 81 code files and 29 screenshots of the live site. Spot checks, the human test list and the suggestions at the end were written by Claude Opus 5.5 (Claude Code) the same day. Prompt: `/private/tmp/claude-501/s/496616026450/scratchpad/astra_review/system.txt`. Nothing in the code was changed.

# LIVES web app review by GPT-6.3 Astra (2026-12-12)

## Spot checks by Claude (7 of 29 findings)

| Finding | Checked against | Result |
|---|---|---|
| A1 three reporting scales | `lib/scales.ts` 153-155 (0-33/34-66/67-100%), `components/GraphExplorer.tsx` 256-272 (<60/60-79/>=80%), `lib/qualitySignalDetail.ts` 118 (<50/50-74/>=75%) | Confirmed |
| A3 hidden correction still sent | `components/ReviewWidget.tsx` 52-55 (`patch` keeps `proposed`), 97 (`proposed: en.proposed`) | Confirmed |
| A4 no delete button | Line 263 promises "change or delete your reviews at any time"; no delete call in the widget, panel or `lib/reviews.ts` | Confirmed |
| A5 "Source papers reviewed" | `app/page.tsx` 14 and 64 | Confirmed (wording) |
| A6 counts edges, not distinct EVD | `lib/data.ts` 665-680: counts every `supports` edge into a CLM, no check that the source is EVD, no de-duplication | Confirmed in code; size of the effect not measured |
| A13 200-row limit | `components/LiveReviewPanel.tsx` 25 | Confirmed |
| A15 white graph buttons in dark mode | `components/GraphExplorer.tsx` 1150 and 1174 (`bg-white`) | Confirmed |

Astra's line numbers are often wrong: for A6 it cited `lib/data.ts` 490-515, but the function is at 665-680. Search for the named function or text instead of trusting the line numbers.

## Findings

Line numbers are relative to the beginning of each supplied file, with ranges identifying the relevant implementation. Image numbers refer to the order in the question.

### 1. Bugs and data correctness

| ID | Category | Severity | Sureness | Effort | Where | Problem | Suggested change |
|---|---|---|---|---|---|---|---|
| A1 | Bug | High | High | Medium | `lib/scales.ts:135–155`; `components/GraphExplorer.tsx:205–245`; `lib/qualitySignalDetail.ts:76–106`; image 23, Transparency column | Three different sets of thresholds define low, moderate and high reporting compliance, so a finding can receive contradictory interpretations across the site. | Define one approved classification function and use it in the graph, tooltips, quality table, drawer and data-generation process; add boundary tests. |
| A2 | Bug | High | High | Medium | `components/ReviewWidget.tsx:27–113`; `components/LiveReviewPanel.tsx:12–39` | Review requests can complete out of order, and reviewer-specific form state is not explicitly reset when the authenticated user changes. | Scope the form and fetched data to the current user and node, discard stale responses, and reset consent and unsaved entries whenever that identity changes. |
| A3 | Bug | High | High | Small | `components/ReviewWidget.tsx:43–112, 183–253`; `lib/review-categories.ts:133–161` | A proposed correction remains in the form state after changing from an Edit verdict to another verdict and can still be saved or included in a GitHub issue despite being invisible. | Clear the proposed correction when leaving an Edit verdict, or exclude it from both submission paths unless the current verdict requires it. |
| A4 | Bug | High | High | Medium | `components/ReviewWidget.tsx:209–271`; `supabase/schema.sql:34–54`; `lib/reviews.ts:12–50` | The privacy notice promises that reviewers can delete their reviews at any time, but the supplied interface provides no deletion action. | Add a confirmed Delete verdict action for the user's own reviews and refresh the displayed results; explain separately that deleting a review does not remove a GitHub issue. |
| A5 | Bug | High | High | Small | `app/page.tsx:7–20, 56–93`; `lib/data.ts:480–516`; images 7 and 26 | The homepage calls source papers “reviewed” and presents “Best-supported claims” without showing that all 184 claims are initial AI drafts and all 36 sources are marked “Test, not validated.” | Change the source description to “Source papers included,” label the ranking as a count of supporting evidence links, and show the relevant review status prominently. |
| A6 | Bug | Medium | High | Small | `lib/data.ts:490–515`; `app/page.tsx:56–65` | The homepage says it ranks claims by distinct Evidence nodes, but `getBestSupportedClaims()` counts support edges without checking the source node type or deduplicating its ID. | Collect a `Set` of EVD IDs for each claim and rank by its size; separately consider displaying the number of distinct source papers. |
| A7 | Bug | Medium | High | Small | `components/GraphExplorer.tsx:420–490, 535–580`; `components/SearchPalette.tsx:50–65` | Selecting a search result on the graph relaxes type and status filters but not trust-signal or evaluative-task filters, so the preview can refer to a node that is absent from the graph. | Check whether the selected node passes every active filter, then clear conflicting filters or offer a visible “Reveal in graph” action. |
| A8 | Bug | Medium | High | Medium | `components/GraphExplorer.tsx:123–245, 420–461`; `components/TopBadges.tsx:453–527`; `app/quality/page.tsx:11–24` | The graph evaluates paper-level trust signals on each node's own tags, while Evidence pages and the quality table inherit many of those signals from the parent Source. | Resolve signal scope through a shared helper so filtering for a paper-level property includes the corresponding Evidence nodes when appropriate. |
| A9 | Bug | Medium | High | Small | `components/EvidenceQualityTable.tsx:14–23, 66–100`; image 23, Transparency column | Quality-table sorting groups values by colour category and then compares text alphabetically, which is not a reliable numeric ordering for percentages and scores and puts missing values first in descending order. | Give numeric cells a numeric sort value, preserve an explicit ordinal rank for categorical judgments, and keep missing values last in both directions. |
| A10 | Bug | Medium | High | Small | `components/EvidenceQualityTable.tsx:66–79`; `app/quality/page.tsx:21–36`; images 23–24, filter field | “Filter by evidence or source” searches only the evidence title and Source ID, not the Evidence ID, source title or authors. | Include those fields in the search index and give the field an example of an accepted search term. |
| A11 | Bug | Medium | High | Medium | `components/ContributeForm.tsx:65–85, 255–296`; `components/NodePicker.tsx:25–39`; `lib/node-markdown.ts:102–139`; `app/api/contribute/route.ts:30–78` | The contribution form allows multiple Sources for one Evidence node even though the file generator silently uses only the first, and the server does not enforce the required relationships. | Make the Source picker single-select for Evidence and validate the number, existence and type of required relationships before creating a draft. |
| A12 | Bug | Medium | High | Small | `lib/reviews.ts:22–50`; `components/LiveReviewPanel.tsx:45–81` | If loading the review view fails and the fallback query also fails, the fallback returns an empty list with no error, making a database problem look like an absence of reviews. | Return the fallback error to the UI and provide a retry action; distinguish a successful empty result from a failed request. |
| A13 | Bug | Medium | High | Small | `components/LiveReviewPanel.tsx:19–55, 65–84` | Dashboard verdict counts are calculated from at most 200 recent review rows, but the interface does not tell reviewers that the totals are limited. | Label the counts as covering the latest 200 submissions or fetch complete aggregate counts separately from the paginated review list. |

### 2. Accessibility

| ID | Category | Severity | Sureness | Effort | Where | Problem | Suggested change |
|---|---|---|---|---|---|---|---|
| A14 | Accessibility | Medium | High | Small | `app/globals.css:32–63, 248–261, 525–549`; image 13, Methods Context, grounding screenshot and AI-use callouts | Several callout titles and icons use fixed dark colours against dark backgrounds, making them exceptionally difficult to read in dark mode. | Introduce theme-aware callout foreground colours separately from the decorative backgrounds and borders; check normal text against WCAG's 4.5:1 contrast requirement. |
| A15 | Accessibility | Medium | High | Small | `components/GraphExplorer.tsx:820–915`; image 3, bottom-right corner of graph | The graph's two canvas controls have white backgrounds and nearly white icons in dark mode. | Replace `bg-white` with a themed surface and use a foreground colour with at least 3:1 contrast for the icons. |
| A16 | Accessibility | Medium | High | Medium | `components/SearchPalette.tsx:22–53, 81–128` | The search dialog declares itself modal but does not contain keyboard focus or return focus to the invoking control when it closes. | Use a native modal dialog or implement focus containment and restoration; add a visible close button and keyboard navigation through results. |
| A17 | Accessibility | Medium | High | Medium | `components/media-tools.ts:145–190`; `app/globals.css:576–605` | The full-screen table and image overlay receives no initial focus, has no accessible name, and allows keyboard focus to remain behind it. | Give the dialog a name, focus its Close button when opened, contain Tab navigation, and restore focus when closed. |
| A18 | Accessibility | Medium | High | Small | `components/NodesExplorer.tsx:53–108`; `components/EvidenceQualityTable.tsx:127–171`; `components/GraphExplorer.tsx:680–751`; `components/NodePicker.tsx:40–80` | Several search fields and status selectors lack associated labels, and node-type toggle buttons do not expose whether they are selected. | Add associated labels or accessible names, use `aria-pressed` for type filters, and expose the current sort direction on sortable table headers. |
| A19 | Accessibility | Medium | High | Small | `lib/markdown.ts:94–134`; `components/media-tools.ts:22–34` | Quality and reporting assessments can be rendered as an `aria-hidden` SVG inside a span with only a `title`, and exporting them as Markdown loses their status entirely because the cell has no text content. | Include a visually hidden textual assessment in every icon cell, keeping the SVG decorative; use that text when exporting. |
| A20 | Accessibility | Low | High | Small | `components/CollapsibleSignalBlock.tsx:24–43`; `components/ScaleTooltip.tsx:38–94`; images 14–15, Show Quality Signals button | The quality disclosure does not expose its expanded state, and some scale explanations depend on hovering over non-focusable elements. | Add `aria-expanded` and `aria-controls` to the disclosure and provide a keyboard- and touch-operable way to open each scale explanation. |

### 3. Performance

| ID | Category | Severity | Sureness | Effort | Where | Problem | Suggested change |
|---|---|---|---|---|---|---|---|
| A21 | Performance | Medium | High | Medium | `components/Header.tsx:1–8, 50–72`; `components/SearchPalette.tsx:1–23`; `lib/data.ts:1–42` | The global search component imports the full generated graph, including every node's Markdown and extras, into a client component mounted on every route. | Generate a compact search index containing only IDs, types, display titles and searchable tags; load it when search is first requested or during idle time. |
| A22 | Performance | Medium | High | Small | `lib/data.ts:29–54`; `components/NodesExplorer.tsx:26–53, 107–132` | Every displayed node calculates its degree by scanning the entire edge array, and sorting by connections repeats that scan inside the sort comparator. | Build a degree map once when the graph is loaded, or calculate degree in the build process and include it in the compact list data. |
| A23 | Performance | Medium | High | Medium | `components/NodesExplorer.tsx:105–137`; `components/EvidenceQualityTable.tsx:232–310`; images 18–19 and 23–24 | The nodes browser renders all 913 cards and the quality page renders all 410 rows immediately, even though readers initially see only a small fraction. | Start with accessible pagination or incremental loading, preserve filters and position when returning from a node, and keep exports based on the complete filtered dataset. |
| A24 | Performance | Medium | High | Medium | `components/GraphExplorer.tsx:68–79, 469–532, 580–683` | The graph repeatedly reads CSS through `getComputedStyle()` during canvas drawing and checks candidate label positions against every recorded dot and edge, which becomes expensive when zoomed in. | Cache the resolved palette when the theme changes, ignore off-screen obstacles, and use a spatial index or screen-space grid for label collision checks if profiling confirms the bottleneck. |

### 4. Visual and layout problems

| ID | Category | Severity | Sureness | Effort | Where | Problem | Suggested change |
|---|---|---|---|---|---|---|---|
| A25 | Layout | Medium | High | Medium | Images 3–5, centre of graph; `components/GraphExplorer.tsx:353–380, 563–584, 787–823` | The initial graph view reduces most nodes to tiny, tightly packed dots with no readable labels, particularly on mobile, where the drawing occupies a small part of a very tall canvas. | Give readers a useful starting view, such as labelled source clusters or a selected question with its neighbourhood, and provide explicit zoom controls alongside Fit to view. |
| A26 | Layout | Medium | High | Medium | Image 24, right edge of quality table; image 27, curation-status table; `components/EvidenceQualityTable.tsx:235–253`; `app/review/page.tsx:28–37` | Mobile tables cut off columns and headings without a clear visual indication that additional information is available horizontally. | Add a visible horizontal-scroll cue and keep the identifying first column visible while scrolling; the small review matrix could instead stack statuses on narrow screens. |
| A27 | Layout | Low | High | Small | Images 11, 12, 14 and 17, right-hand Inbound and Outbound lists; `components/EdgeGroup.tsx:27–51` | Related-node titles are truncated after only a few words, making links such as “Models also out…” difficult to distinguish. | Allow two or three lines per title or provide an accessible full-title preview on focus and hover. |

### 5. Code clarity and maintainability

| ID | Category | Severity | Sureness | Effort | Where | Problem | Suggested change |
|---|---|---|---|---|---|---|---|
| A28 | Code clarity | Low | High | Medium | `components/TopBadges.tsx:75–455, 520–560, 735–900`; `components/ChipRows.tsx:1–27` | The active quality table is maintained alongside a large inactive chip implementation, with separate badge components and presentation logic that still have to be understood when changing signals. | Remove the inactive implementation once the table is accepted, retaining it in version control, and extract shared signal definitions into one module. |
| A29 | Code clarity | Low | High | Small | `app/nodes/page.tsx:5–23`; `app/quality/page.tsx:24–35`; `app/prompts/page.tsx:5–33`; `lib/data.ts:1–8`; images 18, 21 and 26 | Public descriptions refer to Evidence Pattern nodes and to 27 sources as the entire corpus, while the current type definition has five node types and the dashboard lists 36 Sources. | Remove references to unsupported types and describe the prompt analysis as a 27-paper subset, deriving counts from the relevant dataset wherever possible. |

## High-severity findings in detail

### A1 — Reporting compliance has contradictory definitions

This is the first issue I would fix because it affects researchers' interpretation of the evidence rather than just their experience of the website.

The supplied implementations describe three substantially different scales:

| Implementation | Low | Moderate | High |
|---|---:|---:|---:|
| `lib/scales.ts` — reporting tooltip | 0–33% | 34–66% | 67–100% |
| `components/GraphExplorer.tsx` — reporting filter labels | Below 60% | 60–79% | 80% and above |
| `lib/qualitySignalDetail.ts` — fallback drawer calculation | Below 50% | 50–74% | 75% and above |

These are not merely different ways of labelling the same categories.

Image 23 shows **77% (High)** for “A matched example offered a small gain.” That agrees with the drawer's fallback thresholds but contradicts the graph's “high reporting — ≥80%” label. The same screenshot shows **69% (Moderate)**, which contradicts the tooltip's high category beginning at 67%.

The supplied code also reads pre-existing classifications from the generated data. Consequently, changing only the visible labels may leave the underlying classifications inconsistent.

**Recommended fix:** Have the research team approve one scale, document whether it applies to a paper or an individual finding, implement it centrally, and check the generated classifications against it. Include tests immediately below, at and above every threshold. If different scales are scientifically intentional, name and explain them separately.

### A2 — Reviewer state can become stale or belong to another session

`ReviewWidget` combines several pieces of state that belong to a particular reviewer and node: fetched reviews, selected categories, unsaved corrections, notes, consent and confirmation messages.

The `refresh()` function starts an asynchronous request and applies its result without checking whether the node or authenticated reviewer is still the same when it finishes. The effect also returns immediately when there is no session, without clearing the existing state.

The user-specific `is_mine` flag makes this more consequential than a stale list. The form uses that flag to decide which verdict and correction to prefill. A reviewer switching accounts in the same tab could encounter the previous account's unsaved entries or an incorrect prefilled state. The review dashboard has a similar unguarded request pattern.

This does **not** establish that Supabase row-level security is failing. The issue is the application's handling of information it has already loaded into browser memory.

**Recommended fix:** Make the widget's state belong to a specific `(user ID, node ID)` pair. Reset or remount the form when either changes, and ignore requests that are no longer current. Apply the same request-lifetime handling to the dashboard.

### A3 — Invisible corrections can still be submitted

This issue is directly visible in the form's state handling.

The proposed correction textarea appears when the verdict is Edit, Edit: Major issues, or Edit: Minor issues. Changing the verdict updates only the `verdict` property. It does not remove the correction already stored in `proposed`.

When the reviewer subsequently submits, the code still sends:

```ts
proposed: en.proposed || null
```

The GitHub issue draft also includes any non-empty proposed correction, irrespective of the final verdict.

A reviewer can therefore choose Edit, write a correction, reconsider and select Correct, then submit a review containing a correction that was no longer visible. This undermines the accuracy of the review record and can unintentionally disclose discarded text through the GitHub workflow.

**Recommended fix:** Apply one shared rule to both submission paths: a proposed correction is included only for an Edit verdict. If retaining a draft temporarily makes switching options easier, keep it separate from the data that will actually be submitted.

### A4 — The privacy notice promises a deletion control that does not exist

The review privacy notice says:

> You can change or delete your reviews at any time.

Updating works through the existing upsert operation. The database schema also defines an appropriate delete-own policy. However, there is no corresponding Delete action in `ReviewWidget`, `LiveReviewPanel` or the supplied review-loading helper.

This distinction matters because reviewers may include detailed criticism of papers, potentially sensitive observations, and proposed changes. They agree to the privacy notice before submitting.

The GitHub issue workflow needs separate treatment as well. A GitHub issue is not the same record as a pseudonymous Supabase review. The link sends the prepared text to GitHub, where it may be published under the reviewer's GitHub identity.

**Recommended fix:** Provide a Delete action alongside each of the user's saved verdicts, with a clear confirmation and success or failure message. Make the privacy notice directly readable without depending on a tooltip. Explain the separate GitHub publication and identity implications before opening the issue draft.

### A5 — The homepage overstates the review status of the corpus

The homepage is likely to be the entry point for researchers who have never used LIVES before. Its wording currently conveys more certainty than the status dashboard supports.

Images 7 and 26 show the following:

| Node type | Count | Status shown on Review page |
|---|---:|---|
| Question | 50 | Initial AI draft |
| Claim | 184 | Initial AI draft |
| Evidence | 410 | Initial AI draft |
| Caveat | 233 | Initial AI draft |
| Source | 36 | Test, not validated |

The homepage nevertheless describes the 36 sources as “Source papers reviewed.” Its ranked claims appear without their curation status, and the heading “Best-supported claims” can easily be understood as a judgment of scientific strength.

Even if the calculation counted distinct Evidence nodes perfectly, 18 observations extracted from the same paper would not represent 18 independent studies. The ranking also does not incorporate the validity assessments, contrary evidence or caveats available elsewhere on the site.

I would retain the ranking, but make its meaning explicit:

| Current wording | Suggested wording |
|---|---|
| Source papers reviewed | Source papers included |
| Best-supported claims | Claims with the most supporting evidence links |
| Ranked by number of distinct Evidence nodes citing support. | Ranked by supporting observations, not by study quality or independent replication. |

I would also put a short, data-driven status notice beneath the main question, before the two navigation buttons:

> **Review in progress.** This collection contains AI-drafted findings that have not yet completed human review. Check the source paper before relying on a finding. [View review status]

As reviewed records become available, the wording should update from the actual curation matrix rather than remaining hard-coded. This is a small interface change with a substantial benefit to research integrity.

## Checks for a human (JP)

Tick each one. Use a test account for anything that saves or submits. "Expected" is what you should see if Astra is right that the problem exists.

| Done | ID | What to do in the browser | If Astra is right you will see |
|---|---|---|---|
| [ ] | A1 | Open /quality, find "A matched example offered a small gain" (77%). Hover its reporting value, open the EVD page and expand Quality Signals, then look at the graph's reporting filter labels. | 77% called High in one place, while the graph says High starts at 80% |
| [ ] | A3 | On any node, choose Edit, type "TEST-DISCARD" as a correction, switch to Correct, click the GitHub issue button (do not submit the issue). | "TEST-DISCARD" appears in the GitHub issue draft |
| [ ] | A4 | Sign in, look at a review you saved. | No Delete button, although the privacy note promises one |
| [ ] | A5 | Open the home page signed out. | "Source papers reviewed" while /review says Sources are "Test, not validated" |
| [ ] | A6 | Click the top claim on the home page (CLM-096, "18 EVD"), count its distinct supporting EVD ids. | A count below 18 |
| [ ] | A7 | On /graph pick an Evaluative task filter, then Cmd+K and choose a node that filter hides. | Preview panel shows a node that is not on the canvas |
| [ ] | A9 | On /quality sort Transparency both ways. | Percentages out of numeric order, blanks at the top |
| [ ] | A10 | Type EVD-222, then an author surname, in the /quality filter. | No results for either |
| [ ] | A11 | On /contribute choose Evidence and try to pick two Sources (do not submit). | Two Sources allowed |
| [ ] | A14 | Dark mode, open /nodes/EVD-222, read the Methods Context and AI-use callout titles. | Titles hard to read |
| [ ] | A15 | Dark mode, /graph, look at the two buttons at the bottom right of the canvas. | White boxes with faint icons |
| [ ] | A16 | Press Cmd+K, then Tab several times. | Focus leaves the search box and goes to the page behind |
| [ ] | A17 | On /nodes/EVD-222 open a table's Full screen with the keyboard, press Tab. | Focus stays behind the overlay |
| [ ] | A23 | Open /nodes on your phone and type in the search box. | Slow typing and a very long page |
| [ ] | A25 | Open /graph on your phone and try to open a specific node. | Hard without many pinches |
| [ ] | A26 | Open /quality on your phone and scroll the table sideways. | No hint that more columns exist; row label scrolls away |

Not for a quick browser check (need a test database or code profiling): A2, A8, A12, A13, A21, A22, A24, A19, A28, A29.

## Suggestions by Claude

1. **Fix first, small effort:** A3 (clear the correction when the verdict is not Edit), A15 (theme colour for the two graph buttons), A5 and A6 (home page wording and a distinct-EVD count). These are confirmed in the code and each is a few lines.
2. **Decide before fixing A1.** The three reporting scales need one rule from you: which thresholds are correct, and whether they apply to a paper or a finding. The code change is then small; the data may also need regenerating.
3. **A4 needs a choice:** add a Delete button (the database already allows deleting your own review), or change the privacy note so it does not promise one. Adding the button is the better fix.
4. **Accessibility group (A14 to A20):** worth one pull request together; they share the same test steps.
5. **Performance (A21 to A24):** measure before changing anything. A21 (search loads the whole graph on every page) is the most likely real cost.
6. **Leave for later:** A25 (new graph start view) and A28 (remove the old chip code) are larger design or clean-up jobs.
7. **Next Astra run:** ask it to quote the code it cites, so the line numbers can be checked automatically.
