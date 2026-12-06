---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Among 12 models, GPT-5.5, GPT-5.4-mini, Gemini 3.1 Pro and Flash-Lite kept the top four ranks from 619 full report pairs to 85 grouping instances, while GLM-5.1 fell from 5th to 11th and Claude Opus 4.7 fell to last (2.6% verified F1 score)."
evd_tier: secondary
evd_tier_reason: "Compares frontier model rankings between pairwise and multi-paper grouping, contextualizing F9."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs|CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-87fd-756b-ae01-40a8583bb3bf
draftID: E-F18
title: "Secondary: Grouping shifts rankings below the leaders"
summary: "Secondary: Grouping shifts rankings below the leaders. The top four models kept their Verified F1 ranks across pairwise and grouping tasks, but GLM-5.1 dropped from fifth to eleventh (Appendix J, p. 20). Claude Opus 4.7 fell to last on grouping, with 2.6% Verified F1 (Appendix J, p. 20)."
source: "[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]"
citekey: zhangNovGaugeFineGrainedBenchmark2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/evd"
  - "paper/zhangNovGaugeFineGrainedBenchmark2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "20"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 78pct
taskType: "Novelty assessment"
---

## Source

[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]

## Evidence

Among 12 models, GPT-5.5, GPT-5.4-mini, Gemini 3.1 Pro and Flash-Lite kept the top four ranks from 619 full report pairs to 85 grouping instances, while GLM-5.1 fell from 5th to 11th and Claude Opus 4.7 fell to last (2.6% verified F1 score).

> "The top of the leaderboard is stable: GPT-5.5, GPT-5.4-mini, Gemini 3.1 Pro and Flash-Lite hold the top four positions on both evaluations. The middle of the leaderboard is not: GLM-5.1 drops from 5th to 11th (−6 ranks), Claude Opus 4.7 collapses to last place (VF1 = 2.6%), while two DeepSeek-V4 variants jump four ranks in the opposite direction."<span class="cite" data-cite="Zhang et al., 2026, p. 20, Appendix J">1</span>

> [!grounding]- Grounding screenshot: quote, p. 20
> **Caption:** The quote from Zhang et al., 2026, p. 20, Appendix J, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F18-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Leaderboard rank stability across novelty evaluation modes.
>
> **Outcome measured:** accuracy: Grouping mean Verified F1 (Claude Opus 4.7) = 2.6 % (PDF page 20).
>
> **Index test (AI system):** 12 frontier LLMs evaluated on both tasks.

### How?

> **Reference test:** Pairwise Verified F1 rank versus multi-paper grouping Verified F1 rank.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Pairwise (619 pairs) versus multi-paper grouping (85 instances) benchmarks.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Frontier models compared | 12 | models | 20 |
| Stable top models | 4 | models | 20 |
| GLM-5.1 rank drop | 6 | ranks | 20 |
| GLM-5.1 pairwise rank | 5 | rank | 20 |
| GLM-5.1 grouping rank | 11 | rank | 20 |
| Claude Opus 4.7 grouping rank | 12 | rank | 21 |
| Claude Opus 4.7 grouping VF1 | 2.6 | % | 20 |
| DeepSeek-V4 variants rank jump | 4 | ranks | 20 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs|CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]: added after a person approved Opus 5.5's check (weak): Rank shifts and Claude's collapse in grouping hint at harder grouping, but no direct pair-vs-group comparison


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 to 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 19:25 | `draft-nodes-v6.md` (not in a git repository) | `responses/5391fa34461c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/0190fa39119d.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/5f17122fa1c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/3eb33614e5a5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/8863e00a8412.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/192e32c79dcc.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/ac82e6df59ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/bb6db54ed219.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/a26314ce572f.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/1862814dc1c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/68423f3a8dc1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/2c5cf3672b13.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/238fedb1ddec.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 00:01 | `caption-verify-v1.md` (not in a git repository) | `responses/ec0be79396ba.txt` |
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
| `aliases` | EVD - Among 12 models, GPT-5.5, GPT-5.4-mini, Gemini 3.1 Pro and Flash-Lite kept the top four ranks from 619 full report pairs to 85 grouping instances, while GLM-5.1 fell from 5th to 11th and Claude Opus 4.7 fell to last (2.6% verified F1 score). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Compares frontier model rankings between pairwise and multi-paper grouping, contextualizing F9. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs/CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-87fd-756b-ae01-40a8583bb3bf |
| `draftID` | E-F18 |
| `title` | Secondary: Grouping shifts rankings below the leaders |
| `summary` | Secondary: Grouping shifts rankings below the leaders. The top four models kept their Verified F1 ranks across pairwise and grouping tasks, but GLM-5.1 dropped from fifth to eleventh (Appendix J, p. 20). Claude Opus 4.7 fell to last on grouping, with 2.6% Verified F1 (Appendix J, p. 20). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 20 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
