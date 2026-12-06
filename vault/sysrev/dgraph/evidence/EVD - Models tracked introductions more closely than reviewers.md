---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o and DeepSeek-R1-8B zero-shot assessed novelty in 1,684 NovBench NLP research reports, matching the introductions' novelty descriptions better than human reviewers did (relevance 3.70 and 2.95 vs. 2.79)."
evd_tier: primary
evd_tier_reason: "Directly compares human reviewer Relevance scores against LLM Relevance scores on NovBench."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-5749-783b-9d7e-232f13fb7e8f
draftID: E-F6
title: "Models tracked introductions more closely than reviewers"
summary: "Models tracked introductions more closely than reviewers. Human reviewers scored 2.7899 on Relevance, compared with 2.9475 for DeepSeek-R1-8B and 3.6983 for GPT-4o without examples (Table 2, p. 6). That metric rewards matching the introduction, not making a better novelty judgment."
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/evd"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "6"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 77pct
taskType: "Novelty assessment"
---

## Source

[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

## Evidence

GPT-4o and DeepSeek-R1-8B zero-shot assessed novelty in 1,684 NovBench NLP research reports, matching the introductions' novelty descriptions better than human reviewers did (relevance 3.70 and 2.95 vs. 2.79).

> "Human 2.7899 - - - 2.7899 - - - 2.7899 - - -"<span class="cite" data-cite="Wu et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wu et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-evd-E-F6-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Wu et al. 2026, the table that the numbers come from.
>
> ![[wuNovBenchEvaluatingLarge2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Alignment of novelty evaluations with introduction novelty descriptions (Relevance).
>
> **Outcome measured:** accuracy: Relevance (AvgIMS) = 2.7899 1-5 scale (PDF page 6).
>
> **Index test (AI system):** 11 general-purpose LLMs and 8 specialized LLMs evaluated on Relevance (AvgIMS).

### How?

> **Reference test:** Human reviewer novelty evaluations extracted from EMNLP 2023 peer reviews.

### When?

> **Timeframe:** EMNLP 2023 reviews; models cited 2024–2025; exact run dates not reported.

### Who?

> **Population:** 1,684 EMNLP 2023 NLP paper–review pairs in NovBench.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human reviewer Relevance | 2.7899 | 1-5 scale | 6 |
| Number of general-purpose LLMs | 11 | models | 6 |
| Lowest zero-shot general LLM Relevance (DeepSeek-R1-8B) | 2.9475 | 1-5 scale | 6 |
| Highest zero-shot general LLM Relevance (GPT-4o) | 3.6983 | 1-5 scale | 6 |
| SEA-S zero-shot Relevance | 3.6304 | 1-5 scale | 6 |
| CycleReviewer-70B zero-shot Relevance | 3.4632 | 1-5 scale | 6 |
| SEA-E zero-shot Relevance | 3.4259 | 1-5 scale | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Introductions omit evidence|CVT V-V1 - Using only research report introductions can leave out methods and results needed to judge novelty.]]: Differences from human judgments may reflect the narrower source text available to the models
- [[sysrev/dgraph/caveats/CVT - Reviews mostly cover accepted work|CVT V-V2 - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.]]: The observed gap from human reviewers may differ on a corpus that includes more rejected reports
- [[sysrev/dgraph/caveats/CVT - Main scores do not weight reviewer confidence|CVT V-V5 - The benchmark uses human review comments without accounting for how confident reviewers are in their judgments.]]: The measured gap from human reviews does not distinguish doubtful comments from confident judgments

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: added after a person approved Opus 5.5's check (weak): LLMs track the introduction's novelty points more closely than reviewers do, which hints at a different focus


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/d02feab49763.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/0778c1503845.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/6afb83e00c6e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/5d4f12017abb.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/3aa4ff4e928c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/98d5de220de9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/387c77714a6e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f40aef5da2ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/dbc69868893b.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/809b5573d701.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/219a31590396.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/fc3d6149a147.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/33e6d14b4578.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/243801ed10b4.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-05 23:59 | `caption-verify-v1.md` (not in a git repository) | `responses/ad4058b85e89.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4o and DeepSeek-R1-8B zero-shot assessed novelty in 1,684 NovBench NLP research reports, matching the introductions' novelty descriptions better than human reviewers did (relevance 3.70 and 2.95 vs. 2.79). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares human reviewer Relevance scores against LLM Relevance scores on NovBench. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do/CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-5749-783b-9d7e-232f13fb7e8f |
| `draftID` | E-F6 |
| `title` | Models tracked introductions more closely than reviewers |
| `summary` | Models tracked introductions more closely than reviewers. Human reviewers scored 2.7899 on Relevance, compared with 2.9475 for DeepSeek-R1-8B and 3.6983 for GPT-4o without examples (Table 2, p. 6). That metric rewards matching the introduction, not making a better novelty judgment. |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Novelty assessment |

</details>
