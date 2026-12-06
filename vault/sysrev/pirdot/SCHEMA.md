# PIRD-OT JSON schema (version 2.0)

Replaces the PICOST schema (`sysrev/picost/SCHEMA.md`, version 1.0, kept unchanged as legacy) for new extractions, from JP's decision of 2026-12-04. One file per EVD node, named `<EVD-id>.json`. The markdown vault stays the source of truth for the EVD statement. The prompt that fills these fields is `pipeline/prompts/pirdot-v1.md`.

PIRD-OT means Population, Index test, Reference test, Diagnosis of interest, Outcome, Timeframe.

## Fields

Fields that are not in the slot table are the same as in PICOST 1.0 (the `numbers` items and the `locator` object are unchanged).

| Field | Type | Meaning |
|---|---|---|
| `schema_version` | string | Always `"2.0"` for this layout. |
| `evd_id` | string | Vault EVD node id, e.g. `EVD-019`. Unchanged. |
| `evd_title` | string | The EVD node title at the time of writing. Unchanged. |
| `citekey` | string | Citekey of the source paper. Unchanged. |
| `source_id` | string | Vault SRC node id of that paper. Unchanged. |
| `finding` | string | The EVD statement. Unchanged. |
| `P` | string | Population: the research outputs the AI was run on in this finding (manuscripts, peer reviews, citations; proposals, ethics-review materials and student coursework are not eligible), with size, field and year when stated. At most 30 words. |
| `I` | string | Index test: the AI system, prompt and decision rule under test, with model names and versions as the paper gives them. At most 30 words. |
| `R` | string | Reference test: what the AI output is compared with (inserted errors, expert adjudication, human reviewer scores, editorial decisions, another model). At most 30 words. |
| `D` | string | Diagnosis of interest: the manuscript defect, review attribute or judgement the AI is meant to detect or make (the quality judgement). At most 30 words. |
| `O` | array | Outcome: the effect sizes for accuracy, consistency, time and cost. Stored in the field `metrics` (one object per reported metric, described under `metrics[]` below); the extraction prompt calls this slot O and the field `metrics`. Empty when the finding reports no metric. |
| `T` | string | Timeframe: study period, data collection dates, and the model or version dates evaluated. `Not reported` when the paper is silent. |
| `context` | string | Setting details that qualify the finding (subset, prompt condition, rater group, language). Empty string if none. |
| `metrics` | array | The storage field of the Outcome slot (O): one object per reported metric (below). Empty when the finding reports no metric. |
| `task_type` | string | Once per paper, one of the 10 labels in `pirdot-v1.md` rule 10 (or `Other`). |
| `numbers` | array | Individual numeric values, one object each. Unchanged from PICOST 1.0. Every metric value also appears here. |
| `locators_status` | string | Unchanged: `legacy-not-recorded`, `partial` or `complete`. |
| `origin` | string | Where the record came from. Unchanged. |
| `extraction_model` | string or null | Model that extracted the record. Unchanged. |
| `verified_by` | string or null | Person who checked every number against the PDF. Unchanged. |
| `verified_on` | string or null | Date of that check (`YYYY-MM-DD`). Unchanged. |

Removed from PICOST 1.0: `C` (Comparator, replaced by `R`), `O` as a free-text string (the Outcome slot O is now the structured `metrics` array), `S` (Study design; the paper-level `task_type` and the finding's `context` carry what is still wanted).

### `metrics[]` items

| Field | Meaning |
|---|---|
| `outcome` | Exactly one of `accuracy`, `consistency`, `time`, `cost`. |
| `measure` | The metric as the paper names it (for example `F1`, `Cohen's kappa`). |
| `value` | The value as written in the paper. |
| `unit` | `proportion`, `%`, `minutes`, `USD`, `none` and so on. |
| `pdf_page` | PDF page where the value appears (position in the file, first page = 1). |
| `table_or_figure`, `row`, `column` | Location, as in the `locator` object of PICOST 1.0. |

Anything the paper does not state is the string `Not reported`.

## Legacy records

The 77 files in `sysrev/picost/` are PICOST 1.0 records imported on 2026-11-24. They were not converted: a Comparator is not always a Reference test, and the old free-text Outcome cannot be split into metrics without re-reading the papers. Re-extract them with `pirdot-v1.md` when JP asks.
