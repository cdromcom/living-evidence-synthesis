---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - On 300 SciFact biomedical claims, RoBERTa-large predicted reference verdicts better with abstracts alone than with claims alone and also selected evidence sentences (accuracy: 53.3% vs. 44.5%; abstract-only F1 score: 60.5%)."
evd_tier: secondary
evd_tier_reason: "Tests for dataset negation artifacts and verifies that models require both claim and abstract inputs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts|CLM C-C4 - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-4d29-7cde-a134-16dba46911b4
draftID: E-F11
title: "Both inputs helped the model match labels"
summary: "Both inputs helped the model match labels. *Secondary.* RoBERTa-large matched reference labels with 44.5% accuracy from claims alone and 53.3% from abstracts alone, versus 75.7% using both inputs (Table 3, p. 6). For sentence selection, abstracts alone yielded 60.5 F1, versus 72.1 with the claim also supplied (Table 3, p. 6)."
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
page: "6"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "pass"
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

On 300 SciFact biomedical claims, RoBERTa-large predicted reference verdicts better with abstracts alone than with claims alone and also selected evidence sentences (accuracy: 53.3% vs. 44.5%; abstract-only F1 score: 60.5%).

> "Abstract-only 60.1 60.9 60.5 53.3"<span class="cite" data-cite="Wadden et al., 2020, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wadden et al., 2020, p. 6, Results, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Rationale selection and three-way veracity classification from partial inputs (artifact check)..
>
> **Outcome measured:** accuracy: Claim-only label classification accuracy = 44.5 % (PDF page 6); accuracy: Abstract-only rationale Precision = 60.1 % (PDF page 6); accuracy: Abstract-only rationale Recall = 60.9 % (PDF page 6); accuracy: Abstract-only rationale F1 = 60.5 % (PDF page 6); accuracy: Abstract-only label classification accuracy = 53.3 % (PDF page 6).
>
> **Index test (AI system):** Claim-only and abstract-only RoBERTa-large ablation models trained on SCIFACT..

### How?

> **Reference test:** Expert-annotated gold rationale sentences and veracity labels..

### When?

> **Timeframe:** Preprint Oct 2020; RoBERTa-large (2019); run dates not reported..

### Who?

> **Population:** 300 biomedical claims and cited abstracts from the SCIFACT dev set..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenFactFictionVerifying2020#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Dev set claims | 300 | claims | 5 |
| Claim-only label accuracy | 44.5 | % | 6 |
| Abstract-only rationale P | 60.1 | % | 6 |
| Abstract-only rationale R | 60.9 | % | 6 |
| Abstract-only rationale F1 | 60.5 | % | 6 |
| Abstract-only label accuracy | 53.3 | % | 6 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts|CLM C-C4 - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts.]]: The claim-only model performed poorly without access to evidence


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
| `aliases` | EVD - On 300 SciFact biomedical claims, RoBERTa-large predicted reference verdicts better with abstracts alone than with claims alone and also selected evidence sentences (accuracy: 53.3% vs. 44.5%; abstract-only F1 score: 60.5%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Tests for dataset negation artifacts and verifies that models require both claim and abstract inputs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts/CLM C-C4 - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-4d29-7cde-a134-16dba46911b4 |
| `draftID` | E-F11 |
| `title` | Both inputs helped the model match labels |
| `summary` | Both inputs helped the model match labels. *Secondary.* RoBERTa-large matched reference labels with 44.5% accuracy from claims alone and 53.3% from abstracts alone, versus 75.7% using both inputs (Table 3, p. 6). For sentence selection, abstracts alone yielded 60.5 F1, versus 72.1 with the claim also supplied (Table 3, p. 6). |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Claim verification and conclusion judging |

</details>
