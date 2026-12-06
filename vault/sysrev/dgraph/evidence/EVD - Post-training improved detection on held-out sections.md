---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Fine-tuned Qwen3-14B outperformed its base model at finding injected errors in 1,209 held-out ICML research report sections (Detection@1 F1 score: 55.8% vs. 18.5%; Detection@all F1 score: 60.2% vs. 42.0%)."
evd_tier: primary
evd_tier_reason: "Evaluates post-trained lightweight error detectors against larger general-purpose LLMs on held-out ICML papers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs find scientific errors using evidence from research reports|CLM C-C1d - Post-training helps compact LLMs find scientific errors using evidence from research reports.]]"
  - "[[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors|CLM C-C3 - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-1b6b-76d2-a25b-793b10457fda
draftID: E-F14
title: "Post-training improved detection on held-out sections"
summary: "Post-training improved detection on held-out sections. Primary. Detection@1 scores only the top finding; Detection@all scores the complete set of findings (Section 5.3, p. 9). On 1,209 held-out ICML sections, post-trained Qwen3-14B beat its base model at Detection@1, with F1 of 55.8% compared with 18.5% (Section 5.3, pp. 8–9; Table 5, p. 9). The post-trained model also beat its base at ..."
source: "[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]"
citekey: tuPaperAuditBenchBenchmarkingError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/tuPaperAuditBenchBenchmarkingError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/error-detection"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "9"
check_detail_check: "minor (partly, supported, supported; by another model)"
check_decision_model_score: 0.84
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

## Evidence

Fine-tuned Qwen3-14B outperformed its base model at finding injected errors in 1,209 held-out ICML research report sections (Detection@1 F1 score: 55.8% vs. 18.5%; Detection@all F1 score: 60.2% vs. 42.0%).

> "Qwen3-8B after SFT+RL becomes comparable to larger general-purpose models, and Qwen3-14B reaches the best Detection@1 F1 (55.8%) under our fixed held-out protocol."<span class="cite" data-cite="Tu et al., 2026, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Tu et al., 2026, p. 9, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Section-level scientific error detection under Detection@1 and Detection@all.
>
> **Outcome measured:** accuracy: Detection@1 EC = 52.9 % (PDF page 9); accuracy: Detection@1 FP = 59.0 % (PDF page 9); accuracy: Detection@1 F1 = 55.8 % (PDF page 9); accuracy: Detection@all EC = 57.1 % (PDF page 9); accuracy: Detection@all FP = 63.7 % (PDF page 9); accuracy: Detection@all F1 = 60.2 % (PDF page 9); accuracy: Detection@1 F1 = 55.1 % (PDF page 9); accuracy: Detection@all F1 = 59.7 % (PDF page 9); accuracy: Detection@1 F1 = 32.1 % (PDF page 9); accuracy: Detection@all F1 = 39.8 % (PDF page 9); accuracy: Detection@1 F1 = 50.6 % (PDF page 9); accuracy: Detection@all F1 = 40.1 % (PDF page 9); accuracy: Detection@1 F1 = 48.3 % (PDF page 9); accuracy: Detection@all F1 = 32.8 % (PDF page 9); accuracy: Detection@1 F1 = 45.9 % (PDF page 9); accuracy: Detection@all F1 = 32.6 % (PDF page 9); accuracy: Detection@1 F1 = 30.6 % (PDF page 9); accuracy: Detection@all F1 = 29.1 % (PDF page 9).
>
> **Index test (AI system):** Llama3.2-3B, Qwen3-8B, and Qwen3-14B post-trained with SFT and GRPO RL on 5,161 ICLR/NeurIPS instances.

### How?

> **Reference test:** Injected synthetic ground-truth errors and 4 general-purpose frontier LLMs.

### When?

> **Timeframe:** ICLR, NeurIPS, and ICML 2025 papers; model release and run dates Not reported.

### Who?

> **Population:** 1,209 held-out ICML 2025 corrupted section-level samples (mainly GPT-5 and O4-Mini synthesized).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Training instances | 5,161 | instances | 8 |
| Evaluation instances | 1,209 | samples | 8 |
| Qwen3-14B+SFT+RL Detection@1 EC | 52.9 | % | 9 |
| Qwen3-14B+SFT+RL Detection@1 FP | 59.0 | % | 9 |
| Qwen3-14B+SFT+RL Detection@1 F1 | 55.8 | % | 9 |
| Qwen3-14B base Detection@1 F1 | 18.5 | % | 9 |
| Qwen3-14B+SFT+RL Detection@all EC | 57.1 | % | 9 |
| Qwen3-14B+SFT+RL Detection@all FP | 63.7 | % | 9 |
| Qwen3-14B+SFT+RL Detection@all F1 | 60.2 | % | 9 |
| Qwen3-14B base Detection@all F1 | 42.0 | % | 9 |
| Qwen3-8B+SFT+RL Detection@1 F1 | 55.1 | % | 9 |
| Qwen3-8B+SFT+RL Detection@all F1 | 59.7 | % | 9 |
| Llama3.2-3B+SFT+RL Detection@1 F1 | 32.1 | % | 9 |
| Llama3.2-3B+SFT+RL Detection@all F1 | 39.8 | % | 9 |
| Gemini-2.5-Pro Detection@1 F1 | 50.6 | % | 9 |
| Gemini-2.5-Pro Detection@all F1 | 40.1 | % | 9 |
| Claude-Sonnet-4.5 Detection@1 F1 | 48.3 | % | 9 |
| Claude-Sonnet-4.5 Detection@all F1 | 32.8 | % | 9 |
| Qwen3-235B-A22B Detection@1 F1 | 45.9 | % | 9 |
| Qwen3-235B-A22B Detection@all F1 | 32.6 | % | 9 |
| DeepSeek-V3.1 Detection@1 F1 | 30.6 | % | 9 |
| DeepSeek-V3.1 Detection@all F1 | 29.1 | % | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: The compact detectors were not benchmarked across fields or languages
- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]: Held-out synthetic errors do not test every kind of error a compact detector might encounter
- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: The compact-model comparison applies to the fixed held-out evaluation
- [[sysrev/dgraph/caveats/CVT - Unmatched does not mean wrong|CVT V-V5 - A detector finding that does not match an injected error may still identify a real problem.]]: The held-out labels may omit valid problems flagged by compact detectors

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs find scientific errors using evidence from research reports|CLM C-C1d - Post-training helps compact LLMs find scientific errors using evidence from research reports.]]: The held-out evaluation compares compact detectors before and after post-training
- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors|CLM C-C3 - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors.]]: The held-out comparison tests whether post-trained compact detectors can compete with larger models


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/83c43de3572c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/a916e5e1f1b1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/dcfa0c28061c.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/4e86140d7f29.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f266a32bc23d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/28679011e22c.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/bf7c40738c32.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/fbd8da1ac359.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/2e3aa487a5c9.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/c6cf76ae9010.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/87680de96883.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/062f4dfde0dd.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:39 | `caption-verify-v1.md` (not in a git repository) | `responses/f6eab2a02c29.txt` |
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
| `aliases` | EVD - Fine-tuned Qwen3-14B outperformed its base model at finding injected errors in 1,209 held-out ICML research report sections (Detection@1 F1 score: 55.8% vs. 18.5%; Detection@all F1 score: 60.2% vs. 42.0%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates post-trained lightweight error detectors against larger general-purpose LLMs on held-out ICML papers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs find scientific errors using evidence from research reports/CLM C-C1d - Post-training helps compact LLMs find scientific errors using evidence from research reports.]]; [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors/CLM C-C3 - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-1b6b-76d2-a25b-793b10457fda |
| `draftID` | E-F14 |
| `title` | Post-training improved detection on held-out sections |
| `summary` | Post-training improved detection on held-out sections. Primary. Detection@1 scores only the top finding; Detection@all scores the complete set of findings (Section 5.3, p. 9). On 1,209 held-out ICML sections, post-trained Qwen3-14B beat its base model at Detection@1, with F1 of 55.8% compared with 18.5% (Section 5.3, pp. 8–9; Table 5, p. 9). The post-trained model also beat its base at ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 9 |
| `check_detail_check` | minor (partly, supported, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Error detection |

</details>
