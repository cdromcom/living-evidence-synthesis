[Overview](../../README.md) | [Look and feel](look-and-feel.md) | [Readability rules](readability-rules-2026-12-13.md) | **Site design rules**

---

# Site design rules for the LIVES web app

A short rule list for anyone, person or coding agent, who changes the site code. It collects the decisions of the
design review of 2026-12-20 (see `DESIGN-LOG.md` at the repository root for what changed and why) so that later
passes do not undo them. Where a rule and older notes disagree, this file wins; where JP says otherwise, JP wins.

## Colour

- **One colour, one meaning.** The five node types keep their Okabe–Ito colours everywhere: question amber
  `--color-node-question`, claim green, evidence orange, caveat pink, source blue (tokens in `app/globals.css`).
  Never reuse a type colour for anything else (for example amber for "rare" on the Prompts page, which is now a
  hollow square), and never colour evidence red.
- **The one accent is the purple `--color-forest`.** It marks focus, the active state, the primary button and a link
  under the pointer. Nothing else is purple.
- **Ratings carry no traffic-light colours in tables.** The Quality table's 410 rows use a level mark (○ low
  concern, ◐ some concern, ● high concern, – not addressed or not applicable) beside the words, and a light wash of
  the accent purple that deepens with concern (none, 8%, 18%; `TONE_WASH` in `EvidenceQualityTable.tsx`). Never green,
  amber and red.
- **Dark mode is not optional.** Every new surface uses the tokens (`bg-paper`, `bg-card`, `text-ink`,
  `text-muted-ink`, `border-border`), not hex values. Embedded apps get the theme too: the Synthesis canvas is sent
  `?theme=` and a `lives:theme` message (`components/SynthesisCanvas.tsx`).

## Links

- **Links are quiet** (JP, 2026-12-20: "a cleaner, subtle look"). In text they are the body colour with no
  underline; the purple and an underline appear on hover and keyboard focus. Use the `link-quiet` class (or rely on
  `.prose-node a` inside rendered node pages). Do not add `text-forest` or `underline` to a link.
- There is no "Underline links" switch, in the footer or anywhere else (JP, 2026-12-20: "I don't want it anywhere").
  Do not add one back.
- Calls to action are buttons, not coloured links: `btn-quiet` for a secondary action, the filled purple button for
  the one primary action on a page.

## Type and size

- The type scale is in `:root` in `app/globals.css` (`--fs-caption` 15 px up to `--fs-title-wide` 36 px) and
  Tailwind's `text-xs`, `text-sm` and `text-base` are mapped to it (15, 16, 18 px). Use those, not pixel sizes
  (`text-[13px]`), so the whole site scales from one place. Nothing on the site is smaller than 15 px.
- Body text runs at most `--measure` (42 rem, about 70 characters). Mono is for IDs and code only, never for prose.

## Numbers and charts

- **Lead with the number.** An evidence page shows its headline result as a stat (`KeyResultStat`), read from the
  first sentence of its `## Evidence` section; a claim page draws all its evidence on one axis
  (`ClaimResultsPlot`). The pipeline writes that first sentence as "metric = value (95% CI low to high)"
  (Skill.md, rule 4 of the design-review rules).
- **A default is not a measurement.** Never draw a bar, percentage or score for a value nobody set: Weighted
  Evidence shows "Not rated yet" until `TruthValueRatedBy` is filled.
- Time axes are even: a year with no data gets a zero bar. The home chart starts at `REVIEW_START_YEAR` (2023).
- Every chart is usable without a mouse: bars are buttons with a spoken label, hover cards also open on focus and
  close with Escape, and a dot plot is a real table underneath.

## Data on the page

- Only sources from 2023 onward appear anywhere on the site (`REVIEW_START_YEAR`). The build refuses an older SRC
  page.
- A link to a node ID never ends in a bare 404: retired IDs have their own page (`components/RetiredNodePage.tsx`),
  and the 404 page offers search and ways back in.
- Live review verdicts are counted against current nodes only; verdicts on retired IDs are reported separately and
  never moved onto a new node.
- A badge or count must agree with every other place that shows the same thing (the node page's "Checked" pill and
  the Review page's "Human-checked so far" both count live verdicts).

## Keyboard and help

- Single-key shortcuts must not collide with typing: they fire only when focus is not in a field.
- Keyboard hints may show at every width (JP, 2026-12-20). The type chips' 1 to 5 hints stay as they are.
- The help button sits bottom right; on pages with their own bottom-right controls (Graph, Synthesis) it moves up
  above them (`.lives-help` rules at the end of `app/globals.css`).

## Before you merge a design change

1. Check the page in light and dark mode, at 1440 px and at 390 px wide.
2. Tab through it: every control is reachable, visible on focus, and has a name.
3. Search the diff for hex colours, `text-forest` on links, and pixel font sizes.
4. Add a dated line to `DESIGN-LOG.md`.

## Toolbars

- Controls in one toolbar share a height and a shape: pills of `h-9` (chips, menus, segmented toggles such as
  Cards/Table). A segmented toggle is a pill with pill segments inside, never a square box (JP, 2026-12-20).
- On All nodes, the Cards/Table toggle and the sort menu sit at the right end of the filter row, flush with the
  chips. There is no Clear filters button (JP, 2026-12-21). Below `lg` the toggle is icon-only so the row fits. Keep
  menu labels short ("Sort: Links").
- Details about one item on a chart open in a hover card beside that item, not in a line under the chart
  (JP, 2026-12-21). Node links in text stay the exception: no previews.

## The pipeline page

- `/pipeline` is built from `lib/pipeline-stages.ts`, not from `vault/Welcome.md`. No Mermaid diagrams and no long
  prose on the site (JP, 2026-12-20: "elegant, modern, interactive, condensed"). When the pipeline in
  `vault/pipeline/skills/Skill.md` changes, update `lib/pipeline-stages.ts` in the same pull request.

## Reading pages

- No headline effect-size box on evidence pages (JP, 2026-12-20). Numbers live in the Evidence text and in the
  claim's synthesis plot.
- Node links show only the node's words. IDs, pipeline keys (E-F1, C-C2a) and Primary/Secondary tiers are hidden
  (`.dg-prefix`, for screen readers only; `lib/dgLabel.ts`). Links show **no hover preview** of any kind, not even a
  `title` (JP, 2026-12-20: "Users can always click the links"). Any new list of node links uses `splitTier()`.
- A section lists each linked node once (`dedupeNodeLinks`).
- Linked nodes in the rail are grouped by relation under small muted labels ("Supports", "Refutes"), with no mark
  on each line (JP, 2026-12-21, design A). Nodes linked only by a mention come last, with no label.
- A question's Paraphrased Quote tab shows the question once. Other wordings ("Also stated as") appear only as the
  label of their own quote in the Original Quote tab, and a wording that repeats the question gets no label
  (JP, 2026-12-21).
- Statuses are "AI draft" and "Human validated", nothing else.
- No divider line directly under a section heading.
- A claim's results are a synthesis plot (`ClaimResultsPlot`, the only plot of its kind): one dot and
  interval per evidence item, one panel per metric, no pooled estimate. Title "Synthesis plot: k = N EVDs, metric"
  with the metric in lower case, for screen readers only. Each panel has a **short visible title in lower case except names and abbreviations ("Cohen's kappa", "F1 score"), never
  italic**, naming the metric and the grouping rule ("weighted kappa, grouped by prompt"); a panel with no groups names
  only the metric ("cohen's kappa") (JP, 2026-12-21). No "Figure" label, no note, no axis-label footer: the metric is in the title and in each
  dot's hover note, which stacks value, interval, metric and stance on separate lines. A rule above the rows and one
  below, none between rows; the tick labels sit below the bottom rule. Type follows Butterick's Practical Typography:
  true minus signs, an en dash for ranges, tabular figures.
- **Never italicize a title or heading** anywhere on LIVES (JP, 2026-12-21). Italics are for quotes only. Rows that share a condition prefix ("Maximal prompt: ...") are
  grouped under a small heading and drop the prefix. Labels are the full statement, never shortened or cut off: one line where there
  is room, wrapped where there isn't, stacked above the dot on a phone.
- **No scrolling inside Weighted Evidence tables or plots, ever** (JP, 2026-12-21), neither vertical nor horizontal,
  at any screen size. No `overflow` scroll container and no `max-height` on them; fit the content to the container. No value column, no footer, no line across a
  row; the value, stance and interval meaning show on hover or focus of the dot.
- The footer's Discourse graph link has the same network icon as Graph in the menu.
- Icon arrays use paper outlines, shaded or not, in a fixed order across rows, with hover that names the item.

## Section names

- Readers see "Papers Claiming", "Papers Asking", "Support Questions", "Answers Questions" (a claim page's Refutes Question(s), JP 2026-12-21),
  "Supports Claims" and "Refute Claims" (JP, 2026-12-21); an EVD page's "Source" reads "Paper Showing"; a caveat page keeps "Source". The vault
  headings stay as they are.
- A citation inside quoted text stays as the authors wrote it, in brackets; only citations outside quotations become
  superscripts (JP, 2026-12-21).

## Citations

- The conversion runs on every node page of every type (QUE, CLM, EVD, CVT, SRC) and leaves alone only link targets
  and titles, inline code, HTML and the words inside a quotation. `npm run check:design` runs the same conversion on
  every node and fails if a bracketed citation still shows in running text.

- Every citation is a superscript number with the citation on hover (`<span class="cite" data-cite="...">`), never
  "(Author et al. 2026, p. 5)" or "(Table 2, p. 4)" in the text (JP, 2026-12-21). `superscriptCitations()` in
  `lib/markdown.ts` converts bracketed author-year citations and locators outside quotes and headings, so the vault can
  keep either form.

## Layout

- Group labels (the `#### ` headings from group_lists.py, and the synthesis plot's group rows) are sentence case in a
  muted colour at the size of the ID chip (`--text-xs`), upright, no small caps (JP, 2026-12-21).
- No new sentences or paragraphs on the site without Jay's approval: propose the exact words and wait (JP,
  2026-12-21). The homepage has no line under "What we know now" and no sources-by-year chart; the node counts are a
  treemap.
- The synthesis plot's short title sits in the toolbar row, its foot level with the bottom edge of the Copy, Download
  and Full screen squares, just above the top rule.
- Body tables follow APA 7th edition: no vertical lines or cell borders, no shaded header, and three thin rules in one
  subtle colour (`--apa-rule`): above the header, under it, and under the last row (JP, 2026-12-21). The synthesis
  plot's rules match. A body table over 8 rows shows its first 8 until the reader opens it with the chevron under it.
- Papers Claiming, Papers Asking, Paper Showing and a caveat page's Source show one tile per paper in a grid (design B, JP 2026-12-21): the
  year, the title, the author and year, and the venue, all from the source node, with no other words.
- A node with no screenshot shows a drawn "missing screenshot" placeholder (a torn photo, drawn for LIVES), in larger
  text, not a line of small grey text.

- Table columns fit their contents: narrow columns (type, ID, status, counts) shrink to their widest cell and never
  wrap a badge; the title column takes the rest. A column holding only small numbers is centred, header included, in
  the node list, the Quality table and every table figure (JP, 2026-12-21).
- The Quality page is titled "Quality". Its concern key is a vertical list, at body size, in the left margin beside the
  table (above it on narrow screens), never a line across the top.

- Source pages have no horizontal rule after Caveats. Papers Claiming and Papers Asking list the paper links bare, with
  no Info box.

- Long lists of linked nodes are grouped by subtype under small italic headings (`group_lists.py`).
- A question with no claim shows the "missing screenshot" box with an empty claim card drawn for LIVES (`NO_CLAIM_SVG` in `lib/markdown.ts`) and the words "No claim answers this question yet".
- **Methods tables need no title** unless a table and its title are copied from the source PDF or the notes
  (JP, 2026-12-20).
- **Superscript citation markers take the text colour** around them, never a muted gray (JP, 2026-12-20).

- One column for every section of a node page, from Methods down, and for lists of papers (JP, 2026-12-21: no
  multi-column sections anywhere). The old `?layout=a|b|c` experiments stay available only by URL for comparison.

## Media buttons

- Only one Copy or Download format menu is open at a time on a page; opening one closes the others.
- Full screen has a solid page background (`--color-paper`), never see-through.

- Every table, screenshot and plot has the same buttons, in this order: Copy, Download, Full screen. Icons only, each
  with an `aria-label` and a `title` naming it (`components/media-tools.ts`; plots use `PlotMedia`).
- Copy, Download and Full screen show only on hover or keyboard focus, on every table, plot and screenshot (JP, 2026-12-21).
- The gap between the reading column and the sidebar is 7.5rem (JP, 2026-12-21).
