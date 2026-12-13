> **AI disclosure.** Written by Claude Opus 5.5 (a Claude Code subagent) on 2026-12-13. Prompt, in one sentence: "Improve visual hierarchy and readability (no small text) on the LIVES web app using the design, typography and interface books stored on JP's Mac, and record each rule applied with its source and page." Output: this list of rules, each tied to the change made on the site; the numbers in the last section come from a Playwright measurement script run in Brave on the production build before and after the change.

# Readability and hierarchy rules (2026-12-13)

This builds on the earlier pass in PR #150 (info callouts, spelled-out node types, 22 px section headings, the purple accent, an 11 px floor, link text). Page numbers are PDF page numbers.

## Sources read

| Short name | File | Used for |
|---|---|---|
| Dannaway | `~/Zotero/storage/V26BX825/Dannaway - Quick and practical UI design guidelines to design.pdf` | type scale, text size, line height, line length, hierarchy, spacing |
| CRAP handout | `~/Downloads/Academic/Reference/CRAP (or PARC) Graphic Design Principles.pdf` (summary of Robin Williams, *The Non-Designer's Design Book*) | contrast, repetition, alignment, proximity |
| Evergreen | `~/Downloads/Academic/Reference/Data-Viz-Checklist-2024-1.pdf` | text hierarchy in graphics, graph labels |
| Few | `~/Downloads/Academic/Reference/Effectively Communicating Numbers.pdf` | label data directly, quiet secondary elements |
| Agrawala et al. 2011 | `~/Zotero/storage/28JVE9KT/Agrawala et al_2011_Design principles for visual communication.pdf` | emphasize what matters, de-emphasize the rest |
| Typography exercise | `~/Documents/imac-legacy-papers/academic-papers/CombinedTypographyExercise.pdf` | examples of what not to do (image-only PDF, read as pictures) |
| Tufte | `~/Zotero/storage/26YMCUHV/cognitive_style_of_powerpoint_tufte.pdf` | shallow hierarchy, content over decoration (image-only PDF, read as pictures) |

The Williams book itself (`~/Downloads/book-non-designers-design.pdf`) is not on the Mac any more; a Spotlight search for it and for other design or typography books (Butterick, Bringhurst, Lupton, Refactoring UI, Lidwell) found nothing else, so the repetition rules below come from the CRAP handout, which summarises Williams.

## The type scale

One size per role, about a Minor Third (1.2) apart, set as CSS variables in `app/globals.css` and used through shared classes rather than one-off sizes.

| Role | Before | After | Where it is set |
|---|---|---|---|
| Smallest text (chips, ids, badges, toolbar buttons, table headers, footnotes, captions) | 11 to 13 px (11.5 px media buttons, 12 px callout titles, 12.8 px summaries, 13 px `text-xs`) | 14 px | `--fs-caption`, Tailwind `text-xs` |
| Secondary text (notes, metadata, help text, references) | 13 to 15 px | 15 px | `--fs-secondary`, `text-sm` |
| Body | 17 px, line height 1.5 | 17 px, line height 1.6 in articles | `--fs-body` |
| h3 subsection | 16 to 18 px | 20 px | `--fs-h3`, `.type-h3` |
| h2 section | 13 to 24 px (page sections at 15 to 16 px) | 24 px | `--fs-h2`, `.type-h2` |
| Page title (h1) | 24 px (list pages), 24/30 px (node pages) | 28 px on phones, 32 px from 640 px | `--fs-title`, `.type-title` |
| Side-panel heading (Review this node, Inbound, Outbound, References) | 13 to 15 px | 17 px in the heading face | `.type-panel` |
| Group label in a panel (Supports (4), Verifier checks) | 13 px | 14 px semibold, muted | `.type-label` |
| Graph canvas labels | 10 and 11 px requested, but the font string used `var(--font-body)`, which canvas ignores, so labels kept the default font and grew or shrank with zoom (31 to 54 px measured at one zoom level) | 13 and 14 px at every zoom, in Inter | `components/GraphExplorer.tsx` |

## Rules applied

1. **Use a type scale with few sizes.** Start from the body size and multiply by a fixed ratio; keep the set small; small ratios suit complex tools. *Dannaway pp. 175-177.* Applied as the table above.
2. **Long body text needs room: at least 1.5 line height, 1.5 to 2 works well; longer lines need more.** *Dannaway pp. 179-180.* Article text now uses 1.6; node-card titles on the All nodes page went from 1.38 to 1.5.
3. **Line height goes down as size goes up.** *Dannaway p. 181.* Headings keep 1.2 to 1.3.
4. **Keep lines between 40 and 80 characters.** *Dannaway p. 182.* Article paragraphs, lists, quotes, plain callouts and closed fold-out bars (AI use, Properties) are capped at 40 rem (about 70 characters of 17 px Inter); 15 px notes and intro lines at 36 em (about 75 characters). Tables and figures keep the full column.
5. **Make long body text big; small text only for short secondary items.** *Dannaway p. 178* (long body text at least 18 px; the site keeps 17 px, set earlier by JP from Butterick's 15 to 25 px range). Nothing on the measured pages is now under 14 px.
6. **Order by importance and show it with size, colour and weight; check with the squint test.** *Dannaway pp. 120-128.* Node-card titles on All nodes and on the home page went from 15 px regular to 17 px medium, so the title outranks the coloured badge and the grey metadata. Home, Review and Contribute section headings went from 15 to 16 px (smaller than body text) to 20 to 24 px.
7. **Secondary information smaller and in the secondary text colour.** *Dannaway p. 124, p. 127.* Group labels in side panels are 14 px muted; side-panel headings are body size, so they do not compete with the article's 24 px sections.
8. **Contrast must be clear or it looks like a mistake.** *CRAP handout p. 1 (Williams).* Every heading level is at least 3 px larger than the next level down (17, 20, 24, 28/32), where before h2 and h3 sat at 15 to 18 px next to 17 px body text.
9. **Repeat the same style for the same kind of element.** *CRAP handout p. 2 (Williams).* Shared classes (`type-title`, `type-h2`, `type-h3`, `type-panel`, `type-label`) replace per-page sizes. Section headings on Claim, Question and Source pages (written as H3s in the vault) now look like the H2 section headings on Evidence pages: 24 px, no indent, no side rule, and listed at the top level of "On this page". The renderer marks the lead Claim or Question section with `accordion-lead` (`lib/markdown.ts`); the vault files are unchanged.
10. **Align to a shared edge.** *CRAP handout p. 3.* Text blocks, plain callouts and closed fold-out bars share one right edge (40 rem); open tables and figures use the full column.
11. **Group related things, separate unrelated ones.** *CRAP handout p. 4; Dannaway p. 137.* On the home page the evidence count chip moved into the badge row, so on a 400 px screen the claim title keeps the full card width (it wrapped at about 20 characters before).
12. **Text in graphics is hierarchical and readable at arm's length.** *Evergreen p. 1.* Graph labels have a fixed on-screen size of 13 px (14 px for the hovered or selected node) at every zoom level. They stay 1 px under the 14 px floor on purpose: larger canvas labels collide more, so fewer of them could be shown.
13. **Emphasize what matters and quiet the rest.** *Agrawala et al. 2011, PDF pp. 3 and 8; Few p. 19 (legend without a border, labels near the data).* Muted 14 px metadata (ids, connection counts, status) next to 17 px titles.
14. **Keep the hierarchy shallow; content over decoration.** *Tufte PDF pp. 4-5* (deep bullet hierarchies fragment the argument). Claim and Question pages no longer show their sections as a second indented level under the lead section.
15. **Do not mix many emphasis styles in one line; avoid letter-spaced capitals.** *Typography exercise PDF pp. 8 and 12.* No new caps, underline or italic emphasis was added; the type scale uses size and weight only.

## Measurements (Playwright in Brave, 11 pages, 1440 px and 400 px, light and dark)

Same script and rules for both runs. "Running text" is a paragraph-like block with at least 60 characters.

| Check | Before (origin/main) | After |
|---|---|---|
| Any text under 12 px | 48 | 0 |
| Any text under 14 px | 15,632 | 0 |
| Running text under 14 px | 60 | 0 |
| Running text of 2+ lines with line height under 1.5 | 1,068 | 0 |
| 1440 px: paragraphs of 3+ lines outside 45-80 characters | 64 | 12 |
| 400 px: paragraphs of 3+ lines outside 40-80 characters | 68 | 140 |
| Horizontal or header overflow | 0 | 0 |
| Graph canvas labels (on-screen size) | 31 and 54 px at a 3x zoom, 10 px default font | 13 px at every zoom |

The 12 remaining at 1440 px are three items of the graph's side-panel help list (31 to 34 characters in a narrow panel) and the three about-page step cards (41 to 44 characters), counted in light and dark. The 400 px count rose because node-card titles are now 17 px instead of 15 px, which fits 36 to 39 characters a line on a phone; these are titles, not paragraphs.
