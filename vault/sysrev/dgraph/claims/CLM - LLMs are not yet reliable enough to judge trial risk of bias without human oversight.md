---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5b-9945-77e8-bd31-3c97d2943464
draftID: C-C1
title: "LLMs are not yet reliable enough to judge trial risk of bias without human oversight."
summary: "The tested models did not agree with published human judgments well enough to assess trial risk of bias without human oversight."
source: "[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]"
citekey: nyrhiLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
  - "paper/nyrhiLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "5"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M6-H1
tripod_llm_pct: 79pct
---

## Claim

LLMs are not yet reliable enough to judge trial risk of bias without human oversight.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "None of the evaluated LLM were reliable enough for independent machine-automated risk-of-bias judgement with either the RoB 1 or RoB 2 tools."<span class="cite" data-cite="Nyrhi et al., 2026, p. 5, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Nyrhi et al., 2026, p. 5, Discussion, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]]: The model's fair agreement on the simpler tool falls short of what the authors consider reliable
- [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]]: The model shows only fair agreement with expert ratings on the simpler tool
- [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]]: The model's fair agreement on the simpler tool does not establish independent reliability
- [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]]: The model agrees only fairly with the published ratings on the simpler tool
- [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]]: Weak agreement on the newer tool limits confidence in this model's ratings without review
- [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]]: Even the best kappa on the newer tool shows limited agreement with expert ratings
- [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]]: The model's low agreement on the newer tool argues against independent use
- [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]]: The model's agreement on the newer tool does not support replacing expert judgment
- [[sysrev/dgraph/evidence/EVD - ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F21 · ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)]]: This model's diagnostic results show limitations in separating risk categories on the newer tool
- [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F22 · Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)]]: The diagnostic results show why agreement alone does not establish readiness for independent use
- [[sysrev/dgraph/evidence/EVD - DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F23 · DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)]]: The model's diagnostic performance on the newer tool shows errors that matter for independent use
- [[sysrev/dgraph/evidence/EVD - Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F24 · Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)]]: The diagnostic results show that the model did not reliably distinguish risk levels on the newer tool

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim sets a limit on using LLMs alone to screen trials for bias
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]: The claim concludes that the models' ratings do not match expert ratings well enough for independent use
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim rules out independent assessment in systematic reviews for the tested models

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Published ratings are not error-free|CVT V-V1 - Published expert ratings may contain errors, so disagreement with them does not always mean the model is wrong.]]
- [[sysrev/dgraph/caveats/CVT - Trials were not randomly selected|CVT V-V2 - Selecting trials alphabetically and chronologically rather than at random may limit how well the results generalize.]]
- [[sysrev/dgraph/caveats/CVT - No specialty or publication-date comparisons|CVT V-V3 - Too few trials per subgroup prevented comparisons by clinical specialty or publication date.]]
- [[sysrev/dgraph/caveats/CVT - Ratings may cluster by review|CVT V-V4 - Trials came from few reviews, so expert ratings for trials in the same review may be correlated.]]
- [[sysrev/dgraph/caveats/CVT - Category imbalance affects kappa|CVT V-V5 - When one rating dominates, kappa can make disagreement on contextual bias assessments look worse than it is.]]
- [[sysrev/dgraph/caveats/CVT - Possible training exposure|CVT V-V6 - The models may have seen the published reference meta-analyses during training, so the benchmark may not test unseen material.]]
- [[sysrev/dgraph/caveats/CVT - Models did not retrieve public protocols|CVT V-V7 - The tested models failed to retrieve public trial protocols even when prompted and given the correct registration numbers by their own search.]]
- [[sysrev/dgraph/caveats/CVT - Results apply to the tested releases|CVT V-V8 - Rapid model updates limit how long these performance estimates apply.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/c2219ff80b0f.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/140009fa8a62.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/131b998cb59c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/a9babcdfe1de.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/ee41b3132421.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f57dbaa008ff.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/5f2510979528.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/10ac7c454ba5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/9b2045c06df8.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/ffa250d76d7a.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/ff4237355ef3.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ba0e64b81ecc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/55a3b89d0b76.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/b4d2e056beae.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/3e2b1c59c760.txt` |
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
| `aliases` | CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5b-9945-77e8-bd31-3c97d2943464 |
| `draftID` | C-C1 |
| `title` | LLMs are not yet reliable enough to judge trial risk of bias without human oversight. |
| `summary` | The tested models did not agree with published human judgments well enough to assess trial risk of bias without human oversight. |
| `source` | [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026/Nyrhi et al. 2026]] |
| `citekey` | nyrhiLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/nyrhiLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 5 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M6-H1 |
| `tripod_llm_pct` | 79pct |

</details>
