# Vault scripts

Helper scripts that maintain the discourse graph. Run from the vault root.

| Script | Purpose |
| ------ | ------- |
| `extract_quotes.py` | Render quote-region PNGs from a JSON spec via PyMuPDF (fitz). |
| `quote_pipeline.py` | Unified screenshot pipeline for EVDs/CLMs/CVTs. |
| `cvt_screenshot_pipeline.py` | Auto-locate quotes in CVTs lacking screenshots and embed them. |
| `reverse_links.py` | Build `## Caveats`, `## Supports Claim(s)`, `### Supporting Evidence` sections (idempotent). |
| `readability_pass.py` | Apply blank-line rules across all node files. |
| `verbatim_audit.py` | Compare every quote to its source PDF and write `pipeline/misc/evd-validation/paraphrase_report.tsv`. |
| `build_dgraph.py` | Regenerate `sysrev/indexes/dgraph.md` central index from the vault's current state. |

All scripts are idempotent. Re-run any script after making structural changes — the output stays in sync.

Dependencies: `fitz` (PyMuPDF), `pdftoppm` (poppler-utils, optional).


## Added 2026-11-24 (Skill v2 backbone)
- `pdf_pages.py` page map (printed page vs PDF position), quote locator and verbatim check, highlighted crop, embedded links.
- `signals_common.py`, `audit_signal_quotes.py`, `signals_decision_models.py`, `signals_to_gsheet.py`, `check_quality_signals.py`: traceability audit, decision-model check and human review sheet for the TRIPOD-LLM and Quality appraisal tables.
- `decision_models.py` client for Perplexity Decider 1.3 (text) and Liquid d1.2-ultra (text and images; d1-ultra until 2026-11-26); Jev was dropped.
- `provenance/`: `openalex.py`, `doaj.py`, `opencitations.py`, `pubpeer.py`, `howfairis_check.py` (own virtual environment), `fair_checker.py`, `run_provenance.py`.
- `smoke_test_scripts.py` runs every script on a throwaway vault copy; latest report: `pipeline/misc/evd-validation/2026-11-24-script-smoke-tests.md`.
- Retired: `quote_pipeline.py` (needs `--force`). The vault path comes from `LIVES_VAULT` or the folder two levels above `pipeline/scripts/`.

## Added 2026-11-25
- `call_logger.py`: log every model call (Anthropic, OpenAI, Tinker) to `pipeline/runs/<run>/calls.jsonl` with the unedited response; `footer` renders the AI-use footer; `summary` totals cost.
- `check_links.py`: read-only structural check (links resolve, EVD and CVT agree both ways, one source per EVD, every CLM listed by a QUE, every EP rests on two papers). `check_repo_sync.py`: compare the vault with a GitHub checkout by content hash. `file_model_history.py`: a page's commits by model era. `add_link_aliases.py`: alias for path-qualified node links. `quality_labels.py`: Quality signal row names from `pipeline/templates/quality-signal-labels.json` (`list`, `check`, `apply`).
- `stat_checks.py` and `stat_checks_more.py`: scripted Statistical Accuracy checks on a paper's own numbers (`selftest` plants one error of every kind). Output: `pipeline/misc/evd-validation/stat-checks/`.
- `embed_candidates.py` (run with `~/.cache/lives-bench/venv-embed/bin/python`) and `merge_judge.py` (Sonnet 5.5 and, with `--inkling`, Inkling 2 Small): candidate duplicate nodes and blind second opinions. They never merge anything.
- `design_consult.py`: send a design summary to several models and have others improve the plan (runs in `pipeline/runs/`).
- `Archive.zip`: old scripts, kept as a zip.
- `compare_embedders.py` (run with `~/.cache/lives-bench/venv-embed/bin/python`): compare local embedding models (EmbeddingGemma 2, harrier-oss-v1-0.6b, DNA-VL-STEER-2B) on node titles and on quote-text-to-screenshot matching. Results: `pipeline/misc/evd-validation/embedder-comparison/`.
- `zotero_collection.py`, `screen_dedup.py`, `screen_embed.py`, `screen_to_gsheet.py`: screen a Zotero collection into task-type categories by embedding similarity (three-model vote, seed papers as the guide) and build the review sheet. Run `screen_embed.py` and `screen_to_gsheet.py` with `~/.cache/lives-bench/venv-embed/bin/python`. Working files go to `~/.cache/lives-bench/screening/`.
- Screening runs are written to `pipeline/screening/<date>_<collection>/` (README.md in TRIPOD+LLM style, `data/` metadata-only TSV and JSON); `pipeline/screening/shared/` holds the seed papers' task groups and names. `screen_to_gsheet.py` writes both the review workbook and that folder; category names for new categories are edited in `data/new-category-names_and-task-types.json`.
- `lives_run.py`, `llm_batch.py`: the paper processor (1 to 4 PDFs, $5.55 cap per batch, stop-the-batch rules, run manifest; standard or batch mode per provider; Inkling in parallel). Prompts in `pipeline/prompts/` (`picost-v1.md`, `recheck-v1.md`, `adjudicate-v1.md`). Outputs go to `pipeline/runs/<run>/` and stay local. See `Skill.md`, Step 1, item 11a.
- `zotero_inventory.py`, `screen_all.py`, `screen_all_to_gsheet.py`, `oa_lookup.py`, `zotero_merge_duplicates.py`: whole-library screening (all Zotero libraries), open-access lookup (OpenAlex) and the Zotero duplicate merge (Zotero closed; backup first).

## Added 2026-11-26
- `lives_verify.py`: verification layer. Claude Sonnet 5.5, Perplexity Decider 1.3 and Liquid d1.2-ultra judge every PICOST slot (with page 1 and the Methods pages), quote, QUE reframing, CLM, CVT and quality rating; Liquid d1.2-ultra also reads digits on screenshots. Majority vote, mean, labeling queue (`queue_order`), rerun functions that keep earlier scores.
- `lives_dm_rerun.py`: rerun the Liquid parts of a finished run with the current decision-model id and keep the old scores.
- `analyze_failures.py`: sample the verification items that scored below 0.5 and have Claude Opus 5.5 classify the kinds of problem (`prompts/failure-types-v1.md`).
- `numbers_on_pages.py`: statement numbers against the text of the cited pages; numbers missing from the text are looked up on the screenshots by Liquid d1.2-ultra (with a changed-digit control).
- `focused_extract.py`: Sonnet 5.5 focused extraction from a paper's supplement; `quote_vision_check.py`: stand-alone Sonnet 5.5 screenshot check of quotes.
- `run_to_gsheet.py`: the ABOUT tab now lists every model, package and tool; new tabs Verification (all nodes), Verification summary, Numbers check, Failure analysis.
- Table-parser test (exploratory, 2026-11-26): scripts and results in `pipeline/misc/evd-validation/table-parsers/` (Marker and MinerU against PyMuPDF find_tables, table cells only).

## Update 2026-11-27 (lean model plan, local aim, tables, verification)

**Verification and decision models (2026-11-27).** `decision_models.resolve_preferred()` tries `d1.3-ultra` first and keeps `d1.2-ultra` while the API returns 404 (it did on 2026-11-27). Baseten bison-1 (31B, $0.10 per million tokens) runs as a text-only shadow verifier and is not in any vote: on 226 Woelfle items it agrees with d1.2-ultra 79%, Perplexity 81%, Sonnet 86%, passes PICOST slots almost always (1% below 0.5), and its image test was unreliable. Each stage now records elapsed seconds and request count in `stage_log`.

**Table cells and Word files (2026-11-27).** `pdf_pages.table_numbers(page)` matches a verified value against numbers in any table cell plus table captions and footnotes: 463 of 463 values found (strict cell match 431, any cell 451). Five any-cell matches are accidental (for example the 5 in a 'Recall@5' header). `derotate.derotate_page(page)` turns a rotated page upright before MinerU reads it (MinerU 380 to 431 at /Rotate 90). `pdf_pages.docx_tables(path)` reads .docx tables through python-docx with merged cells repeated (10 of 10 supplement values; the four `sj-docx-*` files return 0, 0, 0 and 1 table). Do not convert Word files to PDF; save an old .doc as .docx first.

**Table checks and PyMuPDF version (2026-11-27).** `scripts/methods_table_check.py` compares a Methods table copied into a vault page with the source cells (MinerU first, PyMuPDF and python-docx as fallback) and writes an audit record per table (PDF hash, page, box, parser per cell, repair rules, per-cell result, crop). In the test, a planted one-digit change was caught and reformatted correct copies (0.4, .9, an en dash) were not flagged. It has not been run on a real vault page yet. PyMuPDF 1.27.2.3 finds only 232 of 463 verified table values; PyMuPDF 2.2 with pymupdf-layout finds 463. `requirements.txt` now pins 2.2, and the table work must run under that version (the selftest passes under it).

## Added 2026-11-27 and 2026-11-28
- `run_to_gsheet.py RUN --link-images DIR --link-map JSON` (JP, 2026-11-27): screenshots are not embedded or shrunk. Each cell gets an 'open screenshot' link to the full-size file, which is uploaded to the Drive folder `SysRev LLMApp (LIVES)` under `05 - Screenshots by run/<run>/<paper>/<kind>/`. The embed mode (downsized JPEGs, 6.5 MB step-down) remains only for the old behavior.
- `drive_upload_plan.py plan|folders|record|merge|verify-list`: splits the screenshot upload to Drive into shards for subagents, records the Drive ids with a length check, and writes the link map for `run_to_gsheet.py --link-map` (JP, 2026-11-28; steps in Skill.md).
- `qs_export.py RUN [--export | --checks-only]`: quality-signals export. `--checks-only` refreshes only the provenance and code checks (keeps exported signals, raters and reader corrections); `--export` only exports. Without a flag it does both and rewrites the signals with the current settings. `PROVENANCE_NO_CACHE=1` forces every provenance request to the network.
- `citekey_resolver.py RUN_ID [PAPER ...]`: how each paper resolves to a vault citekey (vault DOI, vault pattern, OpenAlex, Crossref, or a new key made with the vault convention; a person only when author, title and year are all missing). Used by `write_src.py` (page citekey and the `doi` property) and `qs_export.py` (store key, and the DOI, arXiv id and first author passed to `provenance/run_provenance.py collect`). The OpenAlex key is also used by every OpenAlex request in `provenance/_http.py`, and never stored.
- `citekey_benchmark.py CSV --top N --out DIR`: compares the citekey sources (vault, OpenAlex by DOI and by title, Crossref by DOI and by title, arXiv by id and by title, DataCite by DOI) on a list of papers (arXiv methods take about 8 minutes for 140 papers: one request every 3 seconds); writes `results.csv` and `summary.md`. OpenAlex key: `OPENALEX_API_KEY` in `~/.config/lives-ai-raters/.env` (also used by `citekey_resolver.py`).
- `daily_candidates.py plan | init CSV | ingest RESULT [--source elicit|undermind] | adddois STAMP FILE | package [--title T] | confirm-all | status` and `daily_candidates_run.sh`: the candidate update (Elicit and Undermind searches by a headless Claude session every Tuesday at 14:00 from 2026-12-08 (and once on 2026-11-30 at 14:00); three-model screen; one color-coded tab per update in the screening Google Sheet); searches in `config/screening_queries.json`; launchd templates `config/edu.lives.candidate-update*.plist`.
- `screen_papers.py DATASET [--candidates TAB] [--seeds TAB] [--vault-seeds] [--out DIR] [--pdfs FILE ...]`: screens candidate papers (title, abstract) against seed papers with three local embedding models and a majority vote; writes screening.xlsx. `lives_run.py` asks for the dataset before the first step (`--screen`, `--no-screen`).
- `caption_match.py PDF | RUN PAPER`: checks that each table and figure crop goes with its own caption (three embedding models, majority vote); flags are shown by `content_verify.py`.
- `link_reasons.py RUN`: one-line reasons (and doubts) for the links between nodes of runs drafted before `draft-nodes-v6`.
- `link_review.py write RUN | review RUN | apply RUN SOURCE [--gid N] | status RUN`: a human expert reviews the links between nodes, flagged ones first (tab Links (review)); decisions keep, remove or change are applied to drafts.json. Review stop `link_review` of `lives_run.py`.
- `caption_match.py verify RUN PAPER`: Sonnet 5.5 (medium effort, batch) looks at the crops that the embedding ensemble flagged; only the ones it does not pass go to a person.
- `content_verify.py write RUN | review RUN [--by NAME] | apply RUN FILE.tsv | status RUN`: JP's check of the content of every kept node against the paper (statement, numbers, quote and page, links; source crops beside each node) at the review stop `content_verification`, before the quality signals and the SRC pages. Decisions are stored in drafts.json (`jp_content`).
- `que_scope.py status RUN PAPER CITEKEY | prune [--vault DIR] [--dry]`: which nodes connect to a primary question (config/que_tiers.json) and which are left out; `prune` archives the pages of left-out nodes and removes links to them. Used by `write_src.py` and `write_nodes.py` (`--all-nodes` turns it off).
- `que_tier.py propose RUN | review RUN [--by NAME] | confirm CITEKEY NAME | status RUN`: Sonnet 5.5 proposes the tier of each question (prompt que-tier-v1; `lives_run.py` calls it after drafting); a person reviews and confirms in the terminal; results in config/que_tiers.json.
- `src_tools.py`: groups the Tools list of Methods by type from a Sonnet answer of line numbers (stage src_tools in `write_src.py`).
- `page_labels.py PDF FILE... | --check FILE...`: sets the PDF page where a paper prints no page numbers ("p. unnumbered", "p. None").
- `timing.py RUN_ID`: prints and saves the timing report (per paper and per batch; extract and rate, publish). `mark-start` and `mark-end` time steps done by hand. Called by `lives_run.py` (end of run), `write_src.py` and `run_to_gsheet.py`; records in `runs/<run>/timing.jsonl` (JP, 2026-11-28).
- `write_src.py RUN_ID [--paper CITEKEY]`: writes a paper's SRC page with GPT-6.2 Sol (batch mode only), judged by Gemini 4 Neon, checked by scripts. One job file per run, stage and set of papers (`runs/<run>/src_*_job.<hash>.json`). Output in `sysrev/dgraph/source/` (pages), `src-audits/` and `src-attachments/` there. The citekey comes from `citekey_resolver.py` (recorded in the audit as `citekey_resolution`). Stops before any model call only if no citekey can be found or made (`--citekey RUNFOLDER=citekey` supplies it) or the provenance store has no entry for it (run `qs_export`, or `--no-quality-ok`). Costs on 2026-11-28 (final write plus final judge call): Bougie $0.213, Tyser $0.152, Woelfle $0.212, Sarol $0.140 (the Bougie and Tyser pilot judges ran twice; see Log).
- `resume_subset.py prepare RUN_ID PAPER ...`, then `lives_run.py --resume RUN_ID`, then `resume_subset.py merge RUN_ID`: reruns only the named papers of a run without paying again for finished ones. In use for `2026-11-27_batch02` (Bougie and Tyser; Woelfle and Sarol finished, $5.23).
- `sheet_style.py` and `about_steps.py`: sheet look (see `Review-sheets-spec.md`) and the ABOUT-tab steps used by the sheet builders.
- Provenance helpers (`doaj.py`, `openalex.py`, `run_provenance.py` and others) are in `scripts/provenance/`.

## Added 2026-11-28 and 2026-11-28 (Quality Signals table)
- `provenance/live_links.py` (code, data and registration links answer), `provenance/ai_writing.py` (Pangram, once per paper), `provenance/github_data_checker.py` (data on GitHub, GitLab or Codeberg, six criteria), `provenance/quotes.py` (grounding quotes for scripted rows), `signals_table_to_gsheet.py` (the 12-tab pilot workbook).
- `provenance/data_checker.py` now checks Zenodo, OSF, Hugging Face, Dryad, Figshare, Dataverse, OpenNeuro, Mendeley Data and Kaggle.
- `fetch_pdfs.py get LIST | adopt FOLDER | status`: gets open-access PDFs for the papers in a CSV or DOI list (arXiv, OpenAlex, Europe PMC, Unpaywall if configured), names them like the vault pdfs, makes a clickable page for the ones that need a manual download, and adopts hand-downloaded PDFs after a y/n for each match. API keys come from a .env file (never printed; .env is in .gitignore).
- `reminder_once.sh LABEL MESSAGE`: a one-time macOS notification from launchd; removes its own job.
- `boolean_search.py run | counts | strings | status`: weekly Boolean searches of PubMed, Europe PMC, ACL Anthology, arXiv and OpenAlex (2020 to the run date, English); dedup and queue; `daily_candidates.py screen-pending --max N` screens the queue with the three models.
- `shrink_pdf.py FILE ...`: makes PDFs fit the Drive connector limit (about 7 MB): lossless clean-up, image resampling, or splitting into parts; originals untouched.
- `screen_rules.py check FILE.xlsx | section-g TAB LAST_ROW START_ROW`: sheet rules for candidate tabs (year gate from 2023, seed papers marked "Not Applicable - seed paper", dropdowns, blank-row check, Analysis section G formulas with Option A); used by `candidate_tab_ranked.py` and `daily_candidates.py package`; tests in `tests/test_screen_rules.py`. See `docs/screening/README.md`.
- `ai_tells_screen.py build | smoke | submit | wait | tsv`: optional count of AI-writing tells in abstracts (batch API, prompt `prompts/ai-tells-v1.md`); pattern counts only; not run against the API yet.
- `find_supp_mat.py start | fetch | manual | take N | mark N STATUS NOTE | closetabs | approve | unzip | rename [--apply] | names | status`: finds and downloads the supplementary materials of the reports in `off-shoot-papers` (and the seed papers with `start --seeds`), then unzips, names and checks them. Incremental: `scan` and `start` only read PDFs that are new. Every command ends with `NEXT:` and the next step. Folders and names: `Author - Year - Title - Supplementary/Author - Year - Supplementary - n.ext`. State and logs in `~/.cache/lives-bench/screening/supp_mat/` (`state.csv`, `supp_files.csv` with every source URL, `names_report.txt`, `rename_log_*.json` to undo a rename). The flow is in `Skill.md`, Inputs, item 4.

## Setup
Read `pipeline/SETUP.md` first: folder layout, accounts, API keys, browser settings. Scripts fail partway without it.
- `tidy_new_papers.py` (2026-12-04): Word files in the report folders become PDFs (Microsoft Word, Mac only; the Word file moves to `word-originals/`), every PDF gets the name `Author - Year - Title.pdf` from its DOI and OpenAlex, duplicates go to the Trash; `find_supp_mat.py scan` runs it first. Log: `~/.cache/lives-bench/screening/tidy_log.jsonl`.
