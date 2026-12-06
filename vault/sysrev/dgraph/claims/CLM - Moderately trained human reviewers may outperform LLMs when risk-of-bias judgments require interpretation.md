---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess the methodological rigor of randomized trial reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs match expert reviewers' judgments about risk of bias in randomized trials]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q3 - How accurately can LLMs assess the methodological rigor of randomized trial reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-7e6c-7f91-982b-20e755cf7c42
draftID: C-C3
title: "Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation."
summary: "The less experienced reviewer matched the expert more closely than either model did, including on several items that required interpretation. That comparison does not establish a general advantage for human reviewers."
source: "[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]"
citekey: lettnerNewPeerReviewer2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/clm"
  - "paper/lettnerNewPeerReviewer2026"
  - "appraisal/construct-validity/high-risk"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "1450"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M2-H8
tripod_llm_pct: 75pct
---

## Claim

Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "These findings suggest that even moderate methodological training may enable human reviewers to outperform current AI systems in more complex appraisal domains, particularly those requiring interpretive judgement and experience-based pattern recognition."<span class="cite" data-cite="Lettner et al., 2026, p. 1450, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1450
> **Caption:** The quote from Lettner et al., 2026, p. 1450, Discussion, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]]: The model's deviations from the expert provide one side of the human-model comparison
- [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]]: The model's deviations from the expert provide one side of the human-model comparison
- [[sysrev/dgraph/evidence/EVD - The less experienced reviewer differed less often|EVD E-F5 · The less experienced reviewer differed less often]]: The novice reviewer's deviation rate gives the model error rates a human benchmark
- [[sysrev/dgraph/evidence/EVD - The human pair matched on most items|EVD E-F7 · The human pair matched on most items]]: Agreement between the human reviewers gives the model results a human benchmark
- [[sysrev/dgraph/evidence/EVD - Human and model pairs ranked items similarly|EVD E-F8 · Human and model pairs ranked items similarly]]: The agreement results help compare human and model judgments
- [[sysrev/dgraph/evidence/EVD - Model ratings correlated most strongly with each other|EVD E-F9 · Model ratings correlated most strongly with each other]]: The agreement results help compare human and model judgments
- [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]]: The reversal counts compare how often models and the novice reached the opposite judgment from the expert

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess the methodological rigor of randomized trial reports]]: The claim compares appraisal performance when the criteria require interpretation
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs match expert reviewers' judgments about risk of bias in randomized trials]]: The claim identifies where a human reviewer may match the expert better than an LLM
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q3 - How accurately can LLMs assess the methodological rigor of randomized trial reports]]: The claim distinguishes interpretive appraisal from simpler judgments

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Whole-trial ratings can miss outcome differences|CVT V-V1 - Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required.]]
- [[sysrev/dgraph/caveats/CVT - The study did not test repeatability|CVT V-V10 - Each model rated each report only once, so the study could not assess run-to-run reproducibility.]]
- [[sysrev/dgraph/caveats/CVT - Naming the right checklist is not enough|CVT V-V11 - The models' claims that they used the revised checklist did not verify that they applied it correctly.]]
- [[sysrev/dgraph/caveats/CVT - Evidence scattered across reports was harder to use|CVT V-V2 - The models sometimes missed or misread trial methods described indirectly or scattered across the report.]]
- [[sysrev/dgraph/caveats/CVT - Matching ratings can be hard to audit|CVT V-V3 - The models' underlying reasoning was often inaccessible, making individual risk-of-bias judgments hard to audit.]]
- [[sysrev/dgraph/caveats/CVT - Reviewers may accept model ratings without checking|CVT V-V4 - Reviewers may accept AI risk-of-bias judgments without checking them against expert judgment.]]
- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]
- [[sysrev/dgraph/caveats/CVT - The reasoning setup is unclear|CVT V-V6 - The study's deep-reasoning setup may not reflect how the models perform in other configurations.]]
- [[sysrev/dgraph/caveats/CVT - One expert is not a consensus benchmark|CVT V-V7 - The benchmark used a single expert's judgments rather than a consensus or an adjudicated reference.]]
- [[sysrev/dgraph/caveats/CVT - The study did not measure workflow effects|CVT V-V8 - The study did not measure workflow outcomes such as appraisal time, resource use or user satisfaction.]]
- [[sysrev/dgraph/caveats/CVT - The results apply to the versions tested|CVT V-V9 - The findings reflect the model versions tested and may not hold as AI systems change.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/da81a734aff4.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/204cedb732a3.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/9bc11188070a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0cb34fda521.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/eed3c4d5daaa.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2513396f603.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/280d8bf45b04.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ede71ce3e682.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/68d894534eda.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d3b475b7b470.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/85434c7feb8e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/62a007971e63.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs assess the methodological rigor of randomized trial reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How well can LLMs match expert reviewers' judgments about risk of bias in randomized trials]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q3 - How accurately can LLMs assess the methodological rigor of randomized trial reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-7e6c-7f91-982b-20e755cf7c42 |
| `draftID` | C-C3 |
| `title` | Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation. |
| `summary` | The less experienced reviewer matched the expert more closely than either model did, including on several items that required interpretation. That comparison does not establish a general advantage for human reviewers. |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/clm; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1450 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |

</details>
