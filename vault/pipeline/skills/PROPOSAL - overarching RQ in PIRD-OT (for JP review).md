---
author: Claude (Sonnet 5.5), for JP
created: 2026-12-04
page_type: proposal
status: revised 2026-12-04 (later) after JP's comments (PIRD-OT; research proposals, ethics-review materials and scholarly coursework removed from the population; consistency is the fourth outcome; several metrics per finding allowed); proposal for JP to review; nothing here is applied. `pipeline/provenance/overarching-rq.json` is unchanged.
---

# Overarching research question (the question every QUE links to): PICOST wording next to a PIRD-OT wording

JP's decisions of 2026-12-04 (the overarching question "may be in PIRD(-T) format", and the extraction schema was PIRD-T at that point). JP's follow-up on 2026-12-04: keep Outcome, because the outcomes are the effect sizes for time, cost, accuracy and consistency, so the proposed frame is PIRD-OT (Population, Index test, Reference test, Diagnosis of interest, Outcome, Timeframe). PIRD-T meant Population, Index test, Reference test, Diagnosis of interest, and T = Timeframe (models improved over time). The wording below is a draft for JP to rewrite. The overarching question must be written by human experts, so the PIRD-OT text is a proposal, not a replacement.

## 1. Side by side

Sources: `pipeline/provenance/overarching-rq.json` (the `picost` list), `pipeline/prompts/que-tier-v2.md` (which letters a primary QUE may name) and `pipeline/templates/T - Question.md` (line 23, `answers_RQ`).

| Slot | Current PICOST wording (from `overarching-rq.json`) | Proposed PIRD-OT wording |
|---|---|---|
| P | Population: "Scholarly abstracts, preprints and full research reports (journal articles, conference proceedings, scholarly coursework), as well as research proposals and ethics-review materials" | Population: "Scholarly abstracts, preprints and full research reports (journal articles, conference proceedings)". Research proposals and ethics-review materials are removed (JP's changed inclusion criteria, 2026-12-04). **Scholarly coursework is EXCLUDED from the population (JP, 2026-12-04, later)**, so it is also removed from this wording. The screening prompt of 3 Dec already omits proposals, ethics-review materials and coursework |
| I | Intervention: "Large language models (LLMs), pretrained language models (PLMs), other NLP models, fine-tuned systems and AI agents" | Index test: the same list of AI systems, plus the prompt and decision rule when the paper states them |
| C / R | Comparison: "Not specified in the question; the benchmarks that the sub-questions describe supply it (human raters, other models, baselines)" | Reference test: the standard the AI output is compared with, for example human expert ratings, peer-review decisions, a labelled error set or a reporting-guideline checklist. Proposed: this slot must be filled for a QUE to be primary |
| O | Outcome: "Accuracy, speed and cost-effectiveness" | Outcome stays a slot (JP): the effect sizes for accuracy, consistency, time and cost. Proposed wording: "accuracy against the reference test, consistency (agreement across runs, models or raters), time, and cost". **Consistency is the fourth outcome (JP, 2026-12-04, later): correlations, concordance and agreement across runs.** In the extraction frame a finding may have several metrics (JP): P, I, R, D and T have one value each, and each metric has its own outcome, measure, value and unit (for example F1, Cohen's kappa, minutes per paper, USD per paper) |
| S | Study design: "Benchmarking experiments" | Not a slot in PIRD-OT. It stays in the first words of the question ("In benchmarking experiments, ..."). The extraction prompt `pird-ot-v1` has a per-finding `context` field (kept, JP, 2026-12-04); whether it is meant to carry the study design is not decided by JP |
| D | none | Diagnosis of interest: the defect or attribute of the scholarly work that the AI detects or judges. Proposed wording: "errors and misreporting, risk of bias and rigor, reporting-guideline adherence, novelty, review quality, acceptance and score prediction, replication, plagiarism and AI-written text, ethics and compliance" |
| T | Timeframe: "Not specified in the question" | Timeframe: when the models were built and tested, so that improvement over time can be seen. Proposed: model release or version date and the year of the study. Not specified in the question text itself |

## 2. What moved

- Intervention (I) keeps its place and its words; the label changes to Index test.
- Population (P) loses research proposals, ethics-review materials and scholarly coursework (all three excluded, JP).
- Outcome (O) stays a slot, widened from accuracy, speed and cost to accuracy, consistency, time and cost; in the extraction frame each finding has a list of metrics (several are allowed), each with its outcome, measure, value and unit.
- Study design (S) moved out of the slots into the question's wording (and possibly a `context` field, undecided).
- Comparison (C) moved to Reference test (R), with its text rewritten.
- Diagnosis of interest (D) is added; no text for it exists in the current file.
- Timeframe (T) stays as a slot.

## 3. What changed in meaning

1. Comparison versus Reference test. "Comparison" in the current text includes "other models" and "baselines". A reference test is the gold standard that decides who is right. A model-versus-model comparison therefore has no reference test unless one of them is the gold standard. JP decides whether the project's reference test is only human expert judgement or a recorded outcome.
2. Outcome. Accuracy against a reference test compares the index test with the reference test. Time, cost and consistency do not, so for those the Outcome slot carries the effect size without a reference test. Consistency is new in the question's wording (it was not in the PICOST text).
3. Diagnosis of interest is new. The current question says AI models "evaluate scholarly work" and never says what is being found. D makes "what the AI detects or judges" explicit, which narrows what a primary QUE can fill.
4. Study design is no longer a slot. A question about the study setting (for example a human baseline) cannot be tied to S any more; the secondary-tier test of `Spec - QUE tiers.md` ("about the evaluation setting") is unchanged.
5. Timeframe changes from "not specified" (a study period) to "when the models were built and tested", which supports the idea that models improved over time (JP's reason). This is my reading of JP's note.

## 4. Effect on `answers_RQ` and the QUE tiers

- `answers_RQ` today holds letters from P, I, C, O, S, T (`T - Question.md`, `que-tier-v2.md`). Under PIRD-OT the letters would be P, I, R, D, O, T; C becomes R, S is dropped and D is added, and O keeps its letter. The tier test "fills one cell: an AI system (I) evaluating scholarly work (P), measured as accuracy, speed or cost (O), in a benchmark (S)" would be rewritten as "an AI system (I) judging a defect or attribute (D) of scholarly work (P), against a reference test (R), with accuracy, consistency, time or cost as the outcome (O)".
- The 22 tiers already confirmed by JP on 2026-11-30 (`config/que_tiers.json`, 18 primary and 4 secondary) store the letters of the old table. They would need their `answers_RQ` letters re-read; I have not checked how many would change.

## 5. Not decided here

- Wording of D and R (JP's own words are needed).
- The extraction prompt and script already use PIRD-OT (`prompts/pird-ot-v1.md`, `scripts/pird_extract.py`; JP approved the frame on 2026-12-04, later); what is not applied is the overarching question itself.
- The exact wording of the consistency outcome in the question.
- Files that would change after JP approves: `pipeline/provenance/overarching-rq.json`, `pipeline/prompts/que-tier-v2.md`, `pipeline/templates/T - Question.md`, `pipeline/scripts/write_overarching_rq.py`, `pipeline/scripts/que_map_to_gsheet.py` (column "Fills (PICOST)"). None of them is edited.
