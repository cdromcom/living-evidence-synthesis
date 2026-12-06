---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Primary Evidence checks sharply reduce pairwise scores|EVD E-F1 · Primary: Evidence checks sharply reduce pairwise scores]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary The lead changes after evidence checks|EVD E-F2 · Primary: The lead changes after evidence checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Review-tuned models score lower after verification|EVD E-F3 · Primary: Review-tuned models score lower after verification]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Method overlap is harder to substantiate|EVD E-F4 · Primary: Method overlap is harder to substantiate]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary More text usually lowers verified scores|EVD E-F7 · Primary: More text usually lowers verified scores]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs|EVD E-F9 · Primary: Grouping scores trail scores for pairs]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Grouping explanations often outrun the excerpts|EVD E-F10 · Primary: Grouping explanations often outrun the excerpts]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8ffd-7ded-a426-94a9d5b8c0ce
draftID: V-V2
title: "Scores depend on the judge"
summary: "Scores depend on the judge. On 100 sampled overlap outputs with matched excerpts, model judges agreed with human labels on whether the evidence supported the explanation in 87.0% of cases (Appendix K.1, p. 21)."
source: "[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]"
citekey: zhangNovGaugeFineGrainedBenchmark2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/cvt"
  - "paper/zhangNovGaugeFineGrainedBenchmark2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 78pct
---

## Source

[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]

### Caveat

Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.

### Supporting Quote

> [!info] Quotes
>
> "LLM judge dependency. The cascading metric relies on LLM judges (GPT-5.2 and Gemini-3.1-Pro). Researchers without access can substitute another capable model at some cost in comparability."<span class="cite" data-cite="Zhang et al., 2026, p. 9, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Zhang et al., 2026, p. 9, Limitations, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Primary Evidence checks sharply reduce pairwise scores|EVD E-F1 · Primary: Evidence checks sharply reduce pairwise scores]]: A different judge could change the gap between raw and verified scores
- [[sysrev/dgraph/evidence/EVD - Primary The lead changes after evidence checks|EVD E-F2 · Primary: The lead changes after evidence checks]]: The reported verified pairwise scores depend on which judge accepts the evidence
- [[sysrev/dgraph/evidence/EVD - Primary Review-tuned models score lower after verification|EVD E-F3 · Primary: Review-tuned models score lower after verification]]: Comparisons based on verified model scores may shift with a substitute judge
- [[sysrev/dgraph/evidence/EVD - Primary Method overlap is harder to substantiate|EVD E-F4 · Primary: Method overlap is harder to substantiate]]: A different judge may assess evidence for individual novelty dimensions differently
- [[sysrev/dgraph/evidence/EVD - Primary More text usually lowers verified scores|EVD E-F7 · Primary: More text usually lowers verified scores]]: The effect of input length on verified scores may depend on the judge used
- [[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs|EVD E-F9 · Primary: Grouping scores trail scores for pairs]]: A different evidence judge could alter the comparison between grouping and pairwise scores
- [[sysrev/dgraph/evidence/EVD - Primary Grouping explanations often outrun the excerpts|EVD E-F10 · Primary: Grouping explanations often outrun the excerpts]]: The verified grouping scores depend on which explanations the judges accept


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 to 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 19:25 | `draft-nodes-v6.md` (not in a git repository) | `responses/5391fa34461c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/0190fa39119d.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/5f17122fa1c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/3eb33614e5a5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/8863e00a8412.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/192e32c79dcc.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/ac82e6df59ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/bb6db54ed219.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/a26314ce572f.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/1862814dc1c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/68423f3a8dc1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/2c5cf3672b13.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/238fedb1ddec.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 00:01 | `caption-verify-v1.md` (not in a git repository) | `responses/ec0be79396ba.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Primary Evidence checks sharply reduce pairwise scores/EVD E-F1 · Primary: Evidence checks sharply reduce pairwise scores]]; [[sysrev/dgraph/evidence/EVD - Primary The lead changes after evidence checks/EVD E-F2 · Primary: The lead changes after evidence checks]]; [[sysrev/dgraph/evidence/EVD - Primary Review-tuned models score lower after verification/EVD E-F3 · Primary: Review-tuned models score lower after verification]]; [[sysrev/dgraph/evidence/EVD - Primary Method overlap is harder to substantiate/EVD E-F4 · Primary: Method overlap is harder to substantiate]]; [[sysrev/dgraph/evidence/EVD - Primary More text usually lowers verified scores/EVD E-F7 · Primary: More text usually lowers verified scores]]; [[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs/EVD E-F9 · Primary: Grouping scores trail scores for pairs]]; [[sysrev/dgraph/evidence/EVD - Primary Grouping explanations often outrun the excerpts/EVD E-F10 · Primary: Grouping explanations often outrun the excerpts]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8ffd-7ded-a426-94a9d5b8c0ce |
| `draftID` | V-V2 |
| `title` | Scores depend on the judge |
| `summary` | Scores depend on the judge. On 100 sampled overlap outputs with matched excerpts, model judges agreed with human labels on whether the evidence supported the explanation in 87.0% of cases (Appendix K.1, p. 21). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/cvt; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |

</details>
