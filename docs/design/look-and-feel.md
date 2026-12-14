> AI disclosure: written by Claude Opus 5.5 (claude-opus-5-5) on 2026-12-13. Prompt: replicate the current LIVES site look, feel and UX from the code. Output: design tokens, component patterns, page layouts, interaction, accessibility, and writing rules, each value taken from the code.

# LIVES look and feel: a replication guide

This file lists what someone needs to rebuild the current look, feel, and behaviour of the LIVES site. Every value comes from the code at origin/main on 2026-12-13 (after PR #184). The file and the CSS variable or class name sit next to each value. Where the code was unclear, the value is left out.

Stack: Next.js 16, Tailwind v4 (`@import "tailwindcss"` and `@theme inline` in `app/globals.css`), Lucide icons (`lucide-react`).

The type scale and its sources are in `docs/design/readability-rules-2026-12-13.md`; this file does not repeat the reasons given there.

## 1. Design tokens

### 1.1 Theme switching

- The theme is the `data-theme` attribute on `<html>` (`"light"` or `"dark"`). A script in `app/layout.tsx` (`NO_FLASH_THEME_SCRIPT`) sets it before first paint from `localStorage.theme`, or from `prefers-color-scheme` when nothing is stored.
- Dark tokens are defined twice in `app/globals.css`: under `:root[data-theme="dark"]` and under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }`.
- Tailwind's `dark:` variant is redefined with `@custom-variant dark` to follow the same rule (`app/globals.css`, top of file).

### 1.2 Surface, text, border, and accent colours

All in `app/globals.css`. Light values are under `:root`; dark values are the X (Twitter) "Dim" palette with X's purple accent, as the comments in the file state.

| Token | Light | Dark | Use (from the code comments) |
|---|---|---|---|
| `--color-forest` | `#5536c8` | `#ac97ff` | The one accent: links, focus rings, active states. Light value is a darker step of X purple `#7856ff` (links 7.0:1 on the page, 7.6:1 on cards). Dark value is X purple-700. The name is historical. |
| `--color-forest-fill` | same as `--color-forest` | `#7856ff` | Primary button fill in dark mode (X purple-500, white label 4.6:1). Applied by `:root[data-theme="dark"] .bg-forest.text-paper`. |
| `--color-paper` | `#f5f6f2` | `#15202b` | Page background (Dim cellBackground). |
| `--color-ink` | `#17201a` | `#f7f9f9` | Body text (Dim gray1100). |
| `--color-card` | `#ffffff` | `#15202b` | Cards. In dark mode cards share the page colour and are set off by their border. |
| `--color-secondary-surface` | `#ebede6` | `#1e2732` | Tinted boxes (citation box, tab track, Summary callout). |
| `--color-muted-surface` | `#eef0e9` | `#1e2732` | Hover fills, key caps, table header cells, code. |
| `--color-accent-wash` | `#e8e6f3` | `#232849` | 10% (light) or 14% (dark) purple over the page; text selection, Reviewed badge. |
| `--color-muted-ink` | `#5a625b` | `#8b98a5` | Secondary text, labels, ids. |
| `--color-border` | `#d9dcd3` | `#38444d` | Every hairline and card border. |
| `--color-destructive` | `#b91c1c` | `#f47067` | Errors. |
| `--color-card-muted` | `color-mix(in srgb, var(--color-card) 55%, var(--color-secondary-surface))` | same formula | A card nested inside a tinted box. |

Dark-mode status text colours (`@theme inline`, used as `dark:text-dark-*`): `--color-dark-success #57ab5a`, `--color-dark-attention #c69026`, `--color-dark-danger #f47067` (at least 5.7:1 on the navy page, per the comment).

### 1.3 Node type colours (Okabe-Ito based, tuned)

`app/globals.css`. The comment says the set is "Okabe-Ito, tuned so every badge label is 4.5:1 or more (JP, 2026-12-13)". The fill is the same in both themes. The `-fg` variant is the text, icon, and thin-mark colour: darker than the fill in light mode, brighter in dark mode.

| Type | Fill token | Fill | `-fg` light | `-fg` dark |
|---|---|---|---|---|
| QUE (Question) | `--color-node-question` | `#e69f00` | `#8b6000` | `#e69f00` |
| CLM (Claim) | `--color-node-claim` | `#009e73` | `#007757` | `#0fa47b` |
| EVD (Evidence) | `--color-node-evidence` | `#da6101` | `#ab4c01` | `#de731e` |
| CVT (Caveat) | `--color-node-caveat` | `#cc79a7` | `#915676` | `#cc79a7` |
| SRC (Source) | `--color-node-source` | `#0072b2` | `#006dab` | `#4397c6` |

Two more fills exist with no `-fg` step: `--color-node-ep #7f1d1d` and `--color-node-artifact #ce5555`.

Where each step is used (`lib/ui.ts`):

- `NODE_TYPE_DOT_VAR`: graph canvas dots use the fill.
- `NODE_TYPE_ICON_VAR`: every type icon on a chip uses `-fg` ("at least 4.8:1 on the chip in light and dark themes").
- Homepage bar segments use the fill; homepage thin marks (year bars) and the About page graph dots use `-fg` so they reach 3:1 on the page (`components/home/HomeCharts.tsx` `MARK`, `components/about/MiniGraph.tsx` `FILL`).

Graph link colours: `--color-graph-link` `rgba(107, 102, 96, 0.18)` light, `rgba(139, 152, 165, 0.2)` dark; `--color-graph-link-strong` `rgba(107, 102, 96, 0.85)` light, `rgba(139, 152, 165, 0.85)` dark.

### 1.4 Verdict colours (review results)

`app/globals.css` and `VERDICT_VOCAB` in `lib/ui.ts`. Text on these fills is `#1a1410` (`VERDICT_TEXT_ON_BRIGHT`) except Missing and N/A, which use `#ffffff`.

| Token | Light | Dark | Label |
|---|---|---|---|
| `--color-verdict-correct` | `#10b981` | same | Correct (✓) |
| `--color-verdict-edit` | `#f59e0b` | same | Edit (✎) |
| `--color-verdict-edit-major` | `#ea580c` | same | Edit: Major issues |
| `--color-verdict-edit-minor` | `#fbbf24` | same | Edit: Minor issues |
| `--color-verdict-wrong` | `#f43f5e` | same | Wrong (✗) |
| `--color-verdict-missing` | `#7c3aed` | `#ab2bae` | Missing (⟳) |
| `--color-verdict-na` | `var(--color-muted-ink)` | `#5c6e7e` | N/A |

### 1.5 Callout accents

`.callout` in `app/globals.css`: 1 px border, 3 px left border in `--callout-accent`, fill `color-mix(in srgb, var(--callout-accent) 10%, var(--color-card))`, radius `--radius-md`, padding 12 px by 16 px. In dark mode the fill is dropped (`background: var(--color-card)`) and only the left rule carries the colour.

| Class | Light accent | Dark accent |
|---|---|---|
| `.callout` (default) | `var(--color-forest)` | `var(--color-forest)` |
| `.callout-info`, `.callout-note` | `#475569` | `#8b98a5` |
| `.callout-success` | `#047857` | `#57ab5a` |
| `.callout-tip`, `.callout-quote` | `#57534e` | `#8b98a5` |
| `.callout-warning` | `#b45309` | `#c69026` |
| `.callout-danger` | `#b91c1c` | `#f47067` |
| `.callout-question` | `#4338ca` | `#539bf5` |
| `.callout-abstract` | `#0f766e` | `#6bc46d` |
| `.callout-example` | `#0e7490` | `#6cb6ff` |
| `.callout-grounding` | `#6b5b3e` | `#8b98a5` |
| `.callout-summary` (Source pages) | `var(--color-muted-ink)`, fill `--color-secondary-surface`, full column width | same |

Status icons in appraisal tables (`.status-icon`) are one colour, `#57534e` light and `--color-muted-ink` dark; the level is carried by shape and opacity (1, 0.85, 0.7, 0.45), not hue.

### 1.6 Fonts

Loaded from Google Fonts in `app/layout.tsx`; families set in `@theme inline` in `app/globals.css`.

| Role | Token | Stack | Weights loaded |
|---|---|---|---|
| Headings (h1 to h6, `font-heading`) | `--font-heading` | `"Source Serif 4", Georgia, "Times New Roman", serif` | opsz 8..60, 400, 600, 700 |
| Body and interface (`font-body`) | `--font-body` | `Inter, ui-sans-serif, system-ui, -apple-system, sans-serif` | 400, 500, 600, 700 |
| Ids, code, key caps (`.mono`) | `--font-mono` | `"JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, monospace` | 400, 500 |

Base rules (`app/globals.css`): headings use weight 600 and `letter-spacing: -0.015em`; `body` is 17 px, line height 1.5, `font-kerning: normal`, `hyphens: manual`; `<body>` also has `antialiased` (`app/layout.tsx`).

### 1.7 Type scale

`:root` in `app/globals.css`. About a Minor Third (1.2) apart from the 17 px body.

| Role | Token | Value | px | Class |
|---|---|---|---|---|
| Caption: chips, ids, badges, toolbar buttons, table headers, footnotes | `--fs-caption` | `0.875rem` | 14 | Tailwind `text-xs` (redefined to 14 px, line height 1.5) |
| Secondary: notes, metadata | `--fs-secondary` | `0.9375rem` | 15 | Tailwind `text-sm` (redefined to 15 px, line height 1.55) |
| Body | `--fs-body` | `1.0625rem` | 17 | `body` |
| h3 | `--fs-h3` | `1.25rem` | 20 | `.type-h3` |
| h2 | `--fs-h2` | `1.5rem` | 24 | `.type-h2` |
| Page title, phones | `--fs-title` | `1.75rem` | 28 | `.type-title` |
| Page title, 640 px and wider | `--fs-title-wide` | `2rem` | 32 | `.type-title` |
| Side-panel heading (Review this node, Linked nodes) | `--fs-body` | | 17 | `.type-panel` (heading face, line height 1.35) |
| Group label in a panel | `--fs-caption` | | 14 | `.type-label` (Inter, 600, muted ink) |

Line heights: `--lh-heading 1.25`, `--lh-snug 1.45`, `--lh-text 1.6` (article text, `.prose-node`). `.type-title` uses 1.2.

Line length: `--measure: 40rem` (about 70 characters of 17 px Inter). Paragraphs, lists, quotes, plain callouts, and closed fold-out bars in `.prose-node` are capped at `--measure`; `.section-note` at 38em. Tables and figures use the full column.

Display sizes outside the scale, set inline with Tailwind arbitrary values:

| Where | Size | File |
|---|---|---|
| Homepage research question (h1) | 30 px, 42 px from `sm`; line height 1.12; tracking -0.02em; `text-balance` | `components/home/HomeCharts.tsx` |
| Homepage counts | 34 px heading face, `tabular-nums` | `components/home/HomeCharts.tsx` |
| About research question (h1) | 34 px, 50 px from `sm`, 60 px from `lg`; line height 1.06; tracking -0.03em | `components/about/AboutV1.tsx` |
| About counts | 44 px, 56 px from `sm` (Sources count 34 px) | `components/about/AboutV1.tsx` |
| About step titles and miniature title | 19 px heading face | `components/about/AboutV1.tsx`, `components/about/shared.tsx` |

### 1.8 Spacing scale

`:root` in `app/globals.css`: 4 px base.

| Token | Value | px |
|---|---|---|
| `--space-1` | `0.25rem` | 4 |
| `--space-2` | `0.5rem` | 8 |
| `--space-3` | `0.75rem` | 12 |
| `--space-4` | `1rem` | 16 |
| `--space-5` | `1.5rem` | 24 |
| `--space-6` | `2rem` | 32 |
| `--space-7` | `3rem` | 48 |

Proximity rules stated in the comments:

- A heading sits 12 px (`--space-3`) above its text; paragraphs are 16 px apart (`--space-4`); an open section ends 32 px (`--space-6`) before the next divider.
- Top-level article sections have a 1 px top border, 16 px padding, and 32 px bottom padding when open (`.prose-node > .accordion-section`).
- List items are 8 px apart; a nested list starts 4 px under its item; items that contain paragraphs or nested lists are 12 px apart.
- Table cells are 8 px by 12 px (`.prose-node th, td`); a bold label line above a table sits 8 px above it.
- Methods fields on Source pages are 24 px apart, label to text 4 px, text to sub-points 8 px, sub-points 4 px apart.

### 1.9 Radius

`@theme inline` in `app/globals.css`: `--radius-sm 0.3rem`, `--radius-md 0.4rem`, `--radius-lg 0.5rem`, `--radius-full 9999px`. Chips, toggles, key-cap ends, EVD tabs, and the camera button are fully round (`rounded-full` or `border-radius: 9999px`). Cards use `rounded-lg`; the help panel uses `rounded-2xl`; the phone bottom sheet uses `rounded-t-xl`.

### 1.10 Shadows

Few, and only on things that float above the page.

| Element | Shadow | File |
|---|---|---|
| Table and figure menus, node-link tooltips (`a[data-tip]`) | `0 6px 18px rgba(0, 0, 0, 0.15)` | `app/globals.css` (`.media-menu-list`, `a[data-tip]::after`) |
| Citation hover card (`.cite:hover::after`) | `0 4px 12px rgba(0, 0, 0, 0.12)` | `app/globals.css` |
| Selected EVD tab | `0 0 0 1px var(--color-border)` (a ring, not a drop shadow) | `app/globals.css` (`.evd-tab[aria-selected="true"]`) |
| Contents tab / contents panel | `shadow-sm` / `shadow-lg` | `components/SourceToc.tsx` |
| Help button / help panel | `shadow-lg` / `shadow-xl` | `components/HelpLauncher.tsx` |
| Node sidebar as phone bottom sheet | `shadow-2xl` | `components/NodeLayout.tsx` |
| Graph overlay buttons / their tooltips | `shadow-sm` / `shadow-md` | `components/GraphExplorer.tsx` |

### 1.11 Page frame and breakpoints

- Content column: `mx-auto max-w-6xl px-4 sm:px-6` (72rem, 16 px side padding, 24 px from `sm`), used by the header, footer, homepage, About page, and node pages.
- Header (`components/Header.tsx`): 56 px tall (`h-14`), bottom border, page background. The logo (Lucide `Turtle` in `text-forest` plus "LIVES" in the heading face) is pinned left; from 1280 px the nav and buttons sit in a centred 72rem column (`min-[1280px]:grid-cols-[minmax(max-content,1fr)_minmax(0,72rem)_minmax(0,1fr)]`). Nav links: Graph, List, Synthesis, Review, Contribute, About, each with an icon, 15 px muted text, 40 px apart. Below 1280 px they are in `MobileNav`. Icon buttons are 44 by 44 px (`h-11 w-11`).
- Footer (`components/Footer.tsx`): top border, 15 px muted text, a description on the left and links in a three-row grid on the right. Hidden on the graph page (`body:has(main.graph-page) > footer { display: none; }`).
- Breakpoints used: `sm` 640 px (title size, side padding), `lg` 64rem (node sidebar, contents tab, graph panel), 1280 px (header nav).

## 2. Component patterns

### 2.1 Node type chips: coloured icon on a neutral chip

`components/NodeTypeBadge.tsx`, `components/NodeTypeIcon.tsx`, `lib/ui.ts`.

- One neutral style for every type: `NODE_TYPE_CHIP_CLASS = "border border-border bg-card text-ink"`, `rounded-full`, 14 px (`text-xs`), `font-semibold`, padding 8 px by 2 px.
- The icon carries the type colour (`NODE_TYPE_ICON_VAR`, the `-fg` step). The label is always shown beside it.
- Icons: Lucide, 14 px, stroke width 2. QUE `CircleHelp`, CLM `Scale`, EVD `FileSearch`, CVT `TriangleAlert`, SRC `BookOpen`.
- Labels: singular `NODE_TYPE_LABELS` (Question, Claim, Evidence, Caveat, Source) or plural `NODE_TYPE_PLURAL` (Questions, Claims, Evidence, Caveats, Sources).
- Optional segments, each split off by a left hairline: the node id (`.mono`, muted, `font-medium`), a count (muted; shown in parentheses when a key cap follows, so it is not read as the key), and a key cap.
- Order of types everywhere: QUE, CLM, EVD, CVT, SRC (`NODE_TYPE_ORDER`, `lib/data-shared.ts`).

Status badge beside it (`components/StatusBadge.tsx`): `rounded-full border px-2 py-0.5 text-xs font-semibold`. "Initial AI draft" uses muted surface and muted ink; "Reviewed" uses `bg-accent-wash text-forest border-forest/30`.

### 2.2 Key caps (Kbd)

`components/Kbd.tsx`, `lib/ui.ts`.

- `KBD_CLASS = "mono rounded border border-border bg-muted-surface px-1.5 py-0.5 text-xs font-normal text-muted-ink"`, modelled on the ⌘K hint of the Search button.
- On a chip or pill the key cap is the right end of the shape: `CHIP_KEY_CLASS` makes it a half-round cap flush with the edge (no radius on the left, full radius on the right, left hairline only, no outer border).
- `useModKey()` shows "⌘" on Apple devices and "Ctrl" elsewhere (the server renders "⌘").
- Key caps on controls are `aria-hidden`; the control itself carries `aria-keyshortcuts`.

### 2.3 Page toggles: Show Quality Signals (Q) and Show Citation (C)

`components/CollapsibleSignalBlock.tsx`, `components/SourceCitation.tsx`, row in `app/nodes/[id]/page.tsx`.

- Both are pill buttons in one row under the title: `rounded-full border border-border bg-card py-1 pl-2 pr-0 text-xs text-ink/80`, hover `border-forest/50`. Each starts with a 10 to 12 px chevron that turns 180 degrees when open, and ends with a key cap (`Q`, `C`).
- The label is static text that flips: "Show Quality Signals" / "Hide Quality Signals", "Show Citation" / "Hide Citation". The category summary for Quality Signals is only in the `aria-label`.
- Each button has `data-page-key` (`q`, `c`); `components/NodePageShortcuts.tsx` clicks and focuses the button when that key is pressed.
- The panel each opens takes its own full-width line below the row (`order-last w-full`).
- Show Quality Signals appears on SRC and EVD pages only. The citation box is `rounded-md bg-secondary-surface`, 15 px text capped at 36em, with a copy button at the top right; print always shows it.
- The Quality signals panel (`components/QualitySignalsTable.tsx`) is laid out as a ruled panel: a 3 px rule opens it, a 1 px rule separates categories, hairlines separate rows, categories run in two columns from `sm`. Each row has a 7 px tone dot in its own column and its status in words (116 px column).

### 2.4 Right sidebar

`components/NodeLayout.tsx`, `components/LinkedNodes.tsx`, `components/QualitySignalDetail.tsx`.

- Default content: the "Review this node" box (a `<details>`, closed by default, `components/ReviewWidget.tsx`) and the Linked nodes box, 32 px apart (`space-y-8`).
- Grid from `lg`: `grid-cols-[minmax(0,1fr)_var(--rail-w)]`, 48 px column gap (`gap-x-12`). Below `lg` the sidebar content stacks under the article.
- Width: minimum 256 px (`MIN`), and never so wide that the reading column drops under 448 px (`READING_MIN`). Saved in `localStorage["lives-rail-width"]`. While a screenshot is open it widens to at least 480 px.
- Resize handle: a 12 px strip on the sidebar's left edge (`role="separator"`, `aria-orientation="vertical"`), showing a 2 px line on hover (`bg-ink/30`) and in the accent on focus or drag. Drag to resize; double-click resets to 256 px; Left and Right arrows change it by 32 px; Home and End go to the maximum and minimum.
- Quality signal rows open it: the whole row takes a click and the row name is a button (dotted underline). The open row is tinted `bg-forest/20` with a 3 px inset accent bar on its left (`shadow-[inset_3px_0_0_var(--color-forest)]`).
- The panel has a sticky header (17 px `.type-panel` title, close button with an X icon and an `Esc` key cap), then "Rating: status" with the tone dot, the description, the detail, the matching appraisal table row in a card, and "Full tables" as closed `<details>` with right padding so the last column clears an overlay scrollbar.
- Every justification starts closed (`Justification` in `components/QualitySignalDetail.tsx`), and so do each rater's screenshot (a one-line button) and each verifier's reasoning.
- Grounding screenshots from camera buttons open here, titled "Screenshot: ..." with the caption fields stacked (`.shot-panel`), and full screen, copy, and download tools under the image.
- Links to the appraisal tables or their rows (`#quality-signals`, `#quality-appraisal`, `#tripod-llm-reporting`, `#qa-...`) open the sidebar on that table, open every enclosing `<details>`, mark the row (`tr.rail-target`, 14% accent tint), and scroll the sidebar only.
- Scrollbar: `.panel-scroll`, 6 px, round thumb at 55% muted ink, no track.
- Below `lg` the panel is a modal bottom sheet: fixed to the bottom, up to 85dvh, `rounded-t-xl`, top border, `shadow-2xl`, a 30% black backdrop, Tab kept inside, page scroll locked.
- Closing returns focus to the row or link that opened the panel.

Linked nodes box (`components/LinkedNodes.tsx`): heading "Linked nodes (n)" in `.type-panel` with a bottom border; one `<details>` row per type in QUE, CLM, EVD, CVT, SRC order, each a plural type chip ending in key cap 1 to 5 and a 12 px chevron that turns 90 degrees. Open rows list `ID Title` (id in mono, muted) with the relation in muted text beneath. The relation "Mentions" is not printed.

### 2.5 Left contents tab (graph-shaped)

`components/SourceToc.tsx`.

- From `lg` only, fixed at the left edge (`left-0 top-28`).
- The handle is a 20 px glyph of five dots joined by lines (a small discourse graph), in a card with a border on three sides and `rounded-r-md`. It is a button with `aria-label="Contents"` and `title="On this page"`. There is no rotated or vertical word.
- Hover or keyboard focus slides in a 176 px (`w-44`) panel, "On this page", listing h2 and h3 sections (h3 indented 12 px) with a left hairline, 15 px muted links. It slides away when the pointer leaves or focus goes elsewhere (150 ms; no transition with reduced motion). The hidden panel lets clicks through to the page.
- The list ends with "About this node".

### 2.6 Provenance tabs (Paraphrased Quote / Original Quote / Original Screenshot)

`lib/markdown.ts` (`evidenceSwitch`, `questionSwitches`), `components/NodeArticle.tsx` (`setupEvidenceSwitches`), `app/globals.css` (`.evd-tabs`, `.evd-tab`).

- Every EVD, CLM, QUE and CVT page (JP, 2026-12-14): one section headed "Provenance", always three panels: Paraphrased Quote (the node's own wording, default), Original Quote (the blockquotes), Original Screenshot (the grounding screenshots). A panel with nothing in it is left out.
- QUE pages: Question | Original Quote | Original Screenshot; each "Also asked in ..." section gets Original Quote | Original Screenshot. A quote under an alternate wording is labelled with that wording.
- Look: a segmented pill control. Track `rounded-full`, 1 px border, `--color-secondary-surface` fill, 2 px padding and gap. Tabs 14 px, weight 600, muted ink; the selected tab has the card fill, ink text, and a 1 px border ring.
- Behaviour: WAI-ARIA tabs. Left and Right arrows wrap around; Home and End jump to the ends. A link to an id inside a hidden panel switches to that tab.
- Without JavaScript all panels show, stacked; print shows all panels and hides the tabs.

### 2.7 Camera buttons (grounding screenshots)

`components/NodeArticle.tsx` (`attachGroundingCameras`), `app/globals.css` (`.grounding-cam-btn`).

- Each grounding screenshot box becomes a round 28 by 28 px button with a 15 px camera icon: 1 px border, card fill, muted ink; hover gives an accent border and ink icon.
- It is placed at the end of the node line the box follows (list item, paragraph, or last line of a quote or note box). When the box follows a table or anything else, the button goes right after its section heading.
- Clicking opens the screenshot in the right sidebar. The original box stays in the page, hidden, and is shown when printing (the camera is hidden in print).

### 2.8 Tables

`app/globals.css`, `components/NodeArticle.tsx`.

- Article tables: 15 px text, line height `--lh-snug`, 1 px borders on every cell, header cells on `--color-muted-surface` at 14 px weight 600. A table is as wide as its content, never wider than the reading column, and scrolls sideways inside its box (`.media-table`, `.media-scroll`). It never extends into the sidebar column (`9dac0527`).
- A table toolbar (full screen, copy, download) shows on hover or keyboard focus on pointer devices, placed on the label line above the table; touch screens always show it.
- SRC Tools table: the "N prompts reported" disclosure is added as the last row of the Methods Tools table, with Type "Prompts" (`movePromptsIntoTools`). With no Tools table it goes at the end of Methods under a bold "Prompts" label.
- SRC layout B (default on Source pages; `markLayout` reads `?layout=a|b|c` and falls back to `b`): applies from Methods to the end of the article, inside a container query of at least 44rem.
  - Methods fields and Evidence items flow into two equal columns, 32 px apart, each item with a top hairline and 12 px top padding.
  - Each Methods field is a block: its bold label (15 px) on its own line, 4 px above its text; fields are 24 px apart.
  - A single Methods field spans both columns, capped at `--measure`.
  - Claims and Caveats sections sit side by side when adjacent, each a list of ruled rows.
  - Below 44rem the page is one column.
- On Source pages, Evidence findings with no evidence page are gathered into one closed list, "N more findings without an evidence page".

### 2.9 Superscript citations

`app/globals.css` (`.prose-node .cite`).

- Markup in the node text: `<span class="cite" data-cite="...">n</span>` after the words it supports.
- Look: `vertical-align: super`, size `max(12px, 0.7em)`, line height 0, muted ink, help cursor.
- Hover shows the `data-cite` text (section and page) in a card above: 14 px, card fill, 1 px border, 6 px radius, `0 4px 12px rgba(0, 0, 0, 0.12)` shadow.

### 2.10 The ? help launcher

`components/HelpLauncher.tsx`, `components/KeyboardShortcuts.tsx`.

- A 44 px round button fixed at the bottom right (`bottom-4 right-4`) of every page: accent fill, paper-coloured `CircleHelp` icon, `shadow-lg`, grows to 105% on hover. On hover a label card reads "Help" with a `?` key cap. `title="Help (?)"`.
- The panel: up to 22rem wide, `rounded-2xl`, card fill, `shadow-xl`, three pill tabs (FAQ, Shortcuts, Contact), and a round close button.
  - FAQ starts with a tip for the current page type, then four `<details>` answers.
  - Shortcuts lists only the "Anywhere" keys plus the keys of the current page.
  - Contact builds a `mailto:` link; the reader's own email app sends it.
- On the graph page at desktop widths the panel takes the width of the right filter panel, so it never covers the graph. In full screen it is rendered inside the full-screen element. It closes when the reader goes to another page.

### 2.11 Other recurring patterns

- Accordion sections (`.accordion-section`, `app/globals.css`): native `<details>`; the chevron is an 8 px CSS-drawn corner in a fixed gutter 1.05rem left of the heading, so headings and text share one left edge. Focus ring 2 px accent, 3 px offset.
- "About this node" (`components/AboutNode.tsx`): one muted 15 px line at the end of every node page, after a top border: AI draft (models, date, status), Created, Updated, Properties, References, separated by " · ". AI draft, Properties, and References are dotted-underline buttons that open their content below the line.
- Primary button: `rounded-md bg-forest px-4 py-2 font-medium text-paper`, hover 90% opacity. Secondary button: `rounded-md border border-border px-4 py-2`, hover muted surface (`components/home/shared.tsx`).
- Mermaid diagrams: bordered figure with "Fit to view" and "Full screen" buttons; the diagram itself is a full-screen toggle; full screen defaults to Fit to view (`components/NodeArticle.tsx`).

## 3. Layout rules per page type

### 3.1 Homepage

`app/page.tsx`, `components/home/HomeCharts.tsx`, `components/home/home-data.ts`. Static page; `main` is `max-w-6xl`, 48 px top, 96 px bottom.

1. The project's research question as the h1 ("How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?"), up to `max-w-4xl`; "cost-effectively" never breaks at its hyphen (`QuestionText`). Under it, "Explore the graph" (primary) and "Browse all nodes" (secondary), 28 px down.
2. "What we know now" (`.type-h2`), a 15 px muted line ("Evidence backs claims, claims answer questions, and caveats qualify evidence."), then the stacked bar: 16 px tall, full width, segments in QUE, CLM, EVD, CVT, SRC order sized by count (`flexGrow`), 3 px gaps, 3 px radius, node fill colours.
3. Under the bar, the five counts: two columns on phones, five from `sm`. Each is a link to `/nodes?type=...` with a 3 px left border in the type fill, the number at 34 px in the heading face, and the lowercase plural with its `-fg` icon at 15 px.
4. Sources by year: a borderless bar chart the full width of the bar above, 96 px tall, no title. Each year bar is in the SRC `-fg` colour with its count above and its year below (12 px, `tabular-nums`), on a baseline in `ink/60`. Bars reach at most 70% of the height. Years that are not four digits are left out. The chart has `role="img"` and an `aria-label` listing every year and count.
5. "Claims with the most supporting evidence": the top 6 claims (`getBestSupportedClaims(6)`) as cards, two columns from `md`, 12 px gaps. Each card: `rounded-lg border bg-card p-4`, hover border `forest/40`; a mono rank number (14 px) on the left, then "Claim CLM-xxx" with the CLM icon (14 px muted) and the title (`font-medium`).

### 3.2 About page

`app/about/page.tsx`, `components/about/AboutV1.tsx`, `components/about/MiniGraph.tsx`, `components/about/shared.tsx`.

1. Header: two columns from `lg` (1.15fr and 1fr, 56 px gap). Left: the research question as h1, a 17 px line on what LIVES is (max 32rem), and next links (Explore the graph as a button; Browse all nodes, Review status, Contribute as underlined accent links). Right: the mini graph.
2. Mini graph of one real claim, framed by its source:
   - SVG, viewBox 600 by 340. The SRC is drawn as a frame around everything else: an 18 px-radius rectangle stroked in SRC `-fg` at 1.75, labelled "Source SRC-xxx" on its lower edge.
   - Columns left to right: Caveats (x 70), Evidence (x 250), Claim (x 430), Question (x 550), each labelled at 13 px with its coloured icon.
   - Dot radii: QUE 17, CLM 15, SRC 14, EVD 11, CVT 9. Dots are filled in `-fg` colours with a 2.5 px page-coloured outline.
   - Edges are cubic curves in muted ink, 1.25 wide.
   - Hover or focus on a dot rings it in the accent, darkens its edges, dims the rest to 0.18 (edges) and 0.3 (dots), and shows a 13 px card with type, id, and title.
   - On load, edges draw in (0.7 s) and dots appear (0.4 s) in the order SRC, EVD, CLM, QUE, CVT, unless reduced motion is set.
3. "One claim, read from the paper up": four steps in a row from `lg` (stacked on phones), SRC, EVD, CLM, QUE, joined by "is quoted in", "supports", "answers". Each step has a 3 px bar in its type colour (left on phones, top on wide screens), type and id at 14 px, a 19 px heading-face title link, and a 14 px muted note.
4. "The five kinds of page, counted": a counted structure diagram framed by Sources. A `rounded-2xl` box with a 1.75 px border in SRC `-fg`, with the Sources count (34 px) and label set into its top edge. Inside: Caveats, Evidence, Claims, Questions counts (44 or 56 px) joined by arrows labelled "qualify", "support", "answer" with link counts (13 px muted). Every number links to its list. Below, a closed "What each kind of page means" list of the five chips with one-sentence definitions.
5. "How to read a page": an annotated page drawing. An outline-only miniature of a real EVD page (browser dots, path, chip, status, title, Show Quality Signals pill with Q, the three tabs, the finding, a Linked nodes column) with four numbered markers: 24 px accent circles with 12 px numbers and a page-coloured ring. Hover or focus on a marker shows its note in a 256 px card (13 px). The same four notes are listed beside the drawing.
6. "Methods and tools" as a closed `<details>` at the end.

### 3.3 Node pages (shared frame)

`app/nodes/[id]/page.tsx`. `main` has 40 px vertical padding and the `max-w-6xl` column; inside it `NodeLayout` gives the reading column plus the right sidebar.

Top to bottom in the reading column:

1. Chip row: type chip with id, status badge, and a "Rating n" pill when there is a rating.
2. Title: h1 `.type-title`, up to `max-w-3xl`. SRC pages show the APA title, not the citekey.
3. CLM only: Weighted Evidence bar (`components/ClaimTruthValue.tsx`). CVT only: severity and caveat type pills (`components/CaveatMeta.tsx`).
4. Toggle row: Show Citation (when the node has citation data), Show Quality Signals (SRC and EVD only).
5. The article (`.prose-node`), 32 px below.
6. "About this node" line.

The left contents tab is fixed outside the column. Which sections start open is set per type by `OPEN_SECTIONS` in `lib/markdown.ts`; the rest start closed. A link to a section or to anything inside one opens every closed section around it.

| Type | Sections open at first | Page-specific layout |
|---|---|---|
| QUE | Question, Supported By | Question / Original Quote / Original Screenshot tabs; "Also asked in ..." sections get Original Quote / Original Screenshot. Help tip: "Supported By lists the claims that answer this question, with their evidence." |
| CLM | Claim, Snippet: Quote(s) & Screenshots, Supporting Evidence, Refuting Evidence | Weighted Evidence under the title. Vault H3 sections are shown as H2s (`promoteSectionH3s`). |
| EVD | Provenance | Paraphrased Quote / Original Quote / Original Screenshot tabs. The parent source's prompts are inserted after the Procedure entry. The parent source's appraisal tables open in the sidebar, and links to them are rewritten to open the sidebar. |
| CVT | Caveat, Supporting Quote, Applies To | Severity and type pills under the title. |
| SRC | none | Summary callout in the secondary surface, full column width. Quality signals, Quality appraisal, and TRIPOD-LLM tables leave the article for the sidebar (print keeps them at the end). Layout B from Methods on. Prompts as a row of the Tools table. Unlinked findings gathered into one closed list. |

### 3.4 Graph explorer

`app/graph/page.tsx`, `components/GraphExplorer.tsx`.

- Full page: `main.graph-page` is `calc(100dvh - 57px)` tall with no scrolling; the footer is hidden; the visible title is removed (an `sr-only` h1 "Discourse graph" is kept).
- From `lg`: three columns, the canvas, a 9 px splitter, and the side panel (`--panel-w`). The splitter is a hairline that widens to 3 px in `forest/60` on hover. Panel width defaults to 280 px, ranges from 220 to 560 px, is saved in `localStorage["graph:panelWidth"]`, and changes by 16 px per arrow key (48 px with Shift).
- Below `lg`: the panel is hidden behind a "Filters" pill at the top left of the canvas and opens over the canvas.
- Side panel: borderless, page background, one control per row in three groups split by dividers:
  1. Node type chips. No fill; the icon in its `-fg` colour, so the chips are the colour key; plural label; key cap 1 to 5. A hidden type has a dashed border and grey icon and text, with `aria-pressed`.
  2. "Quality Signals" (Q) and "Evaluation Tasks" (E) checkbox dropdowns, which expand inline and turn accent-filled with "(n on)" when active, plus the curation status select (S).
  3. "Reset filters" (R).
- Shift-click on a dot replaces the filters with a preview: a "Back to filters" link with an `Esc` key cap, the type chip, and the focused title.
- Canvas:
  - Dots are circles filled with the type fill (`NODE_TYPE_DOT_VAR`), radius `4 + min(10, sqrt(degree) * 1.6)`.
  - Links are 0.5 wide (1.4 when touching the highlighted node), with arrows 3 long at the target end.
  - Non-neighbours of a highlighted node drop to 30% opacity.
  - Labels are 13 px (14 px for the hovered or selected node) at every zoom, in the body font, cut to 40 characters, placed on the first free side (right, left, bottom, top) or skipped when every side collides.
- Overlay buttons at the bottom right of the canvas: Fit to view (`F`) and Full screen (`⇧F`), 32 px tall, with tooltips on hover and keyboard focus.
- An `sr-only` live region announces the node and edge counts.

## 4. Interaction and keyboard rules

`components/KeyboardShortcuts.tsx` binds no keys itself: it is the list shown in the help panel (`sectionsFor`). The keys are bound in the files named below, and each binding matches the list.

Keys are ignored while typing in a field, while ⌘, Ctrl, or Alt is pressed, or while a modal dialog is open (`shouldIgnoreShortcut` in `components/Kbd.tsx`). Checkboxes and buttons do not block letter keys.

| Key | Where | Action | Bound in |
|---|---|---|---|
| ⌘K / Ctrl K | Anywhere | Search nodes | `components/SearchPalette.tsx` |
| ? | Anywhere | Open or close Help | `components/HelpLauncher.tsx` |
| Esc | Anywhere | Close dialog or preview (help panel, search, node sidebar, graph preview, or filter panel) | `HelpLauncher.tsx`, `SearchPalette.tsx`, `NodeLayout.tsx`, `GraphExplorer.tsx` |
| 1 to 5 | Node pages | Open or close linked Questions, Claims, Evidence, Caveats, Sources | `components/NodePageShortcuts.tsx` |
| Q | Node pages | Show or hide Quality Signals | `NodePageShortcuts.tsx` via `data-page-key="q"` |
| C | Node pages | Show or hide citation | `NodePageShortcuts.tsx` via `data-page-key="c"` |
| F | Graph | Fit to view | `GraphExplorer.tsx` |
| Shift F | Graph | Full screen | `GraphExplorer.tsx` |
| R | Graph | Reset filters | `GraphExplorer.tsx` |
| Q | Graph | Show or hide the Quality Signals filter list | `GraphExplorer.tsx` |
| E | Graph | Show or hide the Evaluation Tasks filter list | `GraphExplorer.tsx` |
| S | Graph | Go to Curation status | `GraphExplorer.tsx` |
| 1 to 5 | Graph | Show or hide Questions, Claims, Evidence, Caveats, Sources | `GraphExplorer.tsx` |
| Click | Graph | Open a node's page | `GraphExplorer.tsx` (`onNodeClick`) |
| ⌘ or Ctrl click | Graph | Open in a new tab | `GraphExplorer.tsx` |
| Shift click | Graph | Preview it in the side panel | `GraphExplorer.tsx` |

Keys inside widgets (not in the help list):

- EVD and QUE tabs: Left and Right arrows (wrapping), Home, End (`components/NodeArticle.tsx`).
- Node sidebar handle: Left widens, Right narrows (32 px), Home maximum, End minimum, double-click resets (`components/NodeLayout.tsx`).
- Graph splitter: Left widens, Right narrows (16 px, 48 px with Shift), Home maximum, End minimum (`components/GraphExplorer.tsx`).
- Search palette: Up and Down move the highlight, Enter opens, Tab stays inside the dialog (`components/SearchPalette.tsx`).

Other interaction rules from the code:

- Focus goes to what just appeared and goes back when it closes. Opening the node sidebar focuses its close button; closing returns focus to the trigger. Opening a graph preview focuses its title; "Back to filters" returns focus to the type chips.
- Most article sections start closed; deep links open what they need.
- Hover-only content is also reachable by keyboard focus: the contents tab, graph tooltips, About markers, and mini graph dots.
- Graph and page settings that a reader changes (sidebar width, graph panel width, theme) persist in `localStorage`.
- `/graph` is never prefetched (it loads about 4 MB of graph data): `prefetch={false}` on every link to it.

## 5. Accessibility rules

- Contrast targets stated in the code comments:
  - Accent links 7.0:1 on the page and 7.6:1 on cards (light).
  - White on the dark button fill 4.6:1.
  - Node badge labels 4.5:1 or more.
  - Chip icons at least 4.8:1 on the chip.
  - Dark status words at least 5.7:1.
  - Verdict labels 4.5:1 (dark text on bright fills).
  - Thin chart marks and About graph dots at least 3:1 on the page (`-fg` colours).
- Focus: every interactive element gets `outline: 2px solid var(--color-forest); outline-offset: 2px` on `:focus-visible` (`app/globals.css`, `:where(a, button, summary, select, input, textarea, [tabindex])`). Components repeat this with `focus-visible:outline-2 focus-visible:outline-forest`.
- Skip link: "Skip to main content", visible on focus at the top left (`app/layout.tsx`); every page's `main` has `id="main-content"` and `tabIndex={-1}`.
- Text size:
  - The type tokens set 14 px as the smallest size (`--fs-caption`, `text-xs`).
  - The hard minimum is 12 px: citation markers use `max(12px, 0.7em)` with the comment "Never under 12 px (JP's rule)".
  - Places that use 12 or 13 px on purpose: homepage year chart labels (12 px), About marker numbers and miniature labels (12 px), About verbs, link counts, mini graph labels, tooltips, and captions (13 px), and graph canvas labels (13 px; 14 px when hovered or selected).
- No rotated or vertical text anywhere (`components/SourceToc.tsx`: "No vertical or rotated text anywhere on the site (JP, 2026-12-13)"). The contents handle is a glyph, not a rotated word. Chevrons and icons may rotate; text may not.
- Reduced motion (`app/globals.css`): with `prefers-reduced-motion: reduce`, animations and transitions are cut to 0.01 ms and smooth scrolling is off. The About page draw-in animations only run under `prefers-reduced-motion: no-preference`. The contents panel adds `motion-reduce:transition-none`.
- Colour is never the only signal: node types always show an icon and a label; quality rows show the status in words next to the tone dot; hidden graph type chips use a dashed border as well as grey; appraisal status icons differ by shape.
- Click targets: header icon buttons are 44 by 44 px (`h-11 w-11`), as is the help button.
- ARIA patterns in use: tabs (EVD and QUE switch, help panel), `role="separator"` with `aria-valuenow` for both resize handles, `aria-expanded` and `aria-controls` on toggles, `aria-pressed` on type chips and quality rows, `aria-keyshortcuts` on every control with a key, `role="dialog"` with `aria-modal` for the phone sheet, `role="tooltip"` with `aria-describedby` for About markers and graph overlay buttons.
- Print: the citation, all EVD tab panels, the grounding boxes, and the three appraisal tables print; tabs, camera buttons, and the help launcher do not.

## 6. Writing rules for site copy

Only rules that the readability rules doc (`docs/design/readability-rules-2026-12-13.md`), the code comments, or the commits in PRs #140 to #185 state.

- Use the Oxford comma in all site copy, including the research question ("How accurately, quickly, and cost-effectively ...") and node titles (`09b8b979`, `c099af6d`).
- Show the words for node types to readers, not the abbreviations: chips read Question, Claim, Evidence, Caveat, Source (`lib/ui.ts`). Section notes in node text have QUE, CLM, EVD, CVT, SRC spelled out as words by `expandTypeAbbreviations` in `lib/markdown.ts`. Ids keep their prefix (CLM-146).
- Emphasis uses size and weight only. Do not add capitals, underline, or italic for emphasis, and avoid letter-spaced capitals (readability rule 15). Bold inside plain paragraphs is shown at normal weight (`.prose-node p strong`); bold stays for field labels, headings, and quotes.
- No emoji in headings or the table of contents (`injectHeadingIds` in `lib/markdown.ts`, JP 2026-12-07).
- Headings are in sentence case ("What we know now", "One claim, read from the paper up", "How to read a page"). Named controls and tabs are in Title Case ("Show Quality Signals", "Show Citation", "Revised Quote", "Original Screenshot", "Evaluation Tasks"), as written in the code.
- Button labels stay short and fixed ("Show Quality Signals" / "Hide Quality Signals"); longer context goes in the `aria-label` (`components/CollapsibleSignalBlock.tsx`).
- Name the key on the control it presses, as a key cap, and put any count next to a key cap in parentheses so it is not read as the key (`0bb4813b`).
- Cut text that does not help the reader: the graph page has no visible title (`d50ba2ff`), the homepage dropped its review-status paragraph (`bea417bc`), the year chart has no title (`d2ff5423`), and the relation "Mentions" is not printed (`components/LinkedNodes.tsx`).
- Tense by node type: EVD text in the past tense, CLM text in the present tense (definitions in `components/about/shared.tsx`).
- Numbers use en-US thousands separators (`fmt` in `components/home/home-data.ts`).
- US spelling in reader-facing help text ("colors", `40ca19bc`).
- Keep running text to about 70 characters a line (`--measure`), with headings clearly larger than the level below (readability rules 4 and 8).

JP's writing rules (stated by JP for all LIVES text, 2026-12-13; they are not enforced in code):

- Plain, literal words that name the actual thing. No metaphors.
- The Oxford comma in every list of three or more.
- No em dashes; use a colon, a comma, or parentheses.
- Never use these words: hold, holding, held, quiet, quietly, silent, silently, honest, gloss, gate, noise, and "moves" as a verb for "changes".
- EVD statements in the past tense; CLM statements in the general present tense.
- Name node types with their abbreviations and ids in project documents (QUE, EVD, CLM, CVT, SRC); on the site, readers see the words (see above).

Open item: the site title in `app/layout.tsx` still uses an em dash. No general sentence-case rule for every label was found in the docs or commits.


### Additions (JP, 2026-12-14)
- Section heading "Provenance" (was "Provenance: Quotes"); per-paper sections on QUE pages read "Provenance: <Author> et al. <Year>" and start closed.
- Links to other nodes in page bodies use body-text colour, never underlined; purple only on hover or focus.
- QUE "Key Papers Asking Question": papers listed in two or three columns inside the Info: Papers box.
- /review: the seven verdicts appear once, as filter buttons with meaning and count.
- /nodes (List): no intro text, no count; chips, status, Cards | Table and Sort on one row.
- /about: no caption under the header drawing; no divider above Methods and tools.
