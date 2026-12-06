---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Errors in chatbot appraisals limit their broad use in health sciences research."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs judge the methodological rigor of systematic reviews]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the methodological rigor of systematic reviews]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-74ec-700a-aa09-9e284725af74
draftID: C-C6
title: "Errors in chatbot appraisals limit their broad use in health sciences research."
summary: "Appraisal errors limit what researchers can delegate to these chatbots. In practice, keep expert review of the final judgments."
source: "[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]"
citekey: foreroAutomatedAnalysesRisk2025
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/clm"
  - "paper/foreroAutomatedAnalysesRisk2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/partial"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "1474"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 64pct
---

## Claim

Errors in chatbot appraisals limit their broad use in health sciences research.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Common errors in LLMs outputs are a major barrier to a broad use in health sciences research, as the tools employed for scientific activities should have a high accuracy."<span class="cite" data-cite="Forero et al., 2025, p. 1474, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1474
> **Caption:** The quote from Forero et al., 2025, p. 1474, Discussion, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-clm-C-C6-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy|EVD E-F1 · Gemini led on overall ROBIS accuracy]]: The accuracy comparison measures errors in overall risk-of-bias ratings
- [[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy|EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]]: The accuracy comparison measures errors in overall risk-of-bias ratings
- [[sysrev/dgraph/evidence/EVD - DeepSeek tied Gemini on two ROBIS domains|EVD E-F3 · DeepSeek tied Gemini on two ROBIS domains]]: The accuracy comparison measures errors in overall risk-of-bias ratings
- [[sysrev/dgraph/evidence/EVD - QWEN matched no overall ROBIS ratings|EVD E-F4 · QWEN matched no overall ROBIS ratings]]: The accuracy comparison measures errors in overall risk-of-bias ratings
- [[sysrev/dgraph/evidence/EVD - Gemini led on chance-adjusted ROBIS agreement|EVD E-F5 · Gemini led on chance-adjusted ROBIS agreement]]: The reliability comparison measures agreement with experts on overall risk of bias
- [[sysrev/dgraph/evidence/EVD - ChatGPT showed low chance-adjusted ROBIS agreement|EVD E-F6 · ChatGPT showed low chance-adjusted ROBIS agreement]]: The reliability comparison measures agreement with experts on overall risk of bias
- [[sysrev/dgraph/evidence/EVD - DeepSeek’s ROBIS agreement was near chance|EVD E-F7 · DeepSeek’s ROBIS agreement was near chance]]: The reliability comparison measures agreement with experts on overall risk of bias
- [[sysrev/dgraph/evidence/EVD - QWEN’s ROBIS agreement fell below chance|EVD E-F8 · QWEN’s ROBIS agreement fell below chance]]: The reliability comparison measures agreement with experts on overall risk of bias
- [[sysrev/dgraph/evidence/EVD - ChatGPT trailed both leaders on confidence|EVD E-F11 · ChatGPT trailed both leaders on confidence]]: The accuracy comparison measures errors in overall review confidence ratings
- [[sysrev/dgraph/evidence/EVD - DeepSeek scored better on individual items|EVD E-F12 · DeepSeek scored better on individual items]]: The accuracy comparison measures errors in overall review confidence ratings
- [[sysrev/dgraph/evidence/EVD - ChatGPT showed moderate agreement on confidence|EVD E-F15 · ChatGPT showed moderate agreement on confidence]]: The reliability comparison measures agreement with experts on overall review confidence
- [[sysrev/dgraph/evidence/EVD - DeepSeek showed low agreement on confidence|EVD E-F16 · DeepSeek showed low agreement on confidence]]: The reliability comparison measures agreement with experts on overall review confidence
- [[sysrev/dgraph/evidence/EVD - Some chatbots understated risk of bias|EVD E-F18 · Some chatbots understated risk of bias]]: Underestimated bias and repeated invalid ratings show concrete risks of relying on chatbot appraisals
- [[sysrev/dgraph/evidence/EVD - Some chatbots overstated confidence in results|EVD E-F19 · Some chatbots overstated confidence in results]]: Overstated confidence and nearly fixed ratings show concrete risks of relying on chatbot appraisals

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs judge the methodological rigor of systematic reviews]]: The claim explains why appraisal errors matter for relying on chatbots in research
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the methodological rigor of systematic reviews]]: The claim explains why appraisal errors matter for relying on chatbots in research

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Small, narrow samples|CVT V-V1 - The small sample of 20 systematic reviews per appraisal tool limits how broadly the findings apply.]]
- [[sysrev/dgraph/caveats/CVT - No repeat-run test|CVT V-V2 - The study did not repeat prompts to test whether chatbots gave the same ratings across runs.]]
- [[sysrev/dgraph/caveats/CVT - Unclear causes of errors|CVT V-V3 - Limited access to model training details makes it hard to explain why chatbots gave erroneous ratings.]]
- [[sysrev/dgraph/caveats/CVT - Other review types remain untested|CVT V-V4 - The benchmark did not test whether its findings extend to other review types, such as omics reviews.]]
- [[sysrev/dgraph/caveats/CVT - Limited accuracy measures|CVT V-V5 - The study did not report precision or F1 scores for the appraisal scales with multiple rating categories.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/4f0b91e47766.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/35e21b30e832.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/4d10ff9c9ad8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/cde559cd220c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/fdfe5b71a4fe.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/10e14b20349d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/21f2de71cc4c.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/68209e928b04.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/5c75ce051e19.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/911929dfd04b.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/096379d4294e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c97008213f6c.txt` |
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
| `aliases` | CLM - Errors in chatbot appraisals limit their broad use in health sciences research. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs judge the methodological rigor of systematic reviews]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs judge the methodological rigor of systematic reviews]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-74ec-700a-aa09-9e284725af74 |
| `draftID` | C-C6 |
| `title` | Errors in chatbot appraisals limit their broad use in health sciences research. |
| `summary` | Appraisal errors limit what researchers can delegate to these chatbots. In practice, keep expert review of the final judgments. |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/clm; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1474 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |

</details>
