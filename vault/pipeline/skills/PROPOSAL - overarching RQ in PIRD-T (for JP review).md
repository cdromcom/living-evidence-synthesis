---
author: Claude (Sonnet 5.5), for JP
created: 2026-12-04
page_type: proposal
status: proposal for JP to review; nothing here is applied. `pipeline/provenance/overarching-rq.json` is unchanged.
---

# Overarching research question (the question every QUE links to): PICOST wording next to a PIRD-T wording

JP's decisions of 2026-12-04 (the overarching question "may be in PIRD(-T) format", and the extraction schema is PIRD-T). PIRD-T means Population, Index test, Reference test, Diagnosis of interest, and T = Timeframe (models improved over time). The wording below is a draft for JP to rewrite. The overarching question must be written by human experts, so the PIRD-T text is a proposal, not a replacement.

## 1. Side by side

Sources: `pipeline/provenance/overarching-rq.json` (the `picost` list), `pipeline/prompts/que-tier-v2.md` (which letters a primary QUE may name) and `pipeline/templates/T - Question.md` (line 23, `answers_RQ`).

| Slot | Current PICOST wording (from `overarching-rq.json`) | Proposed PIRD-T wording |
|---|---|---|
| P | Population: "Scholarly abstracts, preprints and full research reports (journal articles, conference proceedings, scholarly coursework), as well as research proposals and ethics-review materials" | Population: the same text, unchanged |
| I | Intervention: "Large language models (LLMs), pretrained language models (PLMs), other NLP models, fine-tuned systems and AI agents" | Index test: the same list of AI systems, plus the prompt and decision rule when the paper states them |
| C / R | Comparison: "Not specified in the question; the benchmarks that the sub-questions describe supply it (human raters, other models, baselines)" | Reference test: the standard the AI output is compared with, for example human expert ratings, peer-review decisions, a labelled error set or a reporting-guideline checklist. Proposed: this slot must be filled for a QUE to be primary |
| O / measure | Outcome: "Accuracy, speed and cost-effectiveness" | Not a slot in PIRD-T. It becomes the `measure` field of each finding (the metric and its unit, for example F1, Cohen's kappa, minutes per paper, USD per paper). The question's wording still says "accurately, quickly and cost-effectively" |
| S | Study design: "Benchmarking experiments" | Not a slot in PIRD-T. It stays in the first words of the question ("In benchmarking experiments, ..."). Whether a per-finding `context` field keeps the study design is not decided by JP (it was recommended in the audit of 2026-12-04) |
| D | none | Diagnosis of interest: the defect or attribute of the scholarly work that the AI detects or judges. Proposed wording: "errors and misreporting, risk of bias and rigor, reporting-guideline adherence, novelty, review quality, acceptance and score prediction, replication, plagiarism and AI-written text, ethics and compliance" |
| T | Timeframe: "Not specified in the question" | Timeframe: when the models were built and tested, so that improvement over time can be seen. Proposed: model release or version date and the year of the study. Not specified in the question text itself |

## 2. What moved

- Intervention (I) keeps its place and its words; the label changes to Index test.
- Population (P) is unchanged.
- Outcome (O) moved out of the slots into the `measure` field of every finding.
- Study design (S) moved out of the slots into the question's wording (and possibly a `context` field, undecided).
- Comparison (C) moved to Reference test (R), with its text rewritten.
- Diagnosis of interest (D) is added; no text for it exists in the current file.
- Timeframe (T) stays as a slot.

## 3. What changed in meaning

1. Comparison versus Reference test. "Comparison" in the current text includes "other models" and "baselines". A reference test is the gold standard that decides who is right. A model-versus-model comparison therefore has no reference test unless one of them is the gold standard. JP decides whether the project's reference test is only human expert judgement or a recorded outcome.
2. Outcome versus `measure`. Accuracy against a reference test fits PIRD-T. Speed and cost do not compare an index test with a reference test. They would sit in `measure` only. JP decides whether the overarching question still names speed and cost-effectiveness.
3. Diagnosis of interest is new. The current question says AI models "evaluate scholarly work" and never says what is being found. D makes "what the AI detects or judges" explicit, which narrows what a primary QUE can fill.
4. Study design is no longer a slot. A question about the study setting (for example a human baseline) cannot be tied to S any more; the secondary-tier test of `Spec - QUE tiers.md` ("about the evaluation setting") is unchanged.
5. Timeframe changes from "not specified" (a study period) to "when the models were built and tested", which supports the idea that models improved over time (JP's reason). This is my reading of JP's note.

## 4. Effect on `answers_RQ` and the QUE tiers

- `answers_RQ` today holds letters from P, I, C, O, S, T (`T - Question.md`, `que-tier-v2.md`). Under PIRD-T the letters would be P, I, R, D, T, and `O` would be replaced by the finding's `measure`. The tier test "fills one cell: an AI system (I) evaluating scholarly work (P), measured as accuracy, speed or cost (O), in a benchmark (S)" would be rewritten as "an AI system (I) judging a defect or attribute (D) of scholarly work (P), against a reference test (R)".
- The 22 tiers already confirmed by JP on 2026-11-30 (`config/que_tiers.json`, 18 primary and 4 secondary) store the letters of the old table. They would need their `answers_RQ` letters re-read; I have not checked how many would change.

## 5. Not decided here

- Wording of D and R (JP's own words are needed).
- Whether speed and cost stay in the question.
- Whether `context` exists as a field.
- Files that would change after JP approves: `pipeline/provenance/overarching-rq.json`, `pipeline/prompts/que-tier-v2.md`, `pipeline/templates/T - Question.md`, `pipeline/scripts/write_overarching_rq.py`, `pipeline/scripts/que_map_to_gsheet.py` (column "Fills (PICOST)"). None of them is edited.
