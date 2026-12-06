---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime reported for other backends (8b model; results averaged over 20 independent runs)."
evd_tier: secondary
evd_tier_reason: "Reports computational runtime, hardware requirements, and replication count for running open-weight Llama-3.1 (8b) experiments."
answers_QUE:
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - The judge favored its own model family|EVD E-F17 · The judge favored its own model family]]"
  - "[[sysrev/dgraph/evidence/EVD - The cutoff hurt the strongest backend|EVD E-F18 · The cutoff hurt the strongest backend]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-3394-7e94-bebf-94ce0a44469d
draftID: E-F19
title: "Only one backend had reported timing"
summary: "Only one backend had reported timing. A Llama-3.1 (8b) run took about 20 minutes on one NVIDIA A100 40 GB GPU (Section 5, p. 9). The authors report averaging results over 20 independent runs but give no timing figures for the other backends (Section 5, p. 9)."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "9"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "flagged: caps_ok"
check_review_status: "needs JP review"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime reported for other backends (8b model; results averaged over 20 independent runs).

> "Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 9, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F19-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Computational benchmark / implementation report.
>
> **Outcome measured:** Wall-clock runtime per experimental run and number of independent runs.
>
> **Tools or models:** GAR backed by Llama-3.1 (8b) via Ollama on 1 NVIDIA A100 40G GPU.

### How?

> **Comparison:** Not reported.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Experimental evaluation runs of GAR.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPU count | 1 | GPU | 9 |
| GPU memory | 40 | GB | 9 |
| Runtime per run (Llama-3.1 8b) | 20 | minutes | 9 |
| Independent runs averaged | 20 | runs | 9 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM review agents work with both proprietary and open-weight models|CLM C-C3 - LLM review agents work with both proprietary and open-weight models.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime reported for other backends (8b model; results averaged over 20 independent runs). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reports computational runtime, hardware requirements, and replication count for running open-weight Llama-3.1 (8b) experiments. |
| `answers_QUE` |  |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - The judge favored its own model family/EVD E-F17 · The judge favored its own model family]]; [[sysrev/dgraph/evidence/EVD - The cutoff hurt the strongest backend/EVD E-F18 · The cutoff hurt the strongest backend]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-3394-7e94-bebf-94ce0a44469d |
| `draftID` | E-F19 |
| `title` | Only one backend had reported timing |
| `summary` | Only one backend had reported timing. A Llama-3.1 (8b) run took about 20 minutes on one NVIDIA A100 40 GB GPU (Section 5, p. 9). The authors report averaging results over 20 independent runs but give no timing figures for the other backends (Section 5, p. 9). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Review generation and recommendation |

</details>
