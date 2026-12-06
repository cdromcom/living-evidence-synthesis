---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Models from Claude 3.5 to Ministral-8B extracted a smaller share of expert evidence than human annotators did from AI and machine learning research reports (1.2-12.2% vs. 13.9%)."
evd_tier: primary
evd_tier_reason: "Assesses whether LLMs capture deep synthesis ('expert') evidence vs surface comparative evidence compared to humans (Q2, Q3)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs struggle to connect reported data to the conclusions that authors draw from them|CLM C-C4b - LLMs struggle to connect reported data to the conclusions that authors draw from them.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-e1ea-76bc-b1a1-843a187ab721
draftID: E-F8
title: "Models selected less of the authors’ interpretation"
summary: "Models selected less of the authors’ interpretation. Primary result. Expert evidence, which includes the authors’ synthesis or interpretation, made up 1.2% to 12.2% of model selections versus 13.9% of human selections (Table 5, p. 2377). Most model settings selected a greater share of comparative evidence than human annotators did."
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
page: "23"
check_detail_check: "minor (partly, supported; by another model)"
check_decision_model_score: 0.69
check_writing_rules: "numbers not on the extraction card: -12.2"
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

Models from Claude 3.5 to Ministral-8B extracted a smaller share of expert evidence than human annotators did from AI and machine learning research reports (1.2-12.2% vs. 13.9%).

> "Claude 3-Pass 26.8 (2) 13.0 (4) 35.4 (1) 23.6 (3) 1.2 (5)"<span class="cite" data-cite="Javaji et al., 2025, p. 23, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 23
> **Caption:** The quote from Javaji et al., 2025, p. 23, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F8-quote.png]]


> [!grounding]- Grounding screenshot: Table 5, p. 23
> **Caption:** Table 5 of Javaji et al. 2025, the table that the numbers come from.
>
> ![[javajiCanAIValidate2025-src-table5-p23.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Distribution of extracted evidence categories (Experimental, Observational, Comparative, Statistical, Expert)..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Six LLMs across three prompting strategies, with evidence categories classified automatically by claude-3-5-sonnet-20241022..

### How?

> **Reference test:** Human-annotated evidence type distribution on CLAIM-BENCH..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact evaluation dates Not reported..

### Who?

> **Population:** Evidence passages extracted from 100 full-length 2024 AI/ML research papers..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human Statistical evidence | 25.3 | % | 23 |
| Human Experimental evidence | 23.7 | % | 23 |
| Human Comparative evidence | 20.8 | % | 23 |
| Human Observational evidence | 16.3 | % | 23 |
| Human Expert evidence | 13.9 | % | 23 |
| Lowest LLM Expert evidence (Claude 3-Pass) | 1.2 | % | 23 |
| Highest LLM Expert evidence (Ministral 3-Pass) | 12.2 | % | 23 |
| Lowest LLM Comparative evidence (Ministral 3-Pass) | 19.7 | % | 23 |
| Highest LLM Comparative evidence (Claude 3-Pass) | 35.4 | % | 23 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: The mix of evidence types may differ in other research fields
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The observed mix of evidence types may differ with specialized architectures
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]: Different human evidence selections can change which passages enter the type comparison
- [[sysrev/dgraph/caveats/CVT - A tested model also categorized outputs|CVT V-V4 - One of the evaluated models, Claude 3.5 Sonnet, also categorized the outputs used in the qualitative comparisons.]]: The model that assigned evidence types was also a source of outputs being compared

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to connect reported data to the conclusions that authors draw from them|CLM C-C4b - LLMs struggle to connect reported data to the conclusions that authors draw from them.]]: The comparison shows that models identify expert evidence less often than human annotators do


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
| `aliases` | EVD - Models from Claude 3.5 to Ministral-8B extracted a smaller share of expert evidence than human annotators did from AI and machine learning research reports (1.2-12.2% vs. 13.9%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Assesses whether LLMs capture deep synthesis ('expert') evidence vs surface comparative evidence compared to humans (Q2, Q3). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs struggle to connect reported data to the conclusions that authors draw from them/CLM C-C4b - LLMs struggle to connect reported data to the conclusions that authors draw from them.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-e1ea-76bc-b1a1-843a187ab721 |
| `draftID` | E-F8 |
| `title` | Models selected less of the authors’ interpretation |
| `summary` | Models selected less of the authors’ interpretation. Primary result. Expert evidence, which includes the authors’ synthesis or interpretation, made up 1.2% to 12.2% of model selections versus 13.9% of human selections (Table 5, p. 2377). Most model settings selected a greater share of comparative evidence than human annotators did. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 23 |
| `check_detail_check` | minor (partly, supported; by another model) |
| `check_decision_model_score` | 0.69 |
| `check_writing_rules` | numbers not on the extraction card: -12.2 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
