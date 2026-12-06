---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 18 LLMs judging novelty overlap in computing research reports did better with full text than abstracts before evidence checks, but worse after (mean F1 score change: raw up 3.9 points for 13 models; verified down 5.0 points for 16)."
evd_tier: primary
evd_tier_reason: "Directly tests how paper content length affects LLM novelty judgment accuracy and faithfulness."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when they receive more of each report|CLM C-C3b - LLMs have more trouble backing up novelty judgments when they receive more of each report.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8241-7ba9-ae2c-6acb70967bd3
draftID: E-F7
title: "Primary: More text usually lowers verified scores"
summary: "Primary: More text usually lowers verified scores. Compared with abstracts, full reports raised raw F1 for 13 of 18 models, with a mean gain of 3.9 points (Section 5.2, p. 7). Verified F1 fell for 16 of 18 models, with a mean loss of 5.0 points (Section 5.2, p. 7). GPT-5.5 and GPT-5.4-mini were exceptions: their Verified F1 rose from 45.2% to 58.5% and 34.4% to 39.5%, respectively (Table 12, p. ..."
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
page: "7"
check_detail_check: "minor (partly, supported; by another model)"
check_decision_model_score: 0.84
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

18 LLMs judging novelty overlap in computing research reports did better with full text than abstracts before evidence checks, but worse after (mean F1 score change: raw up 3.9 points for 13 models; verified down 5.0 points for 16).

> "Raw F1 increases for 13 of 18 models, with a mean gain of 3.9 points. But verified F1 decreases for 16 of 18 models, with a mean loss of 5.0 points."<span class="cite" data-cite="Zhang et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Zhang et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 12, p. 19
> **Caption:** Table 12 of Zhang et al. 2026, the table that the numbers come from.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-src-table12-p19.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Effect of paper context length on per-dimension novelty overlap accuracy and faithfulness.
>
> **Outcome measured:** accuracy: Mean Raw F1 gain (abstract to full paper) = 3.9 percentage points (PDF page 7); accuracy: Mean Verified F1 loss (abstract to full paper) = 5.0 percentage points (PDF page 7); accuracy: Verified F1 (GPT-5.5, abstract) = 45.2 % (PDF page 19); accuracy: Verified F1 (GPT-5.5, full paper) = 58.5 % (PDF page 19); accuracy: Verified F1 (GPT-5.4-mini, abstract) = 34.4 % (PDF page 19); accuracy: Verified F1 (GPT-5.4-mini, full paper) = 39.5 % (PDF page 19).
>
> **Index test (AI system):** 18 LLMs run at three input granularities: abstract (1k tokens), abstract+intro (4k tokens), and full paper (16k tokens).

### How?

> **Reference test:** Human-adjudicated labels, verbatim evidence check, and external LLM mismatch judge.

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Models with increased raw F1 | 13 | models | 7 |
| Total evaluated models | 18 | models | 7 |
| Mean raw F1 gain | 3.9 | percentage points | 7 |
| Models with decreased Verified F1 | 16 | models | 7 |
| Mean Verified F1 loss | 5.0 | percentage points | 7 |
| GPT-5.5 abstract VF1 | 45.2 | % | 19 |
| GPT-5.5 full-paper VF1 | 58.5 | % | 19 |
| GPT-5.4-mini abstract VF1 | 34.4 | % | 19 |
| GPT-5.4-mini full-paper VF1 | 39.5 | % | 19 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The effects of using more of each report have not been tested across disciplines
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: The effect of input length on verified scores may depend on the judge used

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when they receive more of each report|CLM C-C3b - LLMs have more trouble backing up novelty judgments when they receive more of each report.]]: The comparison across input lengths shows that longer inputs can worsen evidence grounding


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
| `aliases` | EVD - 18 LLMs judging novelty overlap in computing research reports did better with full text than abstracts before evidence checks, but worse after (mean F1 score change: raw up 3.9 points for 13 models; verified down 5.0 points for 16). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly tests how paper content length affects LLM novelty judgment accuracy and faithfulness. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when they receive more of each report/CLM C-C3b - LLMs have more trouble backing up novelty judgments when they receive more of each report.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8241-7ba9-ae2c-6acb70967bd3 |
| `draftID` | E-F7 |
| `title` | Primary: More text usually lowers verified scores |
| `summary` | Primary: More text usually lowers verified scores. Compared with abstracts, full reports raised raw F1 for 13 of 18 models, with a mean gain of 3.9 points (Section 5.2, p. 7). Verified F1 fell for 16 of 18 models, with a mean loss of 5.0 points (Section 5.2, p. 7). GPT-5.5 and GPT-5.4-mini were exceptions: their Verified F1 rose from 45.2% to 58.5% and 34.4% to 39.5%, respectively (Table 12, p. ... |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 7 |
| `check_detail_check` | minor (partly, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
