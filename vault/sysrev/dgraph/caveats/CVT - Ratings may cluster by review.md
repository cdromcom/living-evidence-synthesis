---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Trials came from few reviews, so expert ratings for trials in the same review may be correlated."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]]"
  - "[[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5b-a20a-7fb7-8c3d-d75b62c165fd
draftID: V-V4
title: "Ratings may cluster by review"
summary: "Ratings may cluster by review. The cluster-adjusted analysis did not change the main interpretation."
source: "[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]"
citekey: nyrhiLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/cvt"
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
page: "7"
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

## Source

[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]

### Caveat

Trials came from few reviews, so expert ratings for trials in the same review may be correlated.

### Supporting Quote

> [!info] Quotes
>
> "Trials were clustered within a small number of source reviews and meta-analyses, and human assessments within each cluster may be correlated."<span class="cite" data-cite="Nyrhi et al., 2026, p. 7, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Nyrhi et al., 2026, p. 7, Discussion, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]]: Expert ratings within the same Cochrane review may not be independent for this agreement estimate
- [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]]: Correlated ratings within reviews can affect uncertainty around the basic-tool estimate
- [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]]: This model's basic-tool agreement draws on trials whose expert ratings may share review-specific patterns
- [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]]: The precision of the basic-tool estimate depends on how strongly ratings cluster within reviews
- [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]]: Trial ratings within the same meta-analysis may not be independent for this agreement estimate
- [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]]: Correlated expert ratings can affect uncertainty around the contextual-tool estimate
- [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]]: This contextual-tool agreement estimate draws on trial ratings that may share meta-analysis-specific patterns
- [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]]: The precision of the contextual-tool estimate depends on how strongly ratings cluster within meta-analyses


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
| `aliases` | CVT - Trials came from few reviews, so expert ratings for trials in the same review may be correlated. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)/EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)/EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)/EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)/EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)/EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)/EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)/EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]]; [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)/EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5b-a20a-7fb7-8c3d-d75b62c165fd |
| `draftID` | V-V4 |
| `title` | Ratings may cluster by review |
| `summary` | Ratings may cluster by review. The cluster-adjusted analysis did not change the main interpretation. |
| `source` | [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026/Nyrhi et al. 2026]] |
| `citekey` | nyrhiLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/nyrhiLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 7 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M6-H1 |
| `tripod_llm_pct` | 79pct |

</details>
