---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4-Turbo and Phi-3.5-MoE matched human annotations less well for evidence than for claims in AI and machine learning research reports (best F1 scores, evidence vs. claims: 0.47 vs. 0.56; 0.35 vs. 0.50)."
evd_tier: primary
evd_tier_reason: "Directly evaluates LLM accuracy on extracting supporting evidence dispersed across full papers (Q1–Q4)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim|CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-dc6b-7f4d-b358-f835b3cc54f3
draftID: E-F2
title: "Evidence matched human annotations less well"
summary: "Evidence matched human annotations less well. Primary result. Every model had lower best F1 and lower reported precision for evidence than for claims. Against human annotations, GPT-4-Turbo scored 0.47 for evidence versus 0.56 for claims, while Phi-3.5-MoE scored 0.35 versus 0.50 (Table 2, p. 2361). LLaMA-70B had higher evidence precision than GPT-4-Turbo, at 0.42 versus 0.34 (Table 2, p. 2361)."
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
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
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.36
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

## Evidence

GPT-4-Turbo and Phi-3.5-MoE matched human annotations less well for evidence than for claims in AI and machine learning research reports (best F1 scores, evidence vs. claims: 0.47 vs. 0.56; 0.35 vs. 0.50).

> "GPT-4-Turbo 0.56 0.66 0.57 0.47 0.34 0.69"<span class="cite" data-cite="Javaji et al., 2025, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Javaji et al., 2025, p. 7, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F2-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Extraction of supporting evidence passages linked to scientific claims in full papers..
>
> **Outcome measured:** accuracy: F1 = 0.47 proportion (PDF page 7); accuracy: Precision = 0.34 proportion (PDF page 7); accuracy: Recall = 0.69 proportion (PDF page 7); accuracy: F1 = 0.42 proportion (PDF page 7); accuracy: Precision = 0.33 proportion (PDF page 7); accuracy: Recall = 0.66 proportion (PDF page 7); accuracy: F1 = 0.40 proportion (PDF page 7); accuracy: Precision = 0.30 proportion (PDF page 7); accuracy: Recall = 0.52 proportion (PDF page 7); accuracy: F1 = 0.45 proportion (PDF page 7); accuracy: Precision = 0.42 proportion (PDF page 7); accuracy: Recall = 0.49 proportion (PDF page 7); accuracy: F1 = 0.39 proportion (PDF page 7); accuracy: Precision = 0.31 proportion (PDF page 7); accuracy: Recall = 0.52 proportion (PDF page 7); accuracy: F1 = 0.35 proportion (PDF page 7); accuracy: Precision = 0.25 proportion (PDF page 7); accuracy: Recall = 0.63 proportion (PDF page 7).
>
> **Index test (AI system):** Six LLMs (GPT-4-Turbo, Claude-3-5-sonnet-20241022, Gemini-Exp_1114, Llama-3.1-Nemotron-70B-Instruct-HF, Ministral-8B-Instruct-2410, Phi-3.5-MoE-instruct) with deterministic decoding and three prompting strategies..

### How?

> **Reference test:** Human expert annotations by four PhD students using Intersection over Union span matching..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025 (Claude 20241022, Ministral 2410, Gemini-Exp_1114); exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length, non-math-intensive AI/ML research papers under 20 pages from 2024 (335 unique evidence passages)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPT-4-Turbo Best Evidence F1 | 0.47 | proportion | 7 |
| GPT-4-Turbo Best Evidence Precision | 0.34 | proportion | 7 |
| GPT-4-Turbo Best Evidence Recall | 0.69 | proportion | 7 |
| Claude 3.5 Best Evidence F1 | 0.42 | proportion | 7 |
| Claude 3.5 Best Evidence Precision | 0.33 | proportion | 7 |
| Claude 3.5 Best Evidence Recall | 0.66 | proportion | 7 |
| Gemini-Exp_1114 Best Evidence F1 | 0.40 | proportion | 7 |
| Gemini-Exp_1114 Best Evidence Precision | 0.30 | proportion | 7 |
| Gemini-Exp_1114 Best Evidence Recall | 0.52 | proportion | 7 |
| LLaMA-70B Best Evidence F1 | 0.45 | proportion | 7 |
| LLaMA-70B Best Evidence Precision | 0.42 | proportion | 7 |
| LLaMA-70B Best Evidence Recall | 0.49 | proportion | 7 |
| Ministral-8B Best Evidence F1 | 0.39 | proportion | 7 |
| Ministral-8B Best Evidence Precision | 0.31 | proportion | 7 |
| Ministral-8B Best Evidence Recall | 0.52 | proportion | 7 |
| Phi-3.5-MoE Best Evidence F1 | 0.35 | proportion | 7 |
| Phi-3.5-MoE Best Evidence Precision | 0.25 | proportion | 7 |
| Phi-3.5-MoE Best Evidence Recall | 0.63 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: Evidence extraction may differ in reports that present support in other ways
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The evidence extraction results do not cover architectures designed for long reports
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]: A model can find a valid passage that does not match the human annotation

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim|CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]: The evidence extraction results show how broader coverage can come with more incorrect matches
- [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]: The evidence extraction results supply the comparison with finding supporting passages
- [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]: The evidence extraction results show the trade-off between coverage and correct selections


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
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
| `aliases` | EVD - GPT-4-Turbo and Phi-3.5-MoE matched human annotations less well for evidence than for claims in AI and machine learning research reports (best F1 scores, evidence vs. claims: 0.47 vs. 0.56; 0.35 vs. 0.50). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates LLM accuracy on extracting supporting evidence dispersed across full papers (Q1–Q4). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim/CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]; [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence/CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]; [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence/CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-dc6b-7f4d-b358-f835b3cc54f3 |
| `draftID` | E-F2 |
| `title` | Evidence matched human annotations less well |
| `summary` | Evidence matched human annotations less well. Primary result. Every model had lower best F1 and lower reported precision for evidence than for claims. Against human annotations, GPT-4-Turbo scored 0.47 for evidence versus 0.56 for claims, while Phi-3.5-MoE scored 0.35 versus 0.50 (Table 2, p. 2361). LLaMA-70B had higher evidence precision than GPT-4-Turbo, at 0.42 versus 0.34 (Table 2, p. 2361). |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.36 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
