---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims with open retrieval, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 46.1 vs. 32.5 vs. 72.2; with labels: 39.5 vs. 26.9 vs. 63.2)."
evd_tier: primary
evd_tier_reason: "Reports end-to-end open-retrieval sentence-level test performance of VERISCI versus zero-shot FEVER and oracle rationale."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-4636-7111-889a-4ae43350c2b6
draftID: E-F8
title: "With open search, sentence scores remained low"
summary: "With open search, sentence scores remained low. *Primary.* For sentence selection alone, VeriSci reached 46.1 F1, versus 32.5 for FEVER without SciFact training and 72.2 with gold rationales for correctly retrieved abstracts (Table 4, p. 7). Requiring the correct label as well yielded 39.5, 26.9, and 63.2 F1, respectively (Table 4, p. 7)."
source: "[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]"
citekey: waddenFactFictionVerifying2020
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/waddenFactFictionVerifying2020"
  - "appraisal/construct-validity/low-risk"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "7"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.94
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M3-H3
tripod_llm_pct: 76pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]

## Evidence

Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims with open retrieval, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 46.1 vs. 32.5 vs. 72.2; with labels: 39.5 vs. 26.9 vs. 63.2).

> "VERISCI 6 45.0 47.3 46.13.0 38.6 40.5 39.53.0 47.5 47.3 47.43.1 46.6 46.4 46.53.1"<span class="cite" data-cite="Wadden et al., 2020, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Wadden et al., 2020, p. 7, Results, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-evd-E-F8-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** End-to-end retrieval, rationale sentence identification, and joint rationale selection plus abstract labeling..
>
> **Outcome measured:** accuracy: Sentence Selection-Only Precision = 100.0 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 56.5 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 72.2 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 87.6 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 49.5 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 63.2 % (PDF page 7); accuracy: Sentence Selection-Only Precision = 28.7 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 37.6 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 32.5 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 23.7 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 31.1 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 26.9 % (PDF page 7); accuracy: Sentence Selection-Only Precision = 45.0 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 47.3 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 46.1 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 38.6 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 40.5 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 39.5 % (PDF page 7); accuracy: Relative improvement on open Sentence Selection+Label F1 over FEVER = 47 % (PDF page 8).
>
> **Index test (AI system):** VERISCI (TF-IDF k=3 retrieval + RoBERTa-large SCIFACT rationale selector + FEVER+SCIFACT label predictor), Zero-shot FEVER, and Oracle rationale..

### How?

> **Reference test:** Expert-annotated gold rationale sentences and abstract veracity labels..

### When?

> **Timeframe:** Preprint Oct 2020; RoBERTa-large (2019), FEVER (2018), S2ORC (2020); run dates not reported..

### Who?

> **Population:** 300 biomedical claims verified against a 5,183-abstract biomedical corpus (SCIFACT test set)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenFactFictionVerifying2020#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Test set claims | 300 | claims | 5 |
| Top-k retrieved abstracts | 3 | abstracts | 7 |
| Oracle rationale Selection-Only P | 100.0 | % | 7 |
| Oracle rationale Selection-Only R | 56.5 | % | 7 |
| Oracle rationale Selection-Only F1 | 72.2 | % | 7 |
| Oracle rationale Selection-Only F1 SD | 3.3 | percentage points | 7 |
| Oracle rationale Selection+Label P | 87.6 | % | 7 |
| Oracle rationale Selection+Label R | 49.5 | % | 7 |
| Oracle rationale Selection+Label F1 | 63.2 | % | 7 |
| Oracle rationale Selection+Label F1 SD | 3.7 | percentage points | 7 |
| Zero-shot Selection-Only P | 28.7 | % | 7 |
| Zero-shot Selection-Only R | 37.6 | % | 7 |
| Zero-shot Selection-Only F1 | 32.5 | % | 7 |
| Zero-shot Selection-Only F1 SD | 2.3 | percentage points | 7 |
| Zero-shot Selection+Label P | 23.7 | % | 7 |
| Zero-shot Selection+Label R | 31.1 | % | 7 |
| Zero-shot Selection+Label F1 | 26.9 | % | 7 |
| Zero-shot Selection+Label F1 SD | 2.3 | percentage points | 7 |
| VERISCI Selection-Only P | 45.0 | % | 7 |
| VERISCI Selection-Only R | 47.3 | % | 7 |
| VERISCI Selection-Only F1 | 46.1 | % | 7 |
| VERISCI Selection-Only F1 SD | 3.0 | percentage points | 13 |
| VERISCI Selection+Label P | 38.6 | % | 7 |
| VERISCI Selection+Label R | 40.5 | % | 7 |
| VERISCI Selection+Label F1 | 39.5 | % | 7 |
| VERISCI Selection+Label F1 SD | 3.0 | percentage points | 13 |
| Relative gain on open Sentence Selection+Label F1 | 47 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Not for medical decisions|CVT V-V1 - VeriSci is a research prototype and should not be used to make medical decisions.]]: Success at finding and labeling abstracts does not establish clinical usefulness
- [[sysrev/dgraph/caveats/CVT - Support from an abstract is not overall truth|CVT V-V2 - The benchmark checks whether individual abstracts support claims, not whether the claims hold across the research literature.]]: Finding supporting or refuting abstracts does not establish an overall scientific verdict
- [[sysrev/dgraph/caveats/CVT - The benchmark uses written negations|CVT V-V3 - SciFact uses expert-written negations to create refuted claims instead of drawing them from naturally occurring refutations.]]: Open abstract-level scores do not show how well the model handles naturally occurring refutations
- [[sysrev/dgraph/caveats/CVT - The benchmark lacks conflicting evidence|CVT V-V4 - SciFact contains no claims that one abstract supports and another refutes.]]: Open abstract retrieval is not tested on claims with opposing evidence across abstracts
- [[sysrev/dgraph/caveats/CVT - Abstracts can omit useful evidence|CVT V-V5 - SciFact checks claims against abstracts, which can omit evidence available in full research reports.]]: Open retrieval does not test whether the model can verify claims from full reports
- [[sysrev/dgraph/caveats/CVT - Open search used a restricted corpus|CVT V-V6 - SciFact tests open retrieval on a sampled set of abstracts rather than the full S2ORC research corpus.]]: The open abstract-level result does not measure retrieval across the full research corpus
- [[sysrev/dgraph/caveats/CVT - Finding evidence is not the same as interpreting it|CVT V-V7 - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.]]: Finding a relevant abstract does not ensure the model can interpret its evidence

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]: Scores under open retrieval show the errors of the full pipeline


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/7a168a651d67.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/bf1dc64055c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/b5fb39fcfd57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/aafd2757c410.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/7664ddf93103.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/91b1c57f9f79.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/37471d6a2593.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/61efb5ada09b.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/5a609893ccfe.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/f833ddac54ac.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/923b7b664c87.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims with open retrieval, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 46.1 vs. 32.5 vs. 72.2; with labels: 39.5 vs. 26.9 vs. 63.2). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports end-to-end open-retrieval sentence-level test performance of VERISCI versus zero-shot FEVER and oracle rationale. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors/CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-4636-7111-889a-4ae43350c2b6 |
| `draftID` | E-F8 |
| `title` | With open search, sentence scores remained low |
| `summary` | With open search, sentence scores remained low. *Primary.* For sentence selection alone, VeriSci reached 46.1 F1, versus 32.5 for FEVER without SciFact training and 72.2 with gold rationales for correctly retrieved abstracts (Table 4, p. 7). Requiring the correct label as well yielded 39.5, 26.9, and 63.2 F1, respectively (Table 4, p. 7). |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Claim verification and conclusion judging |

</details>
