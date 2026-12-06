---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - LLaMA-70B's recall fell from small to large AI and machine learning research reports with Single-Pass but held steady with One-by-One (about 0.60 vs. 0.40 for Single-Pass; 0.76 vs. 0.78 for One-by-One)."
evd_tier: primary
evd_tier_reason: "Tests how long-context document token length affects claim–evidence recall across prompting strategies (Q2, Q4)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]"
  - "[[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-e093-76ae-8286-ee63ac861c2f
draftID: E-F6
title: "One-by-One kept recall steadier across lengths"
summary: "One-by-One kept recall steadier across lengths. Primary result. Against human annotations, LLaMA’s Single-Pass recall fell from about 0.60 on small reports to about 0.40 on large reports (Figure 6, p. 2375). With One-by-One, its recall was about 0.76 on small reports and 0.78 on large reports (Figure 6, p. 2375)."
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
page: "21"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.82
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

LLaMA-70B's recall fell from small to large AI and machine learning research reports with Single-Pass but held steady with One-by-One (about 0.60 vs. 0.40 for Single-Pass; 0.76 vs. 0.78 for One-by-One).

> "Example: LLaMA’s recall plunges from about 0.60 in small papers to roughly 0.40 in ≥20 k-token papers under Single-Pass."<span class="cite" data-cite="Javaji et al., 2025, p. 21, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 21
> **Caption:** The quote from Javaji et al., 2025, p. 21, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F6-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Sensitivity of recall to increasing paper token length in long-context scientific reasoning..
>
> **Outcome measured:** accuracy: Mean recall = ~0.60 proportion (PDF page 21); accuracy: Mean recall = ~0.40 proportion (PDF page 21); accuracy: Mean recall = ~0.76 proportion (PDF page 21); accuracy: Mean recall = ~0.78 proportion (PDF page 21); accuracy: Mean recall = ~0.72–0.75 proportion (PDF page 21); accuracy: Mean recall = ~0.72 proportion (PDF page 21); accuracy: Mean recall = ~0.85 proportion (PDF page 21); accuracy: Mean recall = >=0.75 proportion (PDF page 21); accuracy: Mean recall = >=0.80 proportion (PDF page 21); accuracy: Mean recall = ~0.66 proportion (PDF page 21).
>
> **Index test (AI system):** Four LLMs (LLaMA-70B, Ministral-8B, Claude 3.5 Sonnet, GPT-4-Turbo) under Single-Pass, Three-Pass, and One-by-One prompting..

### How?

> **Reference test:** Human expert annotations across document size groups..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length 2024 AI/ML research papers grouped into small (<15k), medium (15–20k), and large (>=20k) token buckets..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Small document bucket threshold | <15k | tokens | 21 |
| Medium document bucket range | 15–20k | tokens | 21 |
| Large document bucket threshold | >=20k | tokens | 21 |
| LLaMA Single-Pass small-paper recall | ~0.60 | proportion | 21 |
| LLaMA Single-Pass large-paper recall | ~0.40 | proportion | 21 |
| LLaMA-70B One-by-One small-paper recall | ~0.76 | proportion | 21 |
| LLaMA-70B One-by-One large-paper recall | ~0.78 | proportion | 21 |
| Ministral-8B Three-Pass recall range | ~0.72–0.75 | proportion | 21 |
| Claude 3.5 Sonnet Three-Pass small-paper recall | ~0.72 | proportion | 21 |
| Claude 3.5 Sonnet Three-Pass large-paper recall | ~0.85 | proportion | 21 |
| Claude 3.5 Sonnet One-by-One recall | >=0.75 | proportion | 21 |
| GPT-4-Turbo One-by-One medium/large recall | >=0.80 | proportion | 21 |
| GPT-4-Turbo Three-Pass large-paper recall | ~0.66 | proportion | 21 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: Model rankings may differ outside the narrow set of reports tested
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The model comparison excludes architectures designed for long scientific arguments
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]: Differences from the reference may reflect annotation choices as well as model mistakes

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]: The model and strategy comparison supplies performance results to read alongside runtime
- [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]: The cross-model results support the comparison of performance stability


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
| `aliases` | EVD - LLaMA-70B's recall fell from small to large AI and machine learning research reports with Single-Pass but held steady with One-by-One (about 0.60 vs. 0.40 for Single-Pass; 0.76 vs. 0.78 for One-by-One). |
| `evd_tier` | primary |
| `evd_tier_reason` | Tests how long-context document token length affects claim–evidence recall across prompting strategies (Q2, Q4). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence/CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]; [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence/CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-e093-76ae-8286-ee63ac861c2f |
| `draftID` | E-F6 |
| `title` | One-by-One kept recall steadier across lengths |
| `summary` | One-by-One kept recall steadier across lengths. Primary result. Against human annotations, LLaMA’s Single-Pass recall fell from about 0.60 on small reports to about 0.40 on large reports (Figure 6, p. 2375). With One-by-One, its recall was about 0.76 on small reports and 0.78 on large reports (Figure 6, p. 2375). |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 21 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
