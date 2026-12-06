---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-7cb9-7a3e-9c8c-6feccd34ee73
draftID: C-C4
title: "Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods."
summary: "Accuracy alone can hide weak detection of rare methods features, as the linearity check illustrates. Precision and recall show whether a model finds the positive cases and how often its positive calls are right."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
  - "paper/zhangLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/not-addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "-18"
check_detail_check: "minor (partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
---

## Claim

Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "To mitigate this, we recommend complementary metrics less sensitive to class imbalance, such as F1 scores and PR-AUC, which provide better discriminatory power when benchmarking models against human reviewers." (Zhang et al. Not reported, p. -18, Discussion)

> [!grounding]- Grounding screenshot: quote, p. -18
> **Caption:** The quote from Zhang et al. Not reported, p. -18, Discussion, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]]: The criterion-level results show why accuracy can be misleading when positive cases are uncommon
- [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]]: Weak detection of positive cases illustrates what an aggregate score can hide
- [[sysrev/dgraph/evidence/EVD - Confidence rankings lagged binary randomization judgments|EVD E-F18 · Confidence rankings lagged binary randomization judgments]]: The confidence-score results show why precision-recall measures matter when positive cases are rare

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim explains why overall accuracy is not enough to judge methods appraisal

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]
- [[sysrev/dgraph/caveats/CVT - No human confidence rankings|CVT V-V6 - Reviewers gave no continuous confidence scores, so their judgments could not be compared with models using AUC or PR-AUC.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/808d909f1712.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/826cd9d84914.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/5050d076e321.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/00201cbc685c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/8d8bd64a4e58.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0990fc243d1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/b19d53222d65.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/4b1ceb619209.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f59cac057ec7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/2f1054e1da10.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/0b6bdb4b65cb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/31b84b322a06.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-7cb9-7a3e-9c8c-6feccd34ee73 |
| `draftID` | C-C4 |
| `title` | Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods. |
| `summary` | Accuracy alone can hide weak detection of rare methods features, as the linearity check illustrates. Precision and recall show whether a model finds the positive cases and how often its positive calls are right. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | -18 |
| `check_detail_check` | minor (partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |

</details>
