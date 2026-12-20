---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can models verify scientific claims against research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-50ac-7c71-b0b0-b5be34127aa7
draftID: Q-Q3
title: "How accurately can models verify scientific claims against research reports?"
source: "[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]"
citekey: waddenFactFictionVerifying2020
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/que"
  - "paper/waddenSciFactOpenTowardsOpenDomain2022"
  - "paper/waddenFactFictionVerifying2020"
  - "appraisal/construct-validity/low-risk"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "2"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M3-H3
tripod_llm_pct: 76pct
summary: "How accurately can models verify scientific claims against research reports?"
que_tier: primary
que_tier_reason: "Measures how accurately models verify scientific claims against abstracts in SciFact. This directly fills I (models), D (claim verification), O (accuracy) and S (benchmark), with abstracts as the P material."
answers_RQ: "P, I, D, O, S"
taskType: "Claim verification and conclusion judging"
---

## Question

How accurately can models verify scientific claims against research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]
> [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We establish performance baselines on SCIFACT with an approach similar to DeYoung et al. (2020a), which achieves strong performance on the FEVER claim verification dataset (Thorne et al., 2018)."<span class="cite" data-cite="Wadden et al., 2020, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Wadden et al., 2020, p. 2, Introduction, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts|CLM C-C4 - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts.]]: The claim helps interpret whether the benchmark rewards verification rather than guessing from wording alone
    - [[sysrev/dgraph/evidence/EVD - Both inputs helped the model match labels|EVD E-F11 · Both inputs helped the model match labels]] (supports): The claim-only model performed poorly without access to evidence

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]: The claim explains where errors in the claim verification baseline arise
    - [[sysrev/dgraph/evidence/EVD - Given gold abstracts, VeriSci selected evidence better|EVD E-F6 · Given gold abstracts, VeriSci selected evidence better]] (supports): Scores with the evidence abstract supplied help separate retrieval errors from later errors
    - [[sysrev/dgraph/evidence/EVD - With open search, sentence scores remained low|EVD E-F8 · With open search, sentence scores remained low]] (supports): Scores under open retrieval show the errors of the full pipeline

### Also asked in Wadden et al. 2022

> [!info] Quotes
>
> "In this work, we present SCIFACT-OPEN, a new test collection designed to evaluate the performance of scientific claim verification systems on a corpus of 500K research abstracts."<span class="cite" data-cite="Wadden et al., 2022, p. 1, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Wadden et al., 2022, p. 1, Abstract, highlighted on the page.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-que-Q-Q1-quote.png]]

#### Supported By (Wadden et al. 2022)

- [[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps|CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]]: The claim addresses whether a pooled test can distinguish how accurately different verifiers find evidence
    - [[sysrev/dgraph/evidence/EVD - Deeper annotation found fewer new evidence pairs|EVD E-F10 · Deeper annotation found fewer new evidence pairs]] (supports): The diminishing yield from deeper annotation helps explain why the pool can be useful without exhaustive labeling
    - [[sysrev/dgraph/evidence/EVD - A deeper pool barely changed model scores|EVD E-F11 · A deeper pool barely changed model scores]] (supports): The small score changes at the deepest settings show that the scores were stable to further annotation
    - [[sysrev/dgraph/evidence/EVD - Adding another system changed some scores more|EVD E-F12 · Adding another system changed some scores more]] (refutes): The remaining score changes show that the result depends more on who contributes than on a small increase in pool depth
    - [[sysrev/dgraph/evidence/EVD - Models scored lower without their own contributions|EVD E-F13 · Models scored lower without their own contributions]] (refutes): The exclusion test shows how much pool membership can affect the observed gaps between models

- [[sysrev/dgraph/claims/CLM - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test|CLM C-C4 - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test.]]: The claim explains which scores give a fairer comparison of verification accuracy
    - [[sysrev/dgraph/evidence/EVD - Models scored lower without their own contributions|EVD E-F13 · Models scored lower without their own contributions]] (supports): Scores fell when the pool excluded a model's own predictions, showing the advantage of contributing to the reference

#### Refuted By (Wadden et al. 2022)

- [[sysrev/dgraph/claims/CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections|CLM C-C1a - Scientific claim verifiers perform substantially worse when they search large, open-domain collections.]]: The claim describes how verification accuracy changes when models look for evidence in a large corpus
    - [[sysrev/dgraph/evidence/EVD - VerT5erini lost much more precision than recall|EVD E-F1 · VerT5erini lost much more precision than recall]] (supports): The model comparison contributes evidence on how verification holds up in a larger collection
    - [[sysrev/dgraph/evidence/EVD - ParagraphJoint lost both precision and recall|EVD E-F2 · ParagraphJoint lost both precision and recall]] (supports): The model comparison contributes evidence on how verification holds up in a larger collection
    - [[sysrev/dgraph/evidence/EVD - MultiVerS led the open benchmark but scored lower|EVD E-F3 · MultiVerS led the open benchmark but scored lower]] (supports): The model comparison contributes evidence on how verification holds up in a larger collection
    - [[sysrev/dgraph/evidence/EVD - Fewer negative examples shifted the precision and recall balance|EVD E-F4 · Fewer negative examples shifted the precision and recall balance]] (supports): The model comparison contributes evidence on how verification holds up in a larger collection
    - [[sysrev/dgraph/evidence/EVD - ARSJoint scored lower without contributing to pooling|EVD E-F5 · ARSJoint scored lower without contributing to pooling]] (supports): The evaluation adds evidence on how a verifier fares in the larger collection

- [[sysrev/dgraph/claims/CLM - Current scientific claim verifiers appear unready for use at scale|CLM C-C1b - Current scientific claim verifiers appear unready for use at scale.]]: The claim interprets the observed accuracy as insufficient for use at scale
    - [[sysrev/dgraph/evidence/EVD - VerT5erini lost much more precision than recall|EVD E-F1 · VerT5erini lost much more precision than recall]] (supports): The open-domain test contributes to the judgment that verification is not ready for routine use at scale
    - [[sysrev/dgraph/evidence/EVD - ParagraphJoint lost both precision and recall|EVD E-F2 · ParagraphJoint lost both precision and recall]] (supports): The open-domain test contributes to the judgment that verification is not ready for routine use at scale
    - [[sysrev/dgraph/evidence/EVD - MultiVerS led the open benchmark but scored lower|EVD E-F3 · MultiVerS led the open benchmark but scored lower]] (supports): The open-domain test contributes to the judgment that verification is not ready for routine use at scale
    - [[sysrev/dgraph/evidence/EVD - Fewer negative examples shifted the precision and recall balance|EVD E-F4 · Fewer negative examples shifted the precision and recall balance]] (supports): The open-domain test contributes to the judgment that verification is not ready for routine use at scale
    - [[sysrev/dgraph/evidence/EVD - ARSJoint scored lower without contributing to pooling|EVD E-F5 · ARSJoint scored lower without contributing to pooling]] (supports): The additional model test helps show that the deployment concern is not confined to one verifier

> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/7a168a651d67.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/bf1dc64055c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/b5fb39fcfd57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/aafd2757c410.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/7664ddf93103.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/91b1c57f9f79.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/37471d6a2593.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/61efb5ada09b.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/5a609893ccfe.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/f833ddac54ac.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/923b7b664c87.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How accurately can models verify scientific claims against research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-50ac-7c71-b0b0-b5be34127aa7 |
| `draftID` | Q-Q3 |
| `title` | How accurately can models verify scientific claims against research reports? |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/que; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |
| `summary` | How accurately can models verify scientific claims against research reports? |
| `que_tier` | primary |
| `que_tier_reason` | Measures how accurately models verify scientific claims against abstracts in SciFact. This directly fills I (models), D (claim verification), O (accuracy) and S (benchmark), with abstracts as the P material. |
| `answers_RQ` | P, I, D, O, S |
| `taskType` | Claim verification and conclusion judging |

</details>
