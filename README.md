**Overview** | [Architecture](docs/architecture.md) | [Getting started](docs/getting-started.md) | [Rendering and prompts](docs/rendering-and-prompts.md) | [Review and build](docs/review-and-build.md) | [Source pages](docs/source-pages.md)

---

# Living Evidence Synthesis (LIVES): AI-assisted Appraisal of Research

A discourse-graph explorer built from the `living-synthesis` Obsidian vault
(876 nodes since 2026-12-20: 48 Questions, 177 Claims, 397 Evidence,
221 Caveats and 33 Sources, after the 37 pages drawn from pre-2023 sources moved to
`vault/sysrev/dgraph/archive/pre-2023/`; 913 in the 2026-12-07 corpus), styled after the
oasisresearchlab `language-and-health-open-synthesis` reference site
(Cream + Forest design system) and following its `discourse-extraction`
node spec/methodology.

## Where to read more

- [Architecture](docs/architecture.md): how the vault, the build script, the site and the review backend fit together.
- [Getting started](docs/getting-started.md): open the vault in Obsidian and run the site.
- [Rendering and prompts](docs/rendering-and-prompts.md): how a node body is rendered and how the prompt tactics page works.
- [Review and build](docs/review-and-build.md): the review backend and what keeps the build reliable.
- [Source pages](docs/source-pages.md): the design of SRC pages and the AI writing, code and data quality checks.

## What it costs to run LIVES-DP

Measured on the first full batch set (7 runs, 29 open-data papers, 2026-12-05 to 2026-12-06; costs are estimates from run logs, not invoices). The full tables are in `vault/Welcome.md`, section "What a batch costs".

| Item | Measured |
| --- | --- |
| Money for extraction through verification | $2.54 per paper on average ($73.69 for 29 papers) |
| Money for SRC and node pages | about $0.48 per paper ($14.02 for 29 papers) |
| Money for a Pangram AI-writing check | $3.11 per paper on average for 9 papers, $0.04 per 100 words on the bulk route (always use bulk) |
| Elapsed time | 17 h 25 min from the first run to the last node page, mostly waiting at human check stops; SRC pages take 21 to 22 minutes per run, node pages about 1.5 minutes per paper |
| Human time | not logged yet; the pipeline stops for JP at node names, question merges, links, content verification and spot checks |

Before a batch: fund the Anthropic, OpenAI, Google and Pangram accounts (Anthropic ran out in the middle of the 2026-12-06 batch and stopped 3 of 7 runs), and run `python3 pipeline/scripts/pangram_plan.py --balance USD --runs RUN_ID ...` to see how many papers the Pangram balance covers.


## Quick start


Full steps are in [Getting started](docs/getting-started.md).
