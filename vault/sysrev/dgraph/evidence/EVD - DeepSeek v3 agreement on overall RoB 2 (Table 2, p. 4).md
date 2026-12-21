---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepSeek v3 rated overall RoB 2 in 100 trials from medical meta-analyses and showed little agreement with human reviewers (Cohen's kappa = 0.12, 95% CI -0.01 to 0.25; Gwet's AC2 = 0.23, 95% CI 0.09-0.37)."
evd_tier: primary
evd_tier_reason: "Directly measures interobserver reliability between DeepSeek v3 and human experts on RoB 2."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight|CLM C-C1 - LLMs are not yet reliable enough to judge trial risk of bias without human oversight.]]"
  - "[[sysrev/dgraph/claims/CLM - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias|CLM C-C5 - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments|CLM C-C6 - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers|CLM C-C3 - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs may help screen trials for bias or provide a second assessment under human oversight|CLM C-C7 - LLMs may help screen trials for bias or provide a second assessment under human oversight.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5b-8936-7130-8dd1-fd7f96627bd2
draftID: E-F7
title: "DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)"
summary: "DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4). Kappa against published human ratings was 0.12 (95% CI −0.01 to 0.25) (Table 2, p. 4). Against the same ratings, AC2 was 0.23 (95% CI 0.09–0.37) (Table 4, p. 6)."
source: "[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]"
citekey: nyrhiLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/nyrhiLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.93
check_writing_rules: "numbers not on the extraction card: -0.37"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M6-H1
tripod_llm_pct: 79pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]

## Evidence

DeepSeek v3 rated overall RoB 2 in 100 trials from medical meta-analyses and showed little agreement with human reviewers (Cohen's kappa = 0.12, 95% CI -0.01 to 0.25; Gwet's AC2 = 0.23, 95% CI 0.09-0.37).

> "DeepSeek v3 0.34 (0.14–0.54) 0.5 0.98 0.8 0.38 0.51 0.23 (0.09–0.37) 0.43"<span class="cite" data-cite="Nyrhi et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Nyrhi et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 4
> **Caption:** Table 2 of Nyrhi et al. 2026, the table that the numbers come from.
>
> ![[nyrhiLargeLanguageModels2026-src-table2-p4.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 6
> **Caption:** Table 4 of Nyrhi et al. 2026, the table that the numbers come from.
>
> ![[nyrhiLargeLanguageModels2026-src-table4-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Cochrane RoB 2 overall risk-of-bias judgements (Domain 6: high risk, some concerns, or low risk).
>
> **Outcome measured:** consistency: Unweighted Cohen's kappa = 0.12 none (PDF page 4); consistency: Gwet second-order agreement coefficient (AC2) = 0.23 none (PDF page 6).
>
> **Index test (AI system):** DeepSeek v3 (DeepSeek, April 2025) in base web-chat mode with standardised Lai et al. prompt and full-text RCT input (upload protocol deviated from other LLMs).

### How?

> **Reference test:** Published human expert RoB 2 judgements from high-impact journal meta-analyses.

### When?

> **Timeframe:** Data collected March 11–May 19, 2025; DeepSeek v3 April 2025.

### Who?

> **Population:** 100 RCTs from six meta-analyses in The Lancet, JAMA, Annals of Internal Medicine, and BMJ across four specialties published 2023–2024.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| RoB 2 sample size | 100 | RCTs | 3 |
| RoB 2 interobserver Cohen's kappa | 0.12 | none | 4 |
| RoB 2 interobserver Cohen's kappa 95% CI lower | −0.01 | none | 4 |
| RoB 2 interobserver Cohen's kappa 95% CI upper | 0.25 | none | 4 |
| RoB 2 interobserver Gwet's AC2 | 0.23 | none | 6 |
| RoB 2 interobserver Gwet's AC2 95% CI lower | 0.09 | none | 6 |
| RoB 2 interobserver Gwet's AC2 95% CI upper | 0.37 | none | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Reference and agreement metrics

- [[sysrev/dgraph/caveats/CVT - Published ratings are not error-free|CVT V-V1 - Published expert ratings may contain errors, so disagreement with them does not always mean the model is wrong.]]: The contextual-tool agreement estimate depends on expert ratings that may be wrong

- [[sysrev/dgraph/caveats/CVT - Category imbalance affects kappa|CVT V-V5 - When one rating dominates, kappa can make disagreement on contextual bias assessments look worse than it is.]]: The common rating category may make kappa look worse than practical agreement

#### Trial sampling limits

- [[sysrev/dgraph/caveats/CVT - Trials were not randomly selected|CVT V-V2 - Selecting trials alphabetically and chronologically rather than at random may limit how well the results generalize.]]: A nonrandom trial sample may shift the model's estimated agreement on contextual ratings

- [[sysrev/dgraph/caveats/CVT - No specialty or publication-date comparisons|CVT V-V3 - Too few trials per subgroup prevented comparisons by clinical specialty or publication date.]]: The pooled contextual-tool result cannot show whether agreement varies by publication date

- [[sysrev/dgraph/caveats/CVT - Ratings may cluster by review|CVT V-V4 - Trials came from few reviews, so expert ratings for trials in the same review may be correlated.]]: This contextual-tool agreement estimate draws on trial ratings that may share meta-analysis-specific patterns

#### Model-specific issues

- [[sysrev/dgraph/caveats/CVT - Possible training exposure|CVT V-V6 - The models may have seen the published reference meta-analyses during training, so the benchmark may not test unseen material.]]: Training on the source meta-analyses could affect the model's apparent agreement

- [[sysrev/dgraph/caveats/CVT - Models did not retrieve public protocols|CVT V-V7 - The tested models failed to retrieve public trial protocols even when prompted and given the correct registration numbers by their own search.]]: Protocol retrieval failure limited the information the model could use for contextual ratings

- [[sysrev/dgraph/caveats/CVT - Results apply to the tested releases|CVT V-V8 - Rapid model updates limit how long these performance estimates apply.]]: The model's contextual-tool agreement may not persist in later builds

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight|CLM C-C1 - LLMs are not yet reliable enough to judge trial risk of bias without human oversight.]]: The model's low agreement on the newer tool argues against independent use
- [[sysrev/dgraph/claims/CLM - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias|CLM C-C5 - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias.]]: This result supplies the non-reasoning model's agreement on the contextual tool
- [[sysrev/dgraph/claims/CLM - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments|CLM C-C6 - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments.]]: This contextual-tool agreement result can be compared with the same model's basic-tool result

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers|CLM C-C3 - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers.]]: This model's lower result helps distinguish the best agreement from typical model agreement
- [[sysrev/dgraph/claims/CLM - LLMs may help screen trials for bias or provide a second assessment under human oversight|CLM C-C7 - LLMs may help screen trials for bias or provide a second assessment under human oversight.]]: This model's contextual ratings still need checking by a human reviewer


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/c2219ff80b0f.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/140009fa8a62.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/131b998cb59c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/a9babcdfe1de.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/ee41b3132421.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f57dbaa008ff.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/5f2510979528.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/10ac7c454ba5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/9b2045c06df8.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/ffa250d76d7a.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/ff4237355ef3.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ba0e64b81ecc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/55a3b89d0b76.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/b4d2e056beae.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/3e2b1c59c760.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - DeepSeek v3 rated overall RoB 2 in 100 trials from medical meta-analyses and showed little agreement with human reviewers (Cohen's kappa = 0.12, 95% CI -0.01 to 0.25; Gwet's AC2 = 0.23, 95% CI 0.09-0.37). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures interobserver reliability between DeepSeek v3 and human experts on RoB 2. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight/CLM C-C1 - LLMs are not yet reliable enough to judge trial risk of bias without human oversight.]]; [[sysrev/dgraph/claims/CLM - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias/CLM C-C5 - Non-reasoning LLMs can match or outperform reasoning LLMs at judging trial risk of bias.]]; [[sysrev/dgraph/claims/CLM - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments/CLM C-C6 - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers/CLM C-C3 - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers.]]; [[sysrev/dgraph/claims/CLM - LLMs may help screen trials for bias or provide a second assessment under human oversight/CLM C-C7 - LLMs may help screen trials for bias or provide a second assessment under human oversight.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5b-8936-7130-8dd1-fd7f96627bd2 |
| `draftID` | E-F7 |
| `title` | DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4) |
| `summary` | DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4). Kappa against published human ratings was 0.12 (95% CI −0.01 to 0.25) (Table 2, p. 4). Against the same ratings, AC2 was 0.23 (95% CI 0.09–0.37) (Table 4, p. 6). |
| `source` | [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026/Nyrhi et al. 2026]] |
| `citekey` | nyrhiLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/nyrhiLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | numbers not on the extraction card: -0.37 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M6-H1 |
| `tripod_llm_pct` | 79pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
