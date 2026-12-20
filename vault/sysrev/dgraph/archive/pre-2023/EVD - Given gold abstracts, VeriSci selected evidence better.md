---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims given gold abstracts, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 69.4 vs. 43.8 vs. 89.2; with labels: 60.6 vs. 37.2 vs. 79.9)."
evd_tier: primary
evd_tier_reason: "Reports sentence-level test set performance of VERISCI versus zero-shot FEVER and oracle rationale with gold abstracts."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-42af-7b96-9137-0b6848dfbb44
draftID: E-F6
title: "Given gold abstracts, VeriSci selected evidence better"
summary: "Given gold abstracts, VeriSci selected evidence better. *Primary.* For sentence selection alone, VeriSci reached 69.4 F1, versus 43.8 for FEVER without SciFact training and 89.2 with gold evidence sentences supplied (Table 4, p. 7). Requiring the correct label as well yielded 60.6, 37.2, and 79.9 F1, respectively (Table 4, p. 7)."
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
check_decision_model_score: 0.93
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

Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims given gold abstracts, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 69.4 vs. 43.8 vs. 89.2; with labels: 60.6 vs. 37.2 vs. 79.9).

> "VERISCI 3 76.1 63.8 69.42.6 66.5 55.7 60.63.1 87.3 65.3 74.72.8 84.9 63.5 72.72.9"<span class="cite" data-cite="Wadden et al., 2020, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Wadden et al., 2020, p. 7, Results, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-evd-E-F6-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Sentence-level rationale identification and joint rationale selection plus abstract veracity labeling..
>
> **Outcome measured:** accuracy: Sentence Selection-Only Precision = 100.0 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 80.5 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 89.2 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 89.6 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 72.2 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 79.9 % (PDF page 7); accuracy: Sentence Selection-Only Precision = 42.5 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 45.1 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 43.8 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 36.1 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 38.4 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 37.2 % (PDF page 7); accuracy: Sentence Selection-Only Precision = 76.1 % (PDF page 7); accuracy: Sentence Selection-Only Recall = 63.8 % (PDF page 7); accuracy: Sentence Selection-Only F1 = 69.4 % (PDF page 7); accuracy: Sentence Selection+Label Precision = 66.5 % (PDF page 7); accuracy: Sentence Selection+Label Recall = 55.7 % (PDF page 7); accuracy: Sentence Selection+Label F1 = 60.6 % (PDF page 7).
>
> **Index test (AI system):** VERISCI (RoBERTa-large SCIFACT rationale selector + FEVER+SCIFACT label predictor), Zero-shot FEVER model, and Oracle rationale..

### How?

> **Reference test:** Expert-annotated gold rationale sentences and abstract veracity labels..

### When?

> **Timeframe:** Preprint Oct 2020; RoBERTa-large (2019), FEVER (2018), S2ORC (2020); run dates not reported..

### Who?

> **Population:** 300 biomedical claims and gold evidence abstracts in the SCIFACT test set..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenFactFictionVerifying2020#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Test set claims | 300 | claims | 5 |
| Oracle rationale Selection-Only P | 100.0 | % | 7 |
| Oracle rationale Selection-Only R | 80.5 | % | 7 |
| Oracle rationale Selection-Only F1 | 89.2 | % | 7 |
| Oracle rationale Selection-Only F1 SD | 2.1 | percentage points | 6 |
| Oracle rationale Selection+Label P | 89.6 | % | 7 |
| Oracle rationale Selection+Label R | 72.2 | % | 7 |
| Oracle rationale Selection+Label F1 | 79.9 | % | 7 |
| Oracle rationale Selection+Label F1 SD | 3.0 | percentage points | 13 |
| Zero-shot Selection-Only P | 42.5 | % | 7 |
| Zero-shot Selection-Only R | 45.1 | % | 7 |
| Zero-shot Selection-Only F1 | 43.8 | % | 7 |
| Zero-shot Selection-Only F1 SD | 2.0 | percentage points | 7 |
| Zero-shot Selection+Label P | 36.1 | % | 7 |
| Zero-shot Selection+Label R | 38.4 | % | 7 |
| Zero-shot Selection+Label F1 | 37.2 | % | 7 |
| Zero-shot Selection+Label F1 SD | 2.3 | percentage points | 7 |
| VERISCI Selection-Only P | 76.1 | % | 7 |
| VERISCI Selection-Only R | 63.8 | % | 7 |
| VERISCI Selection-Only F1 | 69.4 | % | 7 |
| VERISCI Selection-Only F1 SD | 2.6 | percentage points | 7 |
| VERISCI Selection+Label P | 66.5 | % | 7 |
| VERISCI Selection+Label R | 55.7 | % | 7 |
| VERISCI Selection+Label F1 | 60.6 | % | 7 |
| VERISCI Selection+Label F1 SD | 3.1 | percentage points | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Not for medical decisions|CVT V-V1 - VeriSci is a research prototype and should not be used to make medical decisions.]]: Abstract-level benchmark performance does not establish fitness for medical decisions
- [[sysrev/dgraph/caveats/CVT - Support from an abstract is not overall truth|CVT V-V2 - The benchmark checks whether individual abstracts support claims, not whether the claims hold across the research literature.]]: An abstract with a correct label and rationale does not settle whether the claim is true
- [[sysrev/dgraph/caveats/CVT - The benchmark uses written negations|CVT V-V3 - SciFact uses expert-written negations to create refuted claims instead of drawing them from naturally occurring refutations.]]: Abstract-level scores include cases where the claim was deliberately negated
- [[sysrev/dgraph/caveats/CVT - The benchmark lacks conflicting evidence|CVT V-V4 - SciFact contains no claims that one abstract supports and another refutes.]]: The abstract-level scores do not cover claims with both supporting and refuting abstracts
- [[sysrev/dgraph/caveats/CVT - Abstracts can omit useful evidence|CVT V-V5 - SciFact checks claims against abstracts, which can omit evidence available in full research reports.]]: Abstract-level scores do not measure verification using full research reports
- [[sysrev/dgraph/caveats/CVT - Finding evidence is not the same as interpreting it|CVT V-V7 - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.]]: Providing the abstract does not resolve gaps in the knowledge needed to interpret it

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]: Scores with the evidence abstract supplied help separate retrieval errors from later errors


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
| `aliases` | EVD - Bespoke VERISCI selected evidence sentences for 300 SciFact biomedical claims given gold abstracts, beating zero-shot FEVER but trailing oracle rationales (F1 score, selection only: 69.4 vs. 43.8 vs. 89.2; with labels: 60.6 vs. 37.2 vs. 79.9). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports sentence-level test set performance of VERISCI versus zero-shot FEVER and oracle rationale with gold abstracts. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors/CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-42af-7b96-9137-0b6848dfbb44 |
| `draftID` | E-F6 |
| `title` | Given gold abstracts, VeriSci selected evidence better |
| `summary` | Given gold abstracts, VeriSci selected evidence better. *Primary.* For sentence selection alone, VeriSci reached 69.4 F1, versus 43.8 for FEVER without SciFact training and 89.2 with gold evidence sentences supplied (Table 4, p. 7). Requiring the correct label as well yielded 60.6, 37.2, and 79.9 F1, respectively (Table 4, p. 7). |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Claim verification and conclusion judging |

</details>
