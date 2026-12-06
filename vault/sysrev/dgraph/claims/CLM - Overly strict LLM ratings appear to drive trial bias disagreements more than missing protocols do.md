---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5b-99ab-7337-96a9-17ee9b34bcc6
draftID: C-C4
title: "Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do."
summary: "The authors suggest that overly strict ratings contributed more to overall disagreement than missing protocols. Replacing selective-reporting ratings with expert judgments did not resolve the disagreement."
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
page: "6"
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

Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "suggesting that discordance arose primarily from overly stringent classification rather than protocol retrieval failures."<span class="cite" data-cite="Nyrhi et al., 2026, p. 6, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Nyrhi et al., 2026, p. 6, Discussion, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models flagged concerns more often than experts|EVD E-F26 · Models flagged concerns more often than experts]]: All tested models shifted ratings toward more serious concerns than experts did
- [[sysrev/dgraph/evidence/EVD - Where pooled model and expert ratings differed|EVD E-F27 · Where pooled model and expert ratings differed]]: Experts often rated trials as low risk even when the model assigned a more serious rating
- [[sysrev/dgraph/evidence/EVD - Overall agreement stayed low after substitution|EVD E-F28 · Overall agreement stayed low after substitution]]: Substituting expert selective reporting ratings did not improve overall agreement
- [[sysrev/dgraph/evidence/EVD - Selective-reporting agreement rose after substituting expert ratings|EVD E-F29 · Selective-reporting agreement rose after substituting expert ratings]]: The substitution improved agreement on selective reporting itself, in contrast to overall agreement

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]: The claim identifies a likely reason why model ratings differ from the expert reference
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim explains why access to trial protocols alone may not make model ratings dependable

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Models did not retrieve public protocols|CVT V-V7 - The tested models failed to retrieve public trial protocols even when prompted and given the correct registration numbers by their own search.]]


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
| `aliases` | CLM - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs judge the risk of bias in published trial reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5b-99ab-7337-96a9-17ee9b34bcc6 |
| `draftID` | C-C4 |
| `title` | Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do. |
| `summary` | The authors suggest that overly strict ratings contributed more to overall disagreement than missing protocols. Replacing selective-reporting ratings with expert judgments did not resolve the disagreement. |
| `source` | [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026/Nyrhi et al. 2026]] |
| `citekey` | nyrhiLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/nyrhiLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 6 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M6-H1 |
| `tripod_llm_pct` | 79pct |

</details>
