---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can perform well across bias categories without leading in overall accuracy."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess risk of bias in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs assess risk of bias in research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-6b7e-7c99-a894-5156a24492ca
draftID: C-C3
title: "LLMs can perform well across bias categories without leading in overall accuracy."
summary: "The model with the best balance of precision and recall did not have the highest overall accuracy. The choice of metric changes which model leads."
source: "[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]"
citekey: okekeComparativePerformanceLarge2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
  - "paper/okekeComparativePerformanceLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "1071"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 71pct
---

## Claim

LLMs can perform well across bias categories without leading in overall accuracy.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Conversely, where the objective is comprehensive bias appraisal in which accurate identification of rare or complex bias domains carries equal weight, as in detailed HTA or regulatory submissions, models demonstrating higher F1 scores, may offer superior epistemic reliability despite lower global accuracy."<span class="cite" data-cite="Okeke et al., 2026, p. 1071, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1071
> **Caption:** The quote from Okeke et al., 2026, p. 1071, Discussion, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)


### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]]: Overall accuracy provides the comparison for judging performance across bias categories
- [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]]: F1 scores show performance when less common classes receive equal weight
- [[sysrev/dgraph/evidence/EVD - Primary Anthropic’s models differed substantially|EVD E-F4 · Primary: Anthropic’s models differed substantially]]: The classification results help show what overall accuracy can miss
- [[sysrev/dgraph/evidence/EVD - Primary OpenAI’s models spanned both extremes|EVD E-F5 · Primary: OpenAI’s models spanned both extremes]]: The classification results help assess performance beyond the most common judgments
- [[sysrev/dgraph/evidence/EVD - Primary xAI’s configurations were not interchangeable|EVD E-F7 · Primary: xAI’s configurations were not interchangeable]]: The results help assess judgments that an overall accuracy figure can obscure

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess risk of bias in research reports]]: The claim distinguishes appraisal across bias categories from accuracy averaged over all items
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs assess risk of bias in research reports]]: The claim explains why the choice of metric matters when comparing models with expert judgments

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]
- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]
- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]
- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]
- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]
- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]
- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]
- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/ef9147d5900e.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/8d4fdf2a9b57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/eb13ac1c7712.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/d58f024f1e94.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/425bf185635f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e77810825d20.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/15b8408e1a37.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2a6cf75a4b73.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/90e9739b396d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/945f832db5bb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/9f4b81a142c7.txt` |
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
| `aliases` | CLM - LLMs can perform well across bias categories without leading in overall accuracy. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs assess risk of bias in research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs assess risk of bias in research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-6b7e-7c99-a894-5156a24492ca |
| `draftID` | C-C3 |
| `title` | LLMs can perform well across bias categories without leading in overall accuracy. |
| `summary` | The model with the best balance of precision and recall did not have the highest overall accuracy. The choice of metric changes which model leads. |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1071 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |

</details>
