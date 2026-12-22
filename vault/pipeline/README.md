# LIVES-DP pipeline

Code, prompts, configuration and documents of the Living Evidence Synthesis discourse-graph pipeline (OASISlab).

Start here:
1. `SETUP.md`: folders, software, keys, Google access, MCP servers, launch agents.
2. `docs/weekly-update-guide.md`: the Tuesday candidate update: sources, steps, automations, file and API dependencies, troubleshooting.
3. `docs/run-memory-and-stability.md`: read before long runs.
4. `docs/LOG-Screening.md` and `logs/Log.md`: dated change logs.

Integrations that run in every weekly update (since 2026-12-10):
- Zotero: `scripts/zotero_push.py` adds every record JP marked include ("yes" in any "JP: relevant?" column of the screening workbook) to the OASIS Lab group library, collection SysRev-LLMApp, with OpenAlex metadata and the tags "LIVES: JP include" and "LIVES tab: <tab>". Records already in the collection are skipped. Then `zotero_push.py pdfs --apply` runs `scripts/find_pdfs.py run` on the include items and attaches a PDF to each item that has none (free routes: Unpaywall, OpenAlex, Semantic Scholar, Europe PMC, preprint servers, the DOI page, arXiv; then `fetchpdf`), writes the version into the item's Extra field ("Latest version DOI", "Preprint (Archive)", "Version check (find_pdfs.py)"; other Extra lines kept) and adds the code, data and supplement links of the supplements list as linked-URL attachments ("Supplement: <source> – <name> (<size>)"; nothing downloaded; a link already there is not added again); papers without an open copy go to `~/.cache/lives-bench/zotero-pdfs/manual.csv` for `find_pdfs.py manual` and `collect`, and the next run uploads them.
- Citation chasing (every Friday at 14:00 from 2026-12-11, `scripts/citation_chase_run.sh`, launch agent `edu.lives.citation-chase`; not part of the Tuesday run): `scripts/citation_chase.py run` takes every JP include record as a seed and collects, from OpenAlex, the works it cites (once per seed) and the works that cite it (every week), published 2023 or later. New records are deduplicated against every source, screened like the others (Sonnet 5.6 decides since 2026-12-21; Sonnet 5.5 when this was written) and added to the tab "Candidates by source: Citation chasing"; which seed led to each record is logged in `~/.cache/lives-bench/screening/daily/citation_chase_provenance.jsonl`. Records JP includes become seeds of the next round. `citation_chase.py bench` compares OpenAlex with Semantic Scholar on a sample of seeds.
- Living PRISMA 2020 flow diagram: `scripts/prisma_flow.py` reads the Search log tab, writes the "PRISMA 2020 flow" tab, and draws the cumulative and latest-update diagrams (citation chasing in the "other methods" path) with the PRISMA2020 R package (`scripts/prisma_flow.R`) into `runs/prisma/<date>/` (PNG, SVG, HTML).

Folders: `scripts/` (code), `prompts/`, `config/` (queries, tab ids, schedules, launch agent copies), `docs/`, `skills/`, `templates/`, `assets/`, `runs/` (not validated yet, not committed).

PDFs, API keys, the Google key file and `~/.cache/lives-bench/` are never committed.
