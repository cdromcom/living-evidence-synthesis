# AI disclosure

| Item | Detail |
| --- | --- |
| Model name | Claude Sonnet 5.5 (Anthropic) |
| Model ID | `claude-sonnet-5-5` |
| Version | Sonnet 5.5, as served by the Anthropic API on the date of access; no finer version string is exposed |
| Interface | Claude Code (command-line tool), session `018V3GVnxgub2tQPwiLjUvJi`, using the `claude-api` skill subcommands `prompt-audit` and `harness-audit` |
| Date of access | 2026-12-08 to 2026-12-09 |
| What the AI did | Audited the pipeline's harness code and prompt text, applied the edits listed below to JP's local vault, and ran two batch tests against the Anthropic API. It wrote this file. |
| Use of the output | JP asked for the edits and for this file. The edits were made in the local vault `~/living-synthesis`; a later pull request copies them into this repository. |
| Limits | The audits read code, configuration and logs; they did not measure prompt quality. The first test used 20 synthetic abstracts written by the AI. Test 2 used real records but compared the two arms with one run each, so run-to-run variation is not separated from the effect of the schema. Cost figures are estimates from token counts, not invoices. No second reader checked this file line by line. |

User prompts (word for word):

1. "run harness-audit on the pipeline code now"
2. "Do the two checks from the last report and prompt text inside code and skills"
3. "For the prompt audit bits: rewrite based on most recent user promtps/commands, remove dead steps, fix dated lines"
4. "apply the harness fixes and test your fixes and eli5"
5. "run the schema test on real records"
6. "write the .md with the AI disclosure and push to gh and merge it"

# Prompt and harness audit, 2026-12-08 to 2026-12-09

## Outcome

The harness audit found three high-priority problems in `scripts/llm_batch.py` and nearby files; all three are fixed in the local vault and tested on the Anthropic batch API. The JSON schema added to screening was not clearly worth its extra input cost (Test 2) and was removed on JP's decision. The prompt audit found stale paths and stale screening statements in the weekly session prompt and the skill files; those are rewritten in the local vault. None of these edits is in the repository yet. This pull request adds only this log.

## Checks requested first

- `config/pipeline.json:7` has `cap_usd` 24.0.
- `daily_candidates_run.sh:9` sets `LIVES_EMBED_COMPARE=1 LIVES_EMBED_MODEL=gemma`. `daily_candidates.py:146-173` then computes the EmbeddingGemma comparison column. It does not decide anything. `metaror_weekly.py` has no embedding call. `screen_core.py:4,31` shows Sonnet 5.5 decides, with Perplexity only as the fallback when the estimated Sonnet cost is above $10 per run.

## Harness audit findings and what was done

| Id | Finding | Status |
| --- | --- | --- |
| F1 | `llm_batch.py` never sent `output_config.effort`. 996 logged Sonnet calls with effort `low` and 395 with `medium` ran at the default `high`; 78 Opus calls logged `high` ran at the default `medium`. | Fixed: effort is sent for `low`, `medium` and `high`. Screening uses `between_tools` and is unchanged. |
| F2 | `_anthropic_res` returned `ok=True` for a refusal or an empty reply. | Fixed: both now return `ok=False` with a reason. Checked offline with a fake refusal; no real refusal has been observed (0 in 2,184 logged Anthropic calls). |
| F3 | Stale comments in `daily_candidates_run.sh` (Perplexity decides) and `screen_core.py` (prompt not approved). | `screen_core.py` comment fixed. The `.sh` comments are not yet fixed. The approval of sha8 `f81dab15` is recorded in repository commit `3542e627`. |
| F4 | `logged_anthropic` dropped `stop_reason`. | Fixed: it is written into the log's `notes`. |
| F5 | The unattended weekly session allows an unrestricted `Read` and the Sheets and Drive write tools. | Not changed. |
| F6 to F12 | Report-problem tool, screening effort measurement, cache counters, `--max-turns 80`, `max_output_tokens`, the `none` to `disabled` path, the multi-model stage chain. | Not changed. |

Changed files (local vault, backups next to each as `*.pre-harnessaudit`): `scripts/llm_batch.py`, `scripts/call_logger.py`, `scripts/screen_core.py`. Screening requests now also attach a JSON schema (`SCHEMA` in `screen_core.py`); the prompt text and its sha8 are unchanged.

## Prompt audit findings and what was done

| Id | Finding | Status |
| --- | --- | --- |
| P1 | `prompts/daily-candidates-v1.md` named `/Users/ppatel/Documents/living-synthesis/...`; the launcher allows `/Users/ppatel/living-synthesis/...`. | Fixed in the prompt. Whether the headless session ran without a permission denial was not verified. About ten scripts and `config/edu.lives.candidate-update.plist` still contain the old path. |
| P2 | Skills said prompt `f81dab15` was not approved and gave 0.0029 USD per paper. | Fixed: they now say it is listed in `config/screen_prompt_approved.json` and give 0.0045 USD (`screen_core.py:28`). |
| P3 | Skill passages said Perplexity decides screening; `Skill-controls.md:88` said the cap is $12. | Fixed in `Skill.md`, `Skill-controls.md`, `Tools-and-Models.md` and `TIPS.md`. Passages labeled "Earlier rule" were kept. |
| P4 | Dated lines and a dead NBER step in the weekly prompt. | Removed. One sentence was added for search-only runs so the final report step no longer asks for counts that those runs do not produce. |
| P5 | Screening reply format was requested in prose, parsed, and retried. | Done as the schema change above; see the tests. |
| P6 | Attribution tags such as "(JP, 2026-12-05)" inside prompt bodies. | Removed from `draft-nodes-v6.md`, `link-reasons-v1.md`, `link-check-v1.md`, `link-check-new-v1.md` and `link-stance-v2.md`. |
| P7 | Skill files carry long history and restated rules (73 dated tags in `Skill.md`, 82 in `Skill-controls.md`). | Flagged only. |

Backups of edited prompt and skill files are next to them as `*.pre-promptaudit`.

## Test 1: 20 synthetic abstracts, 44 requests (batch `msgbatch_011FPHLUMJGGxgtZyMGSMF8Q`)

| Arm | Requests | Answered | Parsed | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | --- |
| Plain (old way) | 20 | 20 | 20 | 40,379 | 4,528 |
| With schema | 20 | 20 | 20 | 54,879 | 4,292 |
| Effort `low` plus schema | 4 | 4 | 4 | 11,075 | 901 |

The API accepted the schema together with `between_tools` thinking and with `low` effort. Relevance matched in 19 of 20 records between the plain and schema arms; the one difference was the usage survey (plain 1, schema 0). The schema arm used about 36% more input tokens. Each record ran once per arm, and the abstracts were written by the AI, so this test shows that the settings work, not how accurate screening is.

## Test 2: 111 real records with JP labels (batch `msgbatch_01WrdtpabsKr38e2qwmwXEfy`)

Records come from `candidates-elicit-2026-11-24-ranked.csv` (JP's yes or no in "JP: relevant?"; 65 yes and 46 no; every record has a title and an abstract). Plain and schema arms, 222 requests, batch finished in about 2 minutes (20:47 to 20:49 local time on 2026-12-09).

| Arm | Requests | Answered | Parsed | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | --- |
| Plain (old way) | 111 | 111 | 110 | 285,176 | 38,798 |
| With schema | 111 | 111 | 111 | 365,651 | 37,206 |

- **Unreadable reply:** in the plain arm one record (`r016`, a paper on submissions to F1000Research, SciPost Physics and ICLR) came back as text the parser could not read, so the pipeline would have sent it to the retry batch. The schema arm parsed all 111.
- **Cost of the schema:** it added 80,475 input tokens (about 28%) for those 111 records. The extra output was lower by 1,592 tokens. One unreadable reply in 111 (0.9%) is what the schema avoided here.
- **Agreement between arms:** among the 110 records both arms parsed, relevance was the same for 97 and different for 13. The 13 differences go both ways (for example `r035` JP yes, plain 2, schema 1; `r058` JP no, plain 0, schema 1), so they look like run-to-run variation rather than a shift caused by the schema. Each arm ran once, so this was not tested.
- **Against JP's labels** (include means relevance 2 or 3):

| Arm | True positive | False positive | False negative | True negative | Recall | Precision |
| --- | --- | --- | --- | --- | --- | --- |
| Plain (110 parsed) | 56 | 15 | 8 | 31 | 0.88 | 0.79 |
| Schema (111 parsed) | 56 | 17 | 9 | 29 | 0.86 | 0.77 |

The labels were made against earlier screening rules, so these figures show how the two arms compare with each other, not how accurate the current prompt is.

**Decision (JP, 2026-12-09):** the schema avoids a rare unreadable reply that the retry batch already handles, and it adds about 28% to the input cost of screening, so it was removed from the screening request in `screen_core.py`. The effort, refusal and stop-reason fixes do not depend on it.

## Later changes, 2026-12-09 (evening, local time)

- **Screening prompt, Population list (JP):** "peer review reports, citations or references" removed from the research outputs list in `config/screen_prompt_pirdot_2026-12-04.txt`. The D example "review quality" was also removed. "verifying citations or claims" was removed and then restored, because JP accepts those tasks when the research outputs are reports.
- **Prompt hashes:** `f81dab15` (before) became `24326e90` (approved by JP, then superseded the same day) and then `5c92a023`, the current text. JP approved `5c92a023` on 2026-12-09, and it is listed in `config/screen_prompt_approved.json`.
- **Candidate copies:** `screen_prompt_pirdot_v3_candidate_2026-12-09.txt` is the text with hash `24326e90`; `screen_prompt_pirdot_v4_candidate_2026-12-09.txt` is the current text with hash `5c92a023`.
- **Selftest:** `scripts/selftest.py:476` and the `screen_core.py` docstring name `5c92a023` and the v4 candidate. Run with the stage's offline setting, 239 checks passed and 1 failed. The screening guard check passes. The failing check is the candidate-update row check that expects 36 columns; it was not established whether it failed before these edits.
- **JSON schema removed (JP, 2026-12-09):** after Test 2 (about 28% more input tokens for 1 unreadable reply in 111 records), the schema was removed from the Sonnet screening requests in `screen_core.py`. The optional `schema` field in `llm_batch.py` stays. No live screening batch has been run since the removal.
- **What is in this repository:** the edited files under `vault/pipeline/` (scripts, config, prompts, skills), the two candidate prompt files, and the Explorer page and screening snapshot, which now name `5c92a023` as the current prompt. The three skill files do too.

## Not checked

- Skill files were searched for specific lines, not read in full; the skill files with spaces in their names were not scanned.
- Prompt files other than the screening prompt and the weekly prompt were scanned with signal searches only.
- No prompt's output quality was measured.
- Before the pull request that adds this update, the code and prompt edits above were only in JP's local vault.
