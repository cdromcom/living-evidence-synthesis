---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Fine-tuned SciBERT mislabeled more author-extracted non-causal conclusions from multidisciplinary abstracts than most models using basic prompts, but fewer than GPT-5 (false-positive rate: 0.358 vs. 0.127-0.308 and 0.396)."
evd_tier: primary
evd_tier_reason: "Reveals the calibration trade-off between fine-tuned encoders, TF-IDF baselines, and LLMs in classification-only evaluation."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Supervised fine-tuning alone does not reliably prevent false causal labels|CLM C-C2b - Supervised fine-tuning alone does not reliably prevent false causal labels.]]"
  - "[[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels|CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f0f3-7ca0-a208-a71b74572d5b
draftID: E-F16
title: "SciBERT produced more false causal labels"
summary: "SciBERT produced more false causal labels. Primary, not yet confirmed by a human. On human-written conclusions, SciBERT’s false-positive rate against author labels was 0.358, compared with 0.127–0.308 for seven LLMs and 0.396 for GPT-5 (Table 3, p. 12597). TF-IDF classifiers had higher false-positive rates than SciBERT, ranging from 0.427 to 0.750 (Table 3, p. 12597)."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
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
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.78
check_writing_rules: "numbers not on the extraction card: -0.308"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

## Evidence

Fine-tuned SciBERT mislabeled more author-extracted non-causal conclusions from multidisciplinary abstracts than most models using basic prompts, but fewer than GPT-5 (false-positive rate: 0.358 vs. 0.127-0.308 and 0.396).

> "While SciBERT achieves the highest aggregate F1, its false-positive rate (0.358) is higher than that of seven of the eight LLMs. Classical TF-IDF classifiers exhibit the highest false-positive rates (0.427–0.750)."<span class="cite" data-cite="Ko et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Ko et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F16-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 6
> **Caption:** Table 3 of Ko et al. 2026, the table that the numbers come from.
>
> ![[koCanLLMsReliably2026-src-table3-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** False-positive causal classification rate on non-causal conclusions..
>
> **Outcome measured:** accuracy: False-positive rate (SciBERT) = 0.358 proportion (PDF page 6); accuracy: False-positive rate (GPT-4o mini) = 0.127 proportion (PDF page 6); accuracy: False-positive rate (GPT-4o) = 0.192 proportion (PDF page 6); accuracy: False-positive rate (Llama 3.3 70B) = 0.308 proportion (PDF page 6); accuracy: False-positive rate (GPT-5) = 0.396 proportion (PDF page 6); accuracy: False-positive rate (TF-IDF + LogReg) = 0.427 proportion (PDF page 6); accuracy: False-positive rate (TF-IDF + RandomForest) = 0.750 proportion (PDF page 6).
>
> **Index test (AI system):** Eight frontier LLMs under Basic prompting, fine-tuned SciBERT, and three TF-IDF classifiers..

### How?

> **Reference test:** Consensus causal vs non-causal labels manually annotated by two authors..

### When?

> **Timeframe:** LLM inference 2026-05-13 to 2026-05-26; SciBERT allenai/scibert_scivocab_uncased; LLM versions per Table B.4..

### Who?

> **Population:** 1,000 human-annotated main conclusions from abstracts spanning 20 disciplines..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| SciBERT FPR | 0.358 | proportion | 6 |
| LLMs with lower FPR than SciBERT | 7 | models | 7 |
| Total LLMs | 8 | models | 7 |
| GPT-4o mini classification-only FPR | 0.127 | proportion | 6 |
| GPT-4o classification-only FPR | 0.192 | proportion | 6 |
| Llama 3.3 70B classification-only FPR | 0.308 | proportion | 6 |
| GPT-5 classification-only FPR | 0.396 | proportion | 6 |
| TF-IDF minimum FPR (LogReg) | 0.427 | proportion | 6 |
| TF-IDF maximum FPR (RandomForest) | 0.750 | proportion | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The study did not test a fully supervised pipeline|CVT V-V7 - The study did not test a supervised pipeline that both extracted conclusions and classified them.]]: Classification-only false-positive rates do not show what would happen after supervised extraction

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Supervised fine-tuning alone does not reliably prevent false causal labels|CLM C-C2b - Supervised fine-tuning alone does not reliably prevent false causal labels.]]: The classification-only comparison shows that supervised training does not guarantee fewer false positives
- [[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels|CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]: The classification-only false-positive rates supply the other side of the comparison with overall scores


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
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
| `aliases` | EVD - Fine-tuned SciBERT mislabeled more author-extracted non-causal conclusions from multidisciplinary abstracts than most models using basic prompts, but fewer than GPT-5 (false-positive rate: 0.358 vs. 0.127-0.308 and 0.396). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reveals the calibration trade-off between fine-tuned encoders, TF-IDF baselines, and LLMs in classification-only evaluation. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Supervised fine-tuning alone does not reliably prevent false causal labels/CLM C-C2b - Supervised fine-tuning alone does not reliably prevent false causal labels.]]; [[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels/CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f0f3-7ca0-a208-a71b74572d5b |
| `draftID` | E-F16 |
| `title` | SciBERT produced more false causal labels |
| `summary` | SciBERT produced more false causal labels. Primary, not yet confirmed by a human. On human-written conclusions, SciBERT’s false-positive rate against author labels was 0.358, compared with 0.127–0.308 for seven LLMs and 0.396 for GPT-5 (Table 3, p. 12597). TF-IDF classifiers had higher false-positive rates than SciBERT, ranging from 0.427 to 0.750 (Table 3, p. 12597). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.78 |
| `check_writing_rules` | numbers not on the extraction card: -0.308 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
