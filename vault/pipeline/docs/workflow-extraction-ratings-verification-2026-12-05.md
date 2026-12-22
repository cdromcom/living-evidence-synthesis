# LIVES-DP workflow for one batch of 5 papers: extraction, quality ratings and verification

Written 2026-12-05 from the code and config, not from older documents. Source files read: scripts/lives_run.py, lives_stages.py, lives_verify.py, llm_batch.py, call_logger.py, decision_models.py, que_tier.py, question_merges.py, link_reasons.py, link_review.py, node_review.py, content_verify.py, caption_match.py, qs_export.py, write_nodes.py, write_src.py (header, gate checks and run_stage only), provenance/run_provenance.py and ai_writing.py, config/models.json, config/pipeline.json, skills/Skill.md and Skill-controls.md.

Change 2026-12-12 (Claude Opus 5.5, Claude Code, on JP's approval of 2026-12-12): stage 2 now checks table numbers by cell and marks figure values; stage 9 reads whole tables and figures with Gemini 4 Neon through the Batch API instead of Liquid (sections Stage 2 and Stage 9). The rest of the document is as written on 2026-12-05.

Change 2026-12-21 (JP; `config/models.json`): Claude Opus 5.6 extracts (role `extract`, stage picost), GPT-6.2 Sol still rechecks, and Gemini 4 Neon adjudicates where the extractor and Sol disagree (role `adjudicate`) and settles disputed quote screenshots (role `vision_dispute`); the quality-signal raters are Neon and Opus 5.6 (both medium), with Sol adjudicating; Claude Sonnet 5.6 replaces Sonnet 5.5 in src_tools, question_tier, link_reasons, caption_verify, and question_merge. Where this document names Neon as the extractor, Sonnet 5.5 as the adjudicator or dispute model, or Opus 5.5 as a rater, read the 2026-12-21 models instead. Opus 5.6 extraction has not been run on a real paper yet.

No model was called and nothing was run to make this document. Anything I worked out by reading code, without seeing it happen, is marked **[inferred]**. Nothing here was measured on a real run.

## 0. Summary

- One command, `lives_run.py`, takes up to 5 PDFs through extraction, checks, drafting, five stops for a person, quality ratings, verification and code-only quality checks. It ends with status `awaiting_spot_check_a`.
- The run stops and waits five times for a human. If nobody acts, the process exits (exit code 3) and nothing more is spent. Nothing runs "in the background" while it waits.
- The run does not write the Google Sheet and does not write vault pages. The sheet is built afterwards with `run_to_gsheet.py`. SRC pages and node pages are written afterwards by `write_src.py` and `write_nodes.py`.
- The batch spending cap is `cap_usd` = 12.0 in config/pipeline.json (the old text at the top of lives_run.py says 5.55; the config wins). The cap does not cover every paid call (section 5).
- Batch mode is the default and is used for every stage since 2026-12-16. Before that, five small stages were forced to standard mode.

Terms used below:
- **Batch mode**: the request goes to the provider's batch service. About half price (the exact discount is per model in models.json). Results can take minutes to 24 hours.
- **Standard mode**: an ordinary call that answers now, at full price.
- **Effort**: how much thinking the model is asked to do (low, medium, high). Thinking tokens are billed as output.
- **Review stop**: a place where the run exits on purpose until a person records a decision. The code calls it a "gate"; this document says "stop".
- **Decision models**: three small, cheap scoring models (Perplexity Decider 1.3, Liquid d1.3-ultra with d1.2-ultra as fallback, Baseten bison-1). They return a probability for a yes/no question. They are listed under provider `decision` in models.json.

## 1. Before the run (human and script)

| Step | Done by | What happens |
| --- | --- | --- |
| Pick at most 5 PDFs | Human | `limits.max_papers` = 5. More PDFs are refused. A PDF already processed (same SHA-256 hash in runs/ledger.jsonl) is refused unless `--allow-repeat`. |
| Supplements | Script, no model | Files named `<paper> - supplement*.pdf`, `- appendix*.pdf`, or PDFs in the folder `<paper> - Supplementary` are joined after the paper into `runs/RUN/<paper>/combined.pdf`. |
| Earlier batches reviewed | Human | A new batch is refused while any earlier `20??-??-??_batch*` run has `jp_review` = pending. Command to release: `python3 pipeline/scripts/lives_run.py --mark-reviewed RUN [RUN ...]` (add `--review-status superseded` for a replaced batch). `--waive-review "reason"` starts anyway and records the reason. The dry run does not check this. |
| Dry run | Script, no model call for the stages (see caution) | `python3 pipeline/scripts/lives_run.py PDF1 PDF2 PDF3 PDF4 PDF5 --dry-run --run-id NAME` prints the estimates (section 5) and writes a manifest with status `dry-run`. |
| Start | Human | `python3 pipeline/scripts/lives_run.py PDF1 ... PDF5 --no-screen` (batch is the default; add `--mode standard` or `--fast` only for a pilot). |

Cautions read from the code:

1. **A dry run with the default run id can block the next real batch [inferred].** The run id defaults to `YYYY-MM-DD_batchNN`. A dry run saves a manifest with `jp_review` = pending under that name, and the review check counts every `20??-??-??_batch*` folder with papers in it. Use `--run-id` with a name that does not match that pattern (the existing `wahle-dry-2026-12-05` folder does this), or mark the dry run superseded.
2. **A dry run is not completely call-free.** `lives_run.py` imports `lives_stages.py`, which calls `decision_models.load_env()`. That function sends one trivial question to Liquid to find out whether `d1.3-ultra` is accepted, when `LIQUID_API_KEY` is set. Setting `LIVES_NO_PROBE=1` skips it. The cost is a few tokens.
3. **Screening question.** The stage 0 screening is retired in the docstring, but in a terminal the code still asks "Screen candidate papers against seed papers before the run?" unless `--no-screen` or `--dry-run` is given. Use `--no-screen`.
4. **Keys check.** Before stage 1 the run refuses to start if `PERPLEXITY_API_KEY`, `LIQUID_API_KEY` or `BASETEN_API_KEY` is missing (names only, section 6).
5. Local free check at start (PyMuPDF): page count, whether there is a text layer (at least 200 characters per page on average), printed page numbers.

## 2. The run, stage by stage (order in `main()` of lives_run.py)

Run folder for everything below: `/Users/ppatel/living-synthesis/pipeline/runs/RUN/` (RUN looks like 2026-12-05_batch01). It always gets `manifest.json` (status, costs, job ids, events), `calls.jsonl` (call log) and `responses/` (saved model answers). Each paper has a folder `RUN/<citekey-like name>/`.

Models and effort below are exactly as in config/models.json. In every row "API" is the provider whose key is used.

### Stage 1: extraction (PIRD-OT records for each paper)
- Does: reads the whole PDF and returns the paper's questions (QUE source items), findings (future EVD), claims (CLM), caveats (CVT), each with locators and verbatim quotes. Prompt: prompts/pirdot-v1.md.
- Done by: model. **Gemini 4 Neon** (`gemini-4-neon`), API Google (Gemini API), effort **high** (`--extract-effort medium` for a long, table-heavy paper).
- Mode: batch (default). 5 requests, one per paper. Output budget 65,000 tokens (Gemini batch limit). PDFs of 6 MB or more go through the Gemini File API and are deleted when the run ends or stops.
- Waiting: the straggler rule (cancel the slowest request) applies only to stages of 8 or more requests, so with 5 papers the run waits for every paper **[inferred]**; a batch can take up to 24 hours.
- Files: `RUN/<paper>/picost.json` (the stage key and file name keep the old PICOST name), plus manifest and call log.
- Human: none. If a request is cut off by the output limit, the cut-off ladder runs (section 5).

### Stage 2: spans (free script, PyMuPDF)
- Does: finds every quote in the PDF text, repairs a quote that matches at least 90% of one stretch of the page, corrects page numbers from where the words are found, draws highlights, saves screenshots, checks that numbers are on the cited page, checks that every number in a statement has an entry in the Numbers list.
- Flags written on each finding: low_confidence, multi_page, no_text_layer, span_not_found, number_not_in_pdf_text, number_not_in_numbers_list, numbers_list_entry_without_location (and medium_confidence with `--flag-medium`).
- Since 2026-12-11/12: a quote or number that is missing from the PDF text layer counts as found when the paper's transformed copy (the authors' JATS XML or arXiv HTML, `runs/_transformed_copy/<paper>/`, `transformed_copy.py`) has it; the finding gets the flag found_in_transformed_copy_only. Each number whose `table_or_figure` names a table is looked up in its named cell (`table_cells_check.cell_check`: PyMuPDF ruled cells, then word positions, then the transformed copy's table with the same label); a value not in a located cell gets number_not_in_named_cell, and a value whose row or column was not found gets table_cell_not_located (added 2026-12-12). A value from a figure that is not in the text layer gets figure_value instead of number_not_in_pdf_text. Every number whose cell is not confirmed, and every figure value, is marked `image_check` ('table' or 'figure') for stage 9. Since 2026-12-12 (numbers redo 2) a number the extractor tied to something that is not a table cell skips both checks: its `table_or_figure` names a caption, footnote or header ('Table 3 caption'), or its row or column label is caption, header, footnote (also 'Footnote c'), total, 'all rows' or 'not reported', or it has no row and no column. The rule is listed once, in `table_cells_check.NON_CELL_LABELS` and `non_cell_label`. Such a number gets `statement_check` (the reason) instead of a cell check, gets no table_cell_not_located flag and is not sent to the Neon image check; stage 9's statement check looks for its value in the text of the cited pages and, when it is not there, asks Liquid on the screenshots. Redo 1 had sent 240 such numbers to the image check (232 of them then went to JP), for example Koechli 2026 EVD F7 (95 in the Table 1 caption) and Bougie 2024 EVD F4 (0.05 in the Table 3 caption). Every flag still sends the finding to the stage 4 recheck.
- Done by: script, no model. No mode.
- Files: updates `picost.json`; `RUN/<paper>/highlights/*.png`.
- Stop rule: if more than 25% of a paper's quotes are not found in its PDF, the whole batch stops ("extraction is unreliable").

### Stage 2a: tables and figures (free script, PyMuPDF; added 2026-12-16)

- Script: `tables_and_figures.py`, called by `lives_run.py` after the spans. No model calls, no cost. If it fails, the run prints why and goes on.
- Saves every captioned table and figure as a picture in `sysrev/tables-and-figures/<surname>-<year>-<short title>/`, for example `tu-2026-paperaudit-bench/table-02_p07_human-detection-rate-neurips-subset.png` (`p07` = PDF page 7, `supp1-p03` = page 3 of the first supplement). `index.csv` has one row per picture and one per caption without a picture. A table that runs over several pages gets one picture per page; the later ones end in `_continued.png`.
- The pictures stay on this computer (`.gitignore`, `check_repo_sync.py`). QUE, EVD, CLM, CVT, and SRC pages are not read or changed.
- **Checking page (Human Expert, optional, does not stop the run):** the run opens http://127.0.0.1:8791 in Brave by itself after it saves pictures that nobody has checked (JP, 2026-12-16). It starts with the list "Look at these first", or with the unchecked pictures when that list is empty. To open it at any other time: `python3 pipeline/scripts/tables_and_figures.py serve`. The list holds pictures that overlap, are very small, or cut through a line of text, and captions without a picture, plus the items written to `look-first.json` after a review by eye. Runs do not do that review. JP marks a picture correct, draws a better box, adds a missed item, or marks a caption as having nothing to save.
- **Learning from JP's boxes:** every mark in `provenance/crop-corrections.json` keeps JP's box beside the box the code found. `tables_and_figures.py score` compares the two for all marks. Run it before and after any change to the crop rules. The rules do not change by themselves: a person or Claude changes the code, then looks at the changed boxes of all papers.
- JP's marks are kept in `pipeline/provenance/crop-corrections.json`. `pdf_pages.visual_blocks` reads them, so the whole-table crops for EVD quotes and for the number checks use JP's boxes too. A mark follows the content of the page, so it still holds in a later run or when supplements are joined.

### Stage 2b: question-merge proposals (QUE)
- Does: finds pairs of similar questions across this batch and all earlier batches, then asks a model whether each cluster is a true duplicate.
- Done by: script plus model. Candidates: **EmbeddingGemma 2**, runs locally, similarity 0.88 or more. Judgement: **Claude Sonnet 5.5** (`claude-sonnet-5-5`), API Anthropic, effort **medium**, role `question_merge`.
- Mode: standard (single calls through `call_logger.logged_anthropic`), not batch. Its own cap is $0.10; its cost is not added to the run's `spent_usd`.
- Files: `RUN/question_merge_proposals.tsv`; the registry `pipeline/provenance/question-merges.json`.
- The run does not stop here. It continues to the checks and stops later (stop 1 below).

### Stage 3: quote check (screenshot of each quote)
- Does: shows each extracted quote (finding quotes, plus the quotes behind QUE, CLM, CVT) as a highlighted screenshot with the model's text (A) and the PDF text layer (B). Says whether each equals the print and whether differences change the meaning. A quote whose differences change the meaning gets the flag `quote_differs_from_print`, which sends its finding to stage 4.
- Done by: model. **GPT-6.2 Sol** (`gpt-6.2-sol`), API OpenAI, effort **low**, role `quote_check`. (The docstring of the function says Neon; the config says Sol, a model that did not write the quotes.)
- Mode: batch since 2026-12-16 (`standard_stages` is empty); standard before.
- Files: adds a `vision` entry to each quote in `picost.json`; screenshots in `RUN/<paper>/quote_crops/`.

### Stage 4: recheck (flagged findings only)
- Does: re-extracts the flagged findings from the cited pages (plus one page each side). A finding "disagrees" when Sol has a number that Neon lacks, or Sol cannot find it. Prompt: prompts/recheck-v4.md (since 2026-12-12). Each finding is described by its id, Neon's statement, its metrics (`pirdot.metrics_text`) and Neon's numbers list (value, table or figure, row, column, PDF page), plus the pages to look at (`lives_run.recheck_line`). Before 2026-12-12 (recheck-v3) only the metrics were sent, so Sol did not see Neon's values; for 36 of the 134 findings rechecked in numbers redo 1 the metrics were 'Not reported', and all 22 'not found' answers came from those (Shereefdeen 2025 EVD F24, Woelfle 2024 EVD F1). Sol is told the list may be wrong and to report what the PDF prints. The fixed instructions are the system prompt, sent before the PDF and the findings, so OpenAI's automatic prompt cache can reuse them (it needs a shared prefix of 1,024 tokens or more; the prompt is about 800 tokens; in numbers redo 2 the API reported 0 cached tokens of 291,541 input tokens); the stage log records `tokens_in`, `tokens_out` and `cached_tokens` as the API reports them.
- Done by: model. **GPT-6.2 Sol**, API OpenAI, effort **high**, role `recheck`. Output budget 100,000.
- Mode: batch. One request per paper that has flagged findings (at most 5).
- Files: stored in `manifest.json` under the paper (`recheck`, `disagreements`); `RUN/<paper>/slice_recheck.pdf`.

### Stage 5: adjudication (disagreements only)
- Does: decides from the PDF which reading is right. Verdicts include unsure or neither, which go to a person. Prompt: prompts/adjudicate-v2.md.
- Done by: model. **Claude Sonnet 5.5**, API Anthropic, effort **high**, role `adjudicate`. Output budget 64,000.
- Mode: batch. At most 5 requests.
- Files: `manifest.json` (`adjudication`, `unsure`); `RUN/<paper>/slice_adjudicate.pdf`.

### Stage 6: checks on every finding (EVD candidates)
- Does: (a) three decision models score each finding on relevancy, fidelity, numbers in the source and (for tables and figures) table-cell match; (b) a model looks at a screenshot of every finding; (c) only disagreements between the screenshot judgement and the decision-model score go to a third model.
- Done by: (a) script calling **Perplexity pplx-decider-v1.3**, **Liquid d1.3-ultra** (fallback d1.2-ultra, chosen by the startup probe), **Baseten bison-1**; Perplexity and bison-1 read text only. (b) **GPT-6.2 Sol**, API OpenAI, effort **medium**, role `vision_check`. (c) **Claude Sonnet 5.5**, API Anthropic, effort **medium**, role `vision_dispute`. The docstring of lives_run.py names Opus for (c); the config says Sonnet 5.5.
- Mode: decision models are plain HTTP calls. (b) and (c) are batch since 2026-12-16 (`standard_stages` is empty); standard before.
- Thresholds (config `checks`): score below 0.60 is low; spread between models above 0.35 is "checks disagree". `checks.sample` = 0.10 is in the config, but I did not find it used; every finding gets a vision look **[inferred]**.
- Files: `RUN/<paper>/checks.json` (final value per finding: pass, fail, cannot verify, needs JP); `RUN/<paper>/crops/`.
- Skipped with `--skip checks`.

### STOP 1: question_merges (QUE)
- Opens: right after stage 2b. The run keeps going through stages 3 to 6, then stops before drafting. It approves itself, with no human action, if no proposal is waiting or if every proposal has been decided.
- Human: open `RUN/question_merge_proposals.tsv`. Columns: group, paper, question id, wording, LLM unified wording, LLM reason, JP decision (merge / separate), JP wording. **The decision is not read from the TSV.** Record each group with a command:
  - `python3 pipeline/scripts/question_merges.py --decide QM-04 merge --wording "your wording"` (wording optional)
  - `python3 pipeline/scripts/question_merges.py --decide QM-04 separate` (a pair kept separate is never proposed again)
  - `python3 pipeline/scripts/question_merges.py --status` lists what is still waiting.
- Resume: `python3 pipeline/scripts/lives_run.py --resume RUN` (no `--approve` needed; `--approve question_merges` is also accepted and does no check).
- If the proposal step itself failed, the stop opens as manual and you approve with `--resume RUN --approve question_merges` after comparing questions by hand.
- If nobody acts: exit code 3, status `awaiting_question_merges`, nothing is drafted.

### Stage 7: drafting of nodes (EVD, QUE, CLM, CVT)
- Does: writes the node statements. Prompt: prompts/draft-nodes-v6.md (one-line reason for every link).
- Done by: model. **GPT-6.2 Sol**, API OpenAI, effort **medium** (role `authors`, one author). There is no critique round, vote or tiebreak: roles.critics, voters and tiebreak do not exist in the config, so the code's debate switch is off. Two requests per paper: primary EVD nodes and "everything else".
- Mode: batch (`draft_r0`).
- Then, in the same stage:
  - Node-detail check by **Gemini 4 Neon**, API Google, effort **medium** (role `node_check`), batch (`draft_check`). Neon is not the author, so the check is not marked "own draft".
  - Writing-rules check: script, no model (length, parentheses, all-caps words, quote present, link reasons, no em dash, and so on).
  - Decision-model check of each EVD (fidelity and numbers in source): the three decision models.
  - EVD rework: an EVD with decision-model score below 0.60, or one corrected from supplementary material, goes to **Gemini 4 Neon**, effort **medium** (role `evd_rework`), batch since 2026-12-16 (standard mode before). It may correct errors only; a change is accepted only if the change list reproduces the new text exactly, writing rules pass and the score reaches 0.60.
- Files: `RUN/<paper>/drafts.json` (every node with a status such as pass, needs JP review). The drafts stay in the run folder; nothing goes to the vault.
- Skipped with `--skip draft`, which also skips everything after it up to quality signals.

### Stage 7a: question tiers (QUE) and link reasons
- Question tiers: **Claude Sonnet 5.5**, API Anthropic, effort **high**, role `question_tier`, prompt que-tier-v2, batch, one request per paper. Proposes primary, secondary or tertiary for each QUE against the overarching question. Writes `pipeline/config/que_tiers.json` with `confirmed_by` empty.
- Link reasons: **Claude Sonnet 5.5**, API Anthropic, effort **high**, role `link_reasons`, prompt link-reasons-v1, batch, one request per paper. Writes `link_reasons` and `link_doubts` into `drafts.json` (a backup is kept as `drafts.before-link-reasons.json`).
- Both use `write_src.run_stage` with their own $0.50 cap. Their cost is **not** added to `spent_usd` (the code says so for this helper). If the worst case passes $0.50 the helper exits with a plain error instead of a stop **[inferred]**.

### STOP 2: question_tiers (QUE)
- Human: decide which QUE are primary (shown on LIVES, with the EVD, CLM and CVT that connect to them) and which are left out (they stay in `drafts.json` and the review workbook).
- In a terminal the run offers the review at once ("Review them now? [Y/n]"). Otherwise: `python3 pipeline/scripts/que_tier.py review RUN --by "Your name"`. Keys per question: Enter keeps the proposal, p/s/t sets primary/secondary/tertiary, w shows the wording in the paper, q saves and stops. After each paper you confirm. `que_tier.py status RUN` lists them; `que_tier.py confirm CITEKEY NAME` confirms after editing the file by hand.
- Where it is visible: `pipeline/config/que_tiers.json`; the proposed tiers are also in the Drafts tab of the review workbook (columns Question tier and On LIVES, per the stop text).
- Resume: `python3 pipeline/scripts/lives_run.py --resume RUN --approve question_tiers`. It is refused while any paper is unconfirmed. If all papers are already confirmed, a plain `--resume RUN` approves it too.
- If nobody acts: exit 3, status `awaiting_question_tiers`.

### STOP 3: node_review (QUE, CLM, EVD, CVT names)
- Opens: the run writes `RUN/node_name_review.tsv` (one row per node) and, if some EVD or CLM answers no question, `RUN/orphans_review.xlsx`.
- Human: in `node_name_review.tsv` fill columns `JP decision (approve / disapprove)`, `JP revision (wording)`, `JP note`. Columns shown to read: paper, type, id, name after restyling, first draft (if different), checks (writing rules, detail check, decision-model score).
- Apply: `python3 pipeline/scripts/node_review.py apply RUN FILE.tsv`. A revision replaces the text (status "edited by JP"); approve keeps it; disapprove without a revision marks the node "needs rewrite". `python3 pipeline/scripts/node_review.py status RUN` counts decisions. The apply step reads a TSV file, not a sheet link.
- Resume: `python3 pipeline/scripts/lives_run.py --resume RUN --approve node_review`. This is the only stop that never approves itself.
- What the approval checks: only that no node is "disapproved" without a revision. **A node nobody reviewed does not block the approval [inferred from the code].**
- Orphans (EVD or CLM with no question): `python3 pipeline/scripts/link_orphans.py RUN --decisions FILE.tsv`, then `--confirm FILE.tsv`. The docstring says the run is not approved until this is done; I found no check for it in lives_run.py.
- The stop text names `apply_node_edits.py`. That file does not exist in scripts/. The working command is `node_review.py apply`.
- If nobody acts: exit 3, status `awaiting_node_review`.

### STOP 4: link_review (links between QUE, EVD, CLM, CVT)
- Opens: `RUN/link_review.tsv`, one row per link of a kept node, links the models doubted first. Also the tab `Links (review)` of the review workbook.
- Human: fill `JP: link decision (keep / remove / change)`, `JP: new target id` (for change), `JP: corrected reason`, `JP: note`. Only flagged (doubted) links must have a decision.
- Apply (any one):
  - `python3 pipeline/scripts/link_review.py apply RUN SOURCE [--gid N] [--by NAME]`. SOURCE is a .tsv, .csv or .xlsx file, or a Google Sheet link shared "anyone with the link" (`--gid` picks the tab).
  - `python3 pipeline/scripts/link_review.py review RUN --by NAME` in the terminal (Enter keep, r remove, c change, s skip, q save and stop).
  - `python3 pipeline/scripts/link_review.py status RUN`.
- Resume: `python3 pipeline/scripts/lives_run.py --resume RUN --approve link_review`. Refused while a flagged link has no decision. If every flagged link has a decision, a plain `--resume RUN` also approves it.
- Removing or changing a link can change which nodes connect to a primary QUE; apply prints the kept-node count before and after.
- If nobody acts: exit 3, status `awaiting_link_review`.

### Stage 7b: caption check (free script, plus a model only when flagged)
- Runs when the next stop is prepared. Three local models (EmbeddingGemma 2, DNA-VL-STEER-2B, harrier-oss-v1-0.6b) vote on whether each table or figure crop matches its own caption; 2 of 3 is a match.
- If any crop is flagged: **Claude Sonnet 5.5**, API Anthropic, effort **medium**, role `caption_verify`, batch, $0.50 cap, one request per paper. Not counted in `spent_usd`.
- Files: `RUN/<paper>/caption_check.json` and `.tsv`, `caption_verify.json` and `caption_verify.tsv` (column `JP: crop goes with its caption? (yes/no)`). I did not find a command that reads that column back **[not confirmed]**; the flags are shown next to the nodes in the next stop.

### STOP 5: content_verification (QUE, EVD, CLM, CVT against the paper)
- Opens: `RUN/content_verification.tsv` and `RUN/content_verification.html` (text, quote, page, links, checks and source crops side by side). Only nodes that connect to a primary QUE are listed.
- Human (JP): for each node check statement, numbers, quote and page, links. Terminal: `python3 pipeline/scripts/content_verify.py review RUN --by NAME` (Enter accurate, p partly, n not accurate, o open crops, s skip, q save and stop). Or fill the TSV columns `JP: content accurate? (yes / partly / no)`, `JP: corrected text`, `JP: note` and run `python3 pipeline/scripts/content_verify.py apply RUN FILE.tsv`. `content_verify.py status RUN` counts decisions. A correction replaces the node text.
- Resume: `python3 pipeline/scripts/lives_run.py --resume RUN --approve content_verification`. Refused while a node has no decision, or was marked not accurate without a correction. If all are verified, a plain `--resume RUN` approves it too.
- This stop comes before quality ratings, so ratings and SRC pages are only built from content JP checked.
- If nobody acts: exit 3, status `awaiting_content_verification`.

### Stage 8: quality ratings (see section 3 for the detail)
- Done by: models. Raters **Gemini 4 Neon** (Google, medium) and **Claude Opus 5.5** (Anthropic, medium) rate blind; **GPT-6.2 Sol** (OpenAI, medium) decides rows where they differ. Prompts: rate-signals-v3, adjudicate-signals-v2.
- Mode: batch (stages `qs`, `qs_adjudicate`).
- Files: `RUN/<paper>/quality_signals.json` (every rating, quote, locator, confidence, screenshot in `RUN/<paper>/qs_crops/`).
- Skipped with `--skip qs`.

### Stage 9: verification of every extracted item
- Does: each extracted item gets scores from the three decision models; a model judge is called only when the three do not agree on the same side of 0.5. Item types: the six PIRD-OT slots of each finding (PIRDOT), quotes (QUOTE), QUE rewording against the original, CLM and CVT against their passage, and each quality rating against its quote (QUALITY).
- Judge: **GPT-6.2 Sol**, API OpenAI, effort **medium** (`verify_judge`) for items Neon produced (extraction items and Neon's or Opus's ratings). **Gemini 4 Neon**, effort **medium** (`verify_judge_alt`) judges what Sol produced (Sol's adjudicated ratings). A model never judges its own output; the code stops if the judge equals the extractor.
- Mode: batch since 2026-12-16 (`standard_stages` is empty); standard before. The key name `verify_sonnet` is old; the model is Sol or Neon.
- Then `add_image_scores`: **Liquid** (the decision model that reads images) scores each item that has a screenshot. Only digit comparisons on quotes vote; other image scores are shown but do not vote.
- Then `numbers_on_pages.run_numbers_check`: (1) numbers in statements not found in the cited pages' text are looked up on screenshots by Liquid (yes or no per number, with a one-digit control); (2) since 2026-12-12, every numbers entry that stage 2 marked `image_check` is read by **Gemini 4 Neon**, effort **low**, through the **Batch API** (standard calls when the run is in standard mode), `config/pipeline.json` `numbers_check`. Each distinct table or figure (paper, page, label) is cropped once with its caption (`RUN/<paper>/number_crops/`), with the following page(s) added when the table continues there, and sent once. Neon transcribes a table into rows and columns, or lists the numbers printed on a figure with their panel, series, category and measure (no estimates from bar heights). Code then looks each number up by row and column (`numbers_on_pages.table_lookup`, using the row and column names of `table_cells_check`) or by label (figures, `figure_lookup`), and compares strictly: the main number must be the cell's first number (or a percent printed in it) and every other number of two or more digits (SD, CI bounds) must also be in the cell; the same lookup with one digit changed must fail. A value that is one whole bracketed or ± part of the cell, written the same, also counts (the range 0.68–0.96 of '0.85 (0.68–0.96)', the percent 90.5 of '19 (90.5)', the SD 0.14 of '2.76(±0.14)'); a sign difference does not (0.16 is not -0.16). A read that comes back with no rows, or with a third or more of its numbers not located, is read a second time from whole pages (the block page, the cited pages and the page after), because a crop can miss a table whose caption is under it or cut off the spanning header rows; the transcription that confirms more numbers is kept and both rounds are paid (`stage_log.numbers_check.wide_pages_round`). A read cut off at the output budget is sent once more with 65,000 tokens, and batches are split to stay under Gemini's 19 MB inline limit. Result per number: 'confirmed by Neon' or 'not confirmed: JP check', written to `numbers_check.json` (`image_checked`) and onto the numbers entry in `picost.json` (`image_check_result`: reader, read_id, transcribed cell or value, match, control_rejected, why, cost share). Neon's transcriptions are kept in `RUN/<paper>/number_reads/`. Neon's cost counts toward the cap: nothing is submitted when spent plus the worst case passes `cap_usd`. `numbers_check.image_reader: "liquid"` switches back to the earlier Liquid yes or no check (kept for comparison; in the 2026-12-11 test Liquid found 47 of 70 known cells and Neon 66 of 70, 0 wrong). What is not confirmed goes to JP. Numbers that stage 2 found not to be table cells (`statement_check`, see stage 2) are not read by Neon: their values join the statement numbers of (1) and are listed per finding in `numbers_check.json` (`flagged[].statement_check_numbers`). `run_to_gsheet.py` builds a 'Numbers for JP (EVD)' tab from `numbers_check.json`: every image-checked number that is not confirmed and every statement number Liquid did not see, with the crop (picture, or an 'open screenshot' link with `--link-images` and `--link-map`), and two columns for JP: 'JP: number correct?' (dropdown: yes, correct where named; yes, but in another place; no, wrong value; no, not in the paper; cannot tell) and 'JP: note'. `numbers_redo.py` reruns stage 2, this step and the recheck of newly flagged findings on finished runs into a new run folder, without extracting again. Its source runs are the extraction runs (earlier redo folders are skipped). `--reuse-reads RUN` takes an earlier redo's Neon transcriptions and Liquid answers, at no cost, wherever the crop images are byte for byte the same (`numbers_on_pages.reuse_reads`, `same_images`); only changed crops are sent to Neon. `--recheck-not-reported-from RUN` adds the findings RUN rechecked while their metrics were 'Not reported'. `--project` stops after stage 2 and prints the cost projection.
- Files: `RUN/verification.json` (one score per model, majority, mean, agreement count).
- Skipped with `--skip verify`.

### Stage 10: code-only quality checks and export (`qs_export.py`)
- Free scripts (no Claude, GPT or Gemini): provenance and link checks, statistics checks, grounding quotes (section 3).
- **Pangram** (`pangram-4`, key `PANGRAM_API_KEY`) also runs here, once per paper (a stored result for the same PDF hash is reused). It sends the whole PDF text, references included, to Pangram. Skill-controls.md says Pangram runs "only when the Human Expert approves"; the code has no approval switch and runs it whenever the key is set.
- Files: `pipeline/provenance/provenance-quality-signals.json` (provenance and signals per citekey), `pipeline/provenance/quality-signal-screenshots/<citekey>/<signal>__<rater>.jpg`, `pipeline/provenance/cache/` (raw API answers, kept 30 days).
- Skipped with `--skip qs_export` (or `--skip qs`).

### Stage 11: finish
- Writes `RUN/<paper>/review.md` (spot check A list), sets status `awaiting_spot_check_a`, appends to `pipeline/runs/ledger.jsonl`, prints the timing report (`RUN/timing_report.md`).

## 3. After the run: review workbook, spot checks, vault

| Step | Done by | Command and files |
| --- | --- | --- |
| Build the review workbook | Script, no model | `python3 pipeline/scripts/run_to_gsheet.py RUN` writes `RUN/review.xlsx` locally. Upload to Google Sheets is a separate step (Drive connector; `--max-bytes` shrinks pictures for the 7 MB limit; `--link-images DIR` writes screenshots as files with links). `lives_run.py` never writes a Google Sheet. |
| Spot check A and B | Human | Spot check A: findings, flags, crops. Spot check B: drafted nodes, node-detail check, writing-rules failures; also the EVD rework, Low decision-model scores and Question groups tabs, and the yellow JP columns (per Skill-controls.md). |
| Mark the batch reviewed | Human | `python3 pipeline/scripts/lives_run.py --mark-reviewed RUN` . This frees the next batch. Run it only when JP says the review is done. |
| SRC pages | Model plus script | `python3 pipeline/scripts/write_src.py RUN [--paper P] [--citekey P=KEY]` , batch only. **GPT-6.2 Sol** (OpenAI, medium) writes, **Gemini 4 Neon** (Google, medium) judges each Findings bullet, **Claude Sonnet 5.5** (Anthropic, low) groups the Tools list (`--no-tools` skips it). Writes into `sysrev/dgraph/source/` (audits in `src-audits/`, crops in `src-attachments/`). Cap `--cap-usd` 1.0 per stage; cost is not added to the manifest. It refuses before any call while the `link_review` or `content_verification` stop is open (override `--allow-unverified`), and it needs confirmed question tiers (override `--all-nodes`). |
| Node pages | Script, no model | `python3 pipeline/scripts/write_nodes.py RUN PAPER_FOLDER CITEKEY [--dry] [--all-nodes]` writes QUE, CLM, EVD, CVT pages into `sysrev/dgraph/<type folder>/`. It never overwrites a non-empty page it did not write. It needs confirmed tiers (or `--all-nodes`). It does not check the review stops itself **[inferred]**. |

Your standing rule (from your notes, not from the code): ratings, screenshots and nodes stay in the Google Sheets until you validate them, and only then go to the vault and repo. The two writing scripts do not enforce that; it is a human decision to run them.

## 4. Quality ratings: free script checks and model-based checks

### 4.1 Free script checks (no model)

| Check | Where | What it produces |
| --- | --- | --- |
| Quote found in PDF, repair, page fix | Stage 2 | Each quote gets match = exact, letters_digits, repaired or not_found; page and printed page from the page map. |
| Numbers on the page, numbers-list gaps | Stage 2 and `numbers_on_pages` | Flags such as number_not_in_pdf_text. |
| Writing rules | Stage 7 | Pass or fail per node (length, parentheses, brackets, all caps, quote, link reasons, no em dash). |
| Caption match | Stage 7b | 3 local embedding models vote crop against caption. |
| Provenance items | `qs_export.py`, `provenance/run_provenance.py` | Up to about 17 item kinds per paper, each with status ok, flag or unavailable, a result sentence, source URL and date. Kinds: retraction, author-track-record, self-citation, references-retracted, funding-affiliations, doaj, citations, pubpeer, peer-review-status, links (plus one item per bad link), code-repo, data-repo, fair-code, fair-data, fair-data-github (only when data is on GitHub), registration, live-links. Sources: OpenAlex, Crossref, DOAJ, OpenCitations, PubPeer, GitHub, GitLab, Software Heritage, Zenodo, OSF, ClinicalTrials.gov, PROSPERO, ISRCTN, AsPredicted, and the paper's own links. A failed network call is recorded as unavailable and never stops the run. |
| Statistics checks | `qs_export.stat_item` | 18 scripted checks over the PDF passages (percent sums, GRIM and others per Skill-controls.md); result "clues for a person", not proof. |
| Grounding quotes | `provenance/quotes.py` | Sentence from the PDF and text read from the checked source, for every scripted row. |
| Derived rows | `src_sections.signals_table` (SRC step) | The 8 rows registration, protocol, ethical-approval, funding-disclosure, coi-disclosure, code-check, data-repo-check, prompt-engineering take their value from the TRIPOD-LLM rows and scripts, not from a separate rating (prompt-engineering by a rule on TRIPOD 9a and 6c). |
| SRC page audit | `write_src.py` | Numbers, quotes, links, tables compared to the PDF, no model. |

### 4.2 Model-based ratings

Counts from lives_stages.py: `SIGNALS` holds 26 quality-signal definitions plus 40 TRIPOD-LLM items (tripod_items.py) = 66. Eight of the 26 are derived (above), so the raters rate **18 quality signals and 40 TRIPOD-LLM rows = 58 ratings per paper**. (Older text in Skill-controls.md says 67 rows; the code gives 66 defined, 58 rated.)

Quality signals rated by models (18): construct-validity, internal-validity, external-validity, statistical-rigor, reproducibility, baseline-adequacy, human-baseline, train-dev-test, ablation-experiments, confidence-intervals, chance-corrected-metrics, multiple-comparisons, data-leakage, statistical-power (sample size justification), effect-size, exact-p-values, spin, study-type.

| Role | Model, API, effort | Mode | How it works |
| --- | --- | --- | --- |
| Rater 1 (`raters`, key neon) | Gemini 4 Neon, Google, medium | batch | Reads the whole PDF. One request per paper for the 18 signals and the 40 TRIPOD rows (60,000 output tokens; two requests of 24,000 before 2026-12-16). Reports rating, quote anchors, locator and confidence. |
| Rater 2 (`raters`, key opus) | Claude Opus 5.5, Anthropic, medium | batch | Same request, blind to Neon. Opus is used nowhere else. |
| Adjudicator (`qs_adjudicator`) | GPT-6.2 Sol, OpenAI, medium | batch | One request per paper covering only the rows where the raters differ or one gave no valid rating. Sees both answers in random order. Three different ratings give "no majority". |
| Fallback (`qs_fallback`) | GPT-6.2 Sol, OpenAI, high | not used | Only used when exactly one rater is configured. With two raters the code does not use it. |
| Max-accuracy mode | three raters | off | `quality_signals.max_accuracy` is false. |

Requests for 5 papers: 10 rater requests (5 to Google, 5 to Anthropic) plus up to 5 adjudication requests.

Things to know:
- In two-rater mode the raters' confidence (high, medium, low) is stored but does not send a row to the adjudicator. Only a difference does. The `needs_human` status exists only in the one-rater mode, which is not active **[inferred]**.
- If both raters agree on a wrong rating, no model checks it again except the verification stage (4.3) and your spot check.
- Each quote is located in the PDF text (`quote_found`) and cropped to a highlighted screenshot. A rating with no found quote is not sent to verification.

### 4.3 Other model-based checks in the run

| Check | Model, API, effort | Mode |
| --- | --- | --- |
| Extraction | Gemini 4 Neon, Google, high | batch |
| Quote check on screenshots | GPT-6.2 Sol, OpenAI, low | standard |
| Recheck of flagged findings | GPT-6.2 Sol, OpenAI, high | batch |
| Adjudication of disagreements | Claude Sonnet 5.5, Anthropic, high | batch |
| Decision models (checks, EVD check, verification first pass) | Perplexity Decider 1.3, Liquid d1.3-ultra (or d1.2-ultra), Baseten bison-1 | plain HTTP calls |
| Vision check of every finding | GPT-6.2 Sol, OpenAI, medium | standard |
| Vision dispute | Claude Sonnet 5.5, Anthropic, medium | standard |
| Draft (EVD, QUE, CLM, CVT) | GPT-6.2 Sol, OpenAI, medium | batch |
| Node-detail check | Gemini 4 Neon, Google, medium | batch |
| EVD rework (score below 0.60) | Gemini 4 Neon, Google, medium | standard |
| Question merge judgement | Claude Sonnet 5.5, Anthropic, medium | standard |
| Question tiers, link reasons | Claude Sonnet 5.5, Anthropic, high | batch |
| Caption verify (flagged crops only) | Claude Sonnet 5.5, Anthropic, medium | batch |
| Verification judge | GPT-6.2 Sol (or Neon for Sol's own output), medium | standard |
| Image scores | Liquid decision model | HTTP |
| AI-writing check | Pangram pangram-4 | HTTP |

Effort detail read from llm_batch.py: for Anthropic requests, effort high and medium both send the same setting (adaptive thinking); there is no separate level, and low sends no thinking setting. OpenAI gets `reasoning.effort` and Gemini gets `thinkingLevel` as written in the table. Only the standard question-merge call passes Anthropic's `output_config.effort`.

## 5. Cost, caps, caching and failure behaviour

### 5.1 Cap and estimates
- `cap_usd` = 12.0 per batch (config/pipeline.json). `--cap` can lower it, never raise it. The pipeline.json notes say 12.0 was set for a four-paper test and "revert to 6.0 unless JP says otherwise"; nothing reverted it.
- Before each stage the runner adds the **worst case** (all input tokens plus the full output budget) to the spend so far. If that passes the cap it stops before submitting anything. After each stage the actual figure is added.
- Prices come from models.json list prices. `price_source` for Neon and Sol is "third-party pages" or a page read on a given date, and `verified` is null for both. **Costs are estimates built from provider-reported token counts times list prices. They are not invoices and not measured against a bill.**
- Input tokens are estimated as characters divided by 3.5 plus a per-page figure (1,400 per page for Google and OpenAI, 2,800 for Anthropic).
- The dry run prints, per stage, expected and worst case: for stages 1, 4, 5 (all papers shown, although stages 4 and 5 run only for flagged findings). For checks, draft and quality ratings it prints rough formulas, labelled "not measured on a real paper yet": checks 0.15 dollars per paper, draft 1.9 per paper, ratings 0.25 per paper plus 0.015 per page (all times 0.5 in batch mode; worst case 1.4 times that). It prints nothing for question merges, tiers, link reasons, caption verify, quote check, verification, Pangram. Then the page count, text layer and size per PDF, and "total expected, worst case, cap".
- What the cap covers: stages that go through the run's own dispatch (stages 1, 3 to 5, 6 vision, 7 draft, 8 ratings, 9 verification judge and cut-off retries), plus the decision-model tokens of stage 6 at a flat $0.042 per million tokens. **Not covered by the cap or by `spent_usd`:** question merge ($0.10 own cap), question tiers ($0.50), link reasons ($0.50), caption verify ($0.50), the decision-model calls of the draft check and verification, Liquid image scores, Pangram, and everything `write_src.py` does.
- The cap covers calls made by this runner only. A monthly limit set on each provider project is a second fence (suggested in the code comments; I cannot see whether JP set them).

### 5.2 Prompt caching
- On by default: `prompt_caching` = true in config/pipeline.json (set false to switch off).
- Anthropic only: the runner marks the system prompt and the PDF as cacheable when two or more requests of one call share them (5-minute cache for 2 requests, 1-hour for 3 or more). A prefix used once is never marked, because a cache write costs 1.25 to 2 times a normal read. With 5 papers the shared system prompt of the rating stage (2 raters) is the main case **[inferred]**.
- OpenAI and Gemini cache automatically and cannot be switched off by the runner; it only records the cached token counts.
- Cost estimates and the cap use full input prices and assume no discount. The manifest records `cache_read_tokens` and `cache_write_tokens` for stages that go through the main dispatch. The config says the effect is unmeasured until a real run reports them.

### 5.3 Failure behaviour
- **Cut-off ladder** (every model stage): a request ending with MAX_TOKENS, max_tokens, CONTINUATION, incomplete or length is sent again (1) in the same mode at medium effort (low if it was already medium) with the model's largest output budget, then (2) in standard mode with the largest budget, then (3) marked "needs JP". Retries are separate stages named `<stage>_cut1` and `<stage>_cut2` in the manifest and are paid and counted. A paper marked needs JP is stopped at that stage and does not count as a failed paper.
- **Stop-the-batch rules** (run ends with status `stopped`, exit code 2, batch jobs still running are cancelled, uploaded Gemini files are deleted): spend over the cap; a stage in stages 1, 4, 5 costing more than 1.5 times expected; two or more papers failed a stage; over 25% of one paper's quotes not found; a file named STOP in the run folder (`touch /Users/ppatel/living-synthesis/pipeline/runs/RUN/STOP`). Remove the STOP file before resuming or the run stops again **[inferred]**.
- **Stragglers**: in stages with 8 or more requests, once all but about 10% have finished, the rest get 5 more minutes, then the batch is cancelled, finished results are kept and the missing ones go to human review. Standard-mode parallel runs use the same 10% and 5-minute rule.
- **Failed paper**: a paper that fails a stage gets a `failed` note in the manifest. Every later stage skips it, and a resume skips it too. A resume does not retry a failed paper; it only finishes stages not yet done for the other papers. Two or more failed papers stop the run. To retry a failed paper, start a new run that contains only that paper. A paper stopped with status 'needs JP' (output cut off after every retry) is not counted as failed and does not trigger the two-paper stop.
- **Resume**: `python3 pipeline/scripts/lives_run.py --resume RUN`. Stages marked done are skipped; a batch job that was already submitted is picked up again, not paid twice. `--resume RUN --new-batch [--cap N]` starts a new batch of the same run with a fresh cap; the earlier spend is kept in `spent_previous_batches`. Ctrl-C sets status `interrupted` (exit 130).
- **Exit codes**: 3 = waiting at a review stop, 2 = stopped by a stop rule, 130 = interrupted.

## 6. Providers and key names

The keys file is `/Users/ppatel/.config/lives-ai-raters/.env`. Only variable names are listed here. Never print or copy values.

| Provider | Used for | Key name |
| --- | --- | --- |
| Google (Gemini API) | Gemini 4 Neon: extraction, node check, EVD rework, SRC judge | `GEMINI_API_KEY` |
| OpenAI | GPT-6.2 Sol: quote check, recheck, vision, draft, quality adjudication, verification judge, SRC writer | `OPENAI_API_KEY` |
| Anthropic | Claude Sonnet 5.5 and Opus 5.5 | `ANTHROPIC_API_KEY` |
| Perplexity | Decision model Decider 1.3 | `PERPLEXITY_API_KEY` |
| Liquid AI | Decision model d1.3-ultra or d1.2-ultra | `LIQUID_API_KEY` |
| Baseten | Decision model bison-1 | `BASETEN_API_KEY` |
| Pangram | AI-writing check | `PANGRAM_API_KEY` |
| OpenAlex | Provenance lookups | `OPENALEX_API_KEY` |
| Tinker | Inkling 2 Small; listed in models.json but not assigned to any role | `TINKER_API_KEY` (not needed for this workflow) |

Keys for Anthropic and OpenAI are read by their Python packages from the environment, loaded from the keys file by `call_logger.load_env()`. The three decision-model keys are required: the run refuses to start without them.

## 7. Where JP works

| Step | File or sheet | What to check | Command |
| --- | --- | --- | --- |
| Before starting | Earlier runs in `/Users/ppatel/living-synthesis/pipeline/runs/` | Earlier batches marked reviewed | `python3 pipeline/scripts/lives_run.py --mark-reviewed RUN` |
| Dry run | Terminal output, `RUN/manifest.json` | Expected and worst-case cost against the $12.00 cap; page counts and text layer per PDF | `python3 pipeline/scripts/lives_run.py PDF1 ... PDF5 --dry-run --run-id NAME` |
| Start | Terminal | Answer prompts; use `--no-screen` | `python3 pipeline/scripts/lives_run.py PDF1 ... PDF5 --no-screen` |
| Stop 1, QUE merges | `RUN/question_merge_proposals.tsv` | Whether each cluster is truly the same question; wording | `question_merges.py --decide QM-nn merge [--wording "..."]` or `separate`; then `lives_run.py --resume RUN` |
| Stop 2, QUE tiers | `pipeline/config/que_tiers.json`, Drafts tab | Primary or not, for each QUE | `que_tier.py review RUN --by NAME`; then `lives_run.py --resume RUN --approve question_tiers` |
| Stop 3, node names (QUE, CLM, EVD, CVT) | `RUN/node_name_review.tsv`; `RUN/orphans_review.xlsx` | Names against the Skill-templates.md styles; check column; nodes with no question | `node_review.py apply RUN FILE.tsv`; optional `link_orphans.py RUN --decisions FILE.tsv`; then `lives_run.py --resume RUN --approve node_review` |
| Stop 4, links | `RUN/link_review.tsv` or sheet tab `Links (review)` | Each doubted link: keep, remove, change | `link_review.py apply RUN SOURCE [--gid N]` or `link_review.py review RUN`; then `lives_run.py --resume RUN --approve link_review` |
| Stop 5, content (QUE, EVD, CLM, CVT) | `RUN/content_verification.html`, `RUN/content_verification.tsv` | Statement, numbers, quote, page, links against the source crop; caption flags | `content_verify.py review RUN --by NAME` or `content_verify.py apply RUN FILE.tsv`; then `lives_run.py --resume RUN --approve content_verification` |
| After the run | `RUN/review.md` per paper; `RUN/timing_report.md` | Flagged and NEEDS JP findings first | none |
| Review workbook | `RUN/review.xlsx`, then the uploaded Google Sheet | Spot check A and B; quality ratings tab (neon, opus, sol, final); verification tab; rows with no majority; quotes not found | `python3 pipeline/scripts/run_to_gsheet.py RUN` |
| Close the batch | `RUN/manifest.json` (`jp_review`) | Say "done" only after all review | `lives_run.py --mark-reviewed RUN` |
| Publish | `sysrev/dgraph/source/`, `sysrev/dgraph/<type>/` | SRC and node pages after JP validates the sheets | `write_src.py RUN`; `write_nodes.py RUN PAPER CITEKEY` |

(All commands are shown relative to `/Users/ppatel/living-synthesis`, with `python3 pipeline/scripts/` in front of each script name.)

## 8. What I could not confirm from the code

1. **Real cost and time.** I read no finished run's manifest and ran nothing. Every dollar figure, the batch waiting times and the "rough" dry-run formulas are unmeasured. The only timing text I found is in Skill-controls.md (about 25 minutes for four papers in standard mode), which is a document claim, not code.
2. **Model ids and prices.** models.json lists `gemini-4-neon`, `gpt-6.2-sol`, `claude-opus-5-5` and `claude-sonnet-5-5`. `verified` is null for Neon and Sol and their price source is a third-party page. I cannot check from code that the providers accept these ids.
3. **Which Liquid model runs.** The startup probe picks `d1.3-ultra` or falls back to `d1.2-ultra`; which one answers depends on the API at run time.
4. **What the "effort" levels do at Anthropic.** The code sends the same adaptive-thinking setting for high and medium. Whether the provider treats them differently is not visible in the code.
5. **Resolved 2026-12-05.** A resume never retries a failed paper; the stale comment in `build()` and the stop message were corrected, and the Failed paper section above explains it.
6. **node_review approval is weaker than the stop text.** It checks only for nodes disapproved without a revision. Whether an unreviewed node is acceptable to you is for you to decide. I also found no code that enforces the orphans step before approval, although the orphans docstring says so.
7. **`apply_node_edits.py`** is named in the node_review stop message and does not exist. I assume `node_review.py apply` is the intended command.
8. **Google Sheet round trip.** Only `link_review.py apply` can read a Google Sheet (a link-shared URL). `node_review.py apply`, `content_verify.py apply` and `question_merges.py --decide` do not read the sheet. The stop texts say the Drafts tab holds the node names and tiers; I did not read `run_to_gsheet.py` enough to confirm the column names of that tab or that edits made there can be fed back. The caption-verify column `JP: crop goes with its caption? (yes/no)` has no reader that I found.
9. **Dry-run side effects.** The two effects in section 1 (the Liquid probe, and a dry-run folder blocking the next batch) come from reading code, not from running it.
10. **Helper stops.** If the worst case of question tiers, link reasons or caption verify passes its $0.50 cap, the helper exits with a plain error (not a stop with a status) [inferred]. I did not compute whether 5 papers can reach it.
11. **Resolved 2026-12-05 (JP).** Pangram runs automatically in the quality signals phase, once per paper; Skill-controls.md now says so.
12. **Prompt contents.** I did not read the prompt files in `pipeline/prompts/`, so I cannot say exactly what each model is told to flag or how it decides.
13. **Write scripts in full.** For write_src.py and write_nodes.py I read the header, the argument list, the stop checks and `run_stage`, not the page assembly. The folders they write to come from those parts.
14. **Prompt caching effect and provider monthly limits.** The config says caching is unmeasured; I cannot see the provider-side monthly limits.
15. **Batch expiry.** What happens when a provider batch is cancelled or expires (`poll_batch` returns failed) is a stop with status `stopped`; I did not check each provider's own expiry rules.
16. **selftest.py** (the offline check the docs say to run after any change) was not run, because you asked for no changes and no calls.

- 2026-12-12 (JP): the free cell lookup (scripts/table_cells_check.py) spells Greek letters out before comparing labels (Δ, ∆ and 'Delta' match; κ and 'kappa'), and it rejects a value whose sign differs from the cell's first number (20.6 is not −20.6), the rule Neon's comparison already had. Found on Zhang 2026 EVD F12 (Table 18 prints −20.6 and −7.3 in its Δ column; the extraction had 20.6 and 7.3 and column 'Delta'). Zhang F12 corrected in runs/2026-12-12_numbers-redo3 after JP saw the PDF screenshots (backup picost.json.pre-zhang-f12). In redo 3 this confirms 14 more numbers with a Greek column or row label at no cost (12 in Xi 2025, 2 in Zhang 2026); no confirmed cell changed to a sign mismatch.
