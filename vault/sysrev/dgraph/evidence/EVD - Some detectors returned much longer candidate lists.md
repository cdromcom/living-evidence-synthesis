---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - With a cap of 10, GPT 5 and DeepSeek Reasoner v3.1 flagged more passages per machine learning research report than Claude Sonnet 4.5, Grok 4 and Gemini 2.5 Pro (medians: 9 and 9 vs. 5, 4-5 and 4)."
evd_tier: secondary
evd_tier_reason: "Explains why accuracy plateaus earlier for some models than others by comparing how many error candidates each model outputs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages|CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d37-403e-7231-a375-207665eb6df2
draftID: E-F6
title: "Some detectors returned much longer candidate lists"
summary: "Some detectors returned much longer candidate lists. Secondary finding. GPT 5 and DeepSeek Reasoner v3.1 each returned a median of 9 passages, compared with 5 for Claude Sonnet 4.5 (Table 8, p. 17). Grok 4 returned a median of 4 or 5, depending on the insertion group, and Gemini 2.5 Pro returned 4 (Table 8, p. 17)."
source: "[[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]"
citekey: xiFLAWSBenchmarkError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/xiFLAWSBenchmarkError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/error-detection"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "numbers not on the extraction card: -5"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 76pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]

## Evidence

With a cap of 10, GPT 5 and DeepSeek Reasoner v3.1 flagged more passages per machine learning research report than Claude Sonnet 4.5, Grok 4 and Gemini 2.5 Pro (medians: 9 and 9 vs. 5, 4-5 and 4).

> "This is especially evident in the median counts: DeepSeek Reasoner v3.1 and GPT 5 typically produce 9 error spans, whereas Claude Sonnet 4.5 and Grok 4 produce around 5, and Gemini 2.5 Pro produces only 4."<span class="cite" data-cite="Xi et al., 2026, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Xi et al., 2026, p. 16, Results, highlighted on the page.
>
> ![[xiFLAWSBenchmarkError2026-evd-E-F6-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Number of candidate error text excerpts returned per paper.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** GPT 5, DeepSeek Reasoner v3.1, Claude Sonnet 4.5, Grok 4, and Gemini 2.5 Pro prompted for up to 10 candidates.

### How?

> **Reference test:** Prompt cap of 10 candidate error excerpts.

### When?

> **Timeframe:** ICML 2025 papers (downloaded Oct 9, 2025); model cutoffs Jul 2024 to Mar 2025.

### Who?

> **Population:** 713 ICML 2025 paper-error pairs (448 Gemini 2.5 Pro-inserted, 265 GPT 5-inserted).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Prompt maximum candidates | 10 | count | 16 |
| GPT 5 median candidates | 9 | count | 17 |
| GPT 5 mean candidates (Gemini-inserted) | 8.56 | count | 17 |
| GPT 5 mean candidates (GPT 5-inserted) | 8.43 | count | 17 |
| DeepSeek Reasoner v3.1 median candidates | 9 | count | 17 |
| DeepSeek Reasoner v3.1 mean candidates (Gemini-inserted) | 7.77 | count | 17 |
| DeepSeek Reasoner v3.1 mean candidates (GPT 5-inserted) | 7.65 | count | 17 |
| Claude Sonnet 4.5 median candidates | 5 | count | 17 |
| Claude Sonnet 4.5 mean candidates (Gemini-inserted) | 5.41 | count | 17 |
| Claude Sonnet 4.5 mean candidates (GPT 5-inserted) | 5.32 | count | 17 |
| Grok 4 median candidates (Gemini-inserted) | 5 | count | 17 |
| Grok 4 median candidates (GPT 5-inserted) | 4 | count | 17 |
| Grok 4 mean candidates (Gemini-inserted) | 4.88 | count | 17 |
| Grok 4 mean candidates (GPT 5-inserted) | 4.60 | count | 17 |
| Gemini 2.5 Pro median candidates | 4 | count | 17 |
| Gemini 2.5 Pro mean candidates (Gemini-inserted) | 3.83 | count | 17 |
| Gemini 2.5 Pro mean candidates (GPT 5-inserted) | 3.79 | count | 17 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages|CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]]: The models that benefited from larger cutoffs also tended to return longer candidate lists


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/c9b4f548b506.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/406d972942e6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/73c93de28480.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/c4eae395a0e4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/0e5962e1e3f8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/148c419afacd.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/54fe14e207ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/135342d03829.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/0ecd36da08db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/afc94083b2c8.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/5976ee72b5b4.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/ebb4cbd67e18.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:46 | `caption-verify-v1.md` (not in a git repository) | `responses/292cc415ffcd.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - With a cap of 10, GPT 5 and DeepSeek Reasoner v3.1 flagged more passages per machine learning research report than Claude Sonnet 4.5, Grok 4 and Gemini 2.5 Pro (medians: 9 and 9 vs. 5, 4-5 and 4). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Explains why accuracy plateaus earlier for some models than others by comparing how many error candidates each model outputs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages/CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d37-403e-7231-a375-207665eb6df2 |
| `draftID` | E-F6 |
| `title` | Some detectors returned much longer candidate lists |
| `summary` | Some detectors returned much longer candidate lists. Secondary finding. GPT 5 and DeepSeek Reasoner v3.1 each returned a median of 9 passages, compared with 5 for Claude Sonnet 4.5 (Table 8, p. 17). Grok 4 returned a median of 4 or 5, depending on the insertion group, and Gemini 2.5 Pro returned 4 (Table 8, p. 17). |
| `source` | [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026/Xi et al. 2026]] |
| `citekey` | xiFLAWSBenchmarkError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/xiFLAWSBenchmarkError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | numbers not on the extraction card: -5 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Error detection |

</details>
