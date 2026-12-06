---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Across 32 model and prompt combinations, models more often correctly rejected causal labels for author-labeled non-causal conclusions in biomedical abstracts than in physical and chemical science abstracts (mean specificity: 0.669 vs. 0.588)."
evd_tier: primary
evd_tier_reason: "Explains discipline-cluster performance heterogeneity through specificity, sensitivity, and model-level sensitivity-specificity inversion."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more|CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f1e8-7c22-9f43-aaaee07f94ff
draftID: E-F21
title: "Biomedical results showed better rejection of non-causal labels"
summary: "Biomedical results showed better rejection of non-causal labels. Primary, not yet confirmed by a human. Specificity means correctly rejecting a causal label on an abstract the authors labeled non-causal. Mean specificity across 32 configurations was 0.669 in biomedical fields versus 0.588 in physical and chemical fields (Section 5, pp. 12599–12600). The paper reports a smaller gap in sensitivity, ..."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

## Evidence

Across 32 model and prompt combinations, models more often correctly rejected causal labels for author-labeled non-causal conclusions in biomedical abstracts than in physical and chemical science abstracts (mean specificity: 0.669 vs. 0.588).

> "Low-specificity configurations are concentrated among GPT-family models, consistent with their higher false-positive rates in Table 2."<span class="cite" data-cite="Ko et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Ko et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F21-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Causal recall (sensitivity) and non-causal recall (specificity) across discipline clusters and model-prompt configurations..
>
> **Outcome measured:** accuracy: Mean specificity (biomedical disciplines) = 0.669 proportion (PDF page 9); accuracy: Mean specificity (physical and chemical disciplines) = 0.588 proportion (PDF page 9).
>
> **Index test (AI system):** Eight frontier LLMs paired with four prompting strategies (32 configurations), analyzed via UPGMA hierarchical clustering..

### How?

> **Reference test:** Consensus causal vs non-causal labels manually annotated by two authors..

### When?

> **Timeframe:** Inference conducted 2026-05-13 to 2026-05-26; model versions per Table B.4..

### Who?

> **Population:** 1,000 scientific abstracts across 20 disciplines grouped into biomedical and physical/chemical clusters..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Model-prompt configurations | 32 | configurations | 8 |
| Biomedical mean specificity | 0.669 | proportion | 9 |
| Physical and chemical mean specificity | 0.588 | proportion | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The study tested abstracts, not full reports|CVT V-V1 - Testing only abstracts left causal reasoning elsewhere in full research reports unevaluated.]]: Differences across fields may change when models have access to the full reports
- [[sysrev/dgraph/caveats/CVT - Small samples limit field-level comparisons|CVT V-V5 - Few non-causal abstracts per field made discipline-level performance estimates imprecise.]]: Small within-field samples make differences between disciplines less precise

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more|CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]]: Variation in error patterns across fields helps explain why a setup may not suit every application


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Across 32 model and prompt combinations, models more often correctly rejected causal labels for author-labeled non-causal conclusions in biomedical abstracts than in physical and chemical science abstracts (mean specificity: 0.669 vs. 0.588). |
| `evd_tier` | primary |
| `evd_tier_reason` | Explains discipline-cluster performance heterogeneity through specificity, sensitivity, and model-level sensitivity-specificity inversion. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more/CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f1e8-7c22-9f43-aaaee07f94ff |
| `draftID` | E-F21 |
| `title` | Biomedical results showed better rejection of non-causal labels |
| `summary` | Biomedical results showed better rejection of non-causal labels. Primary, not yet confirmed by a human. Specificity means correctly rejecting a causal label on an abstract the authors labeled non-causal. Mean specificity across 32 configurations was 0.669 in biomedical fields versus 0.588 in physical and chemical fields (Section 5, pp. 12599–12600). The paper reports a smaller gap in sensitivity, ... |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
