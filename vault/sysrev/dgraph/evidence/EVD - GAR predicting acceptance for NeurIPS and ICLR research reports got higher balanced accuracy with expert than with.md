---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GAR predicting acceptance for NeurIPS and ICLR research reports got higher balanced accuracy with expert than with other fixed personas, but experts trailed intermediate personas with the threshold on ICLR 22 (F1 score: 0.63 vs. 0.64)."
evd_tier: primary
evd_tier_reason: "Directly answers the paper's question on how varying simulated reviewer expertise levels affect review accuracy and consistency."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How does reviewer expertise affect the quality of LLM-generated peer reviews|QUE Q-Q2 - How does reviewer expertise affect the quality of LLM-generated peer reviews]]"
  - "[[sysrev/dgraph/questions/QUE - How fair are human peer reviews of research reports|QUE Q-Q6 - How fair are human peer reviews of research reports]]"
supports_EVD:
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-0b45-7de2-8f4d-1a1b828e51af
draftID: E-F12
title: "GAR predicting acceptance for NeurIPS and ICLR research reports got higher balanced accuracy with expert than with other fixed personas, but experts trailed intermediate personas with the threshold on ICLR 22 (F1 score: 0.63 vs. 0.64)."
summary: "Expert personas improved balanced accuracy, not every metric. Expert personas beat novice and intermediate personas on balanced accuracy for acceptance prediction across datasets (Table 6, p. 14). With the cutoff, expert acceptance F1 on ICLR 2022 was 0.63 versus 0.64 for intermediate personas (Table 6, p. 14). The authors describe expert feedback as more detailed than novice feedback, but do not ..."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "14"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Description

> "Table 6: Performance for predicting the acceptance of manuscripts with varying levels of review expertise." (Bougie and Watanabe, 2024, p. 14, Results)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 14
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 14, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F12-quote.png]]


> [!grounding]- 🪏 Grounding screenshot: Table 6, p. 14
> **Caption:** Table 6 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table6-p14.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Controlled persona-manipulation experiment. **Outcome measured:** Balanced Accuracy and F1 score for acceptance prediction. **Tools or models:** GAR agents assigned Novice, Intermediate, or Expert reviewer personas.

### How?

> **Comparison:** GAR and GAR> initialized with genuine OpenReview reviewer expertise scores. **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** NeurIPS 23, ICLR 22, and ICLR 23 papers.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Expert Reviewers> NeurIPS Balanced Acc | 0.66±0.05 | Balanced Accuracy | 14 |
| Expert Reviewers> NeurIPS F1 | 0.61±0.03 | F1 score | 14 |
| Expert Reviewers> ICLR 22 Balanced Acc | 0.68±0.05 | Balanced Accuracy | 14 |
| Expert Reviewers> ICLR 22 F1 | 0.63±0.05 | F1 score | 14 |
| Expert Reviewers> ICLR 23 Balanced Acc | 0.67±0.05 | Balanced Accuracy | 14 |
| Expert Reviewers> ICLR 23 F1 | 0.62±0.04 | F1 score | 14 |
| Intermediate Reviewers> NeurIPS Balanced Acc | 0.62±0.05 | Balanced Accuracy | 14 |
| Intermediate Reviewers> NeurIPS F1 | 0.59±0.05 | F1 score | 14 |
| Intermediate Reviewers> ICLR 22 Balanced Acc | 0.66±0.04 | Balanced Accuracy | 14 |
| Intermediate Reviewers> ICLR 22 F1 | 0.64±0.05 | F1 score | 14 |
| Intermediate Reviewers> ICLR 23 Balanced Acc | 0.64±0.04 | Balanced Accuracy | 14 |
| Intermediate Reviewers> ICLR 23 F1 | 0.62±0.05 | F1 score | 14 |
| Novice Reviewers> NeurIPS Balanced Acc | 0.59±0.05 | Balanced Accuracy | 14 |
| Novice Reviewers> NeurIPS F1 | 0.56±0.05 | F1 score | 14 |
| Novice Reviewers> ICLR 22 Balanced Acc | 0.63±0.04 | Balanced Accuracy | 14 |
| Novice Reviewers> ICLR 22 F1 | 0.60±0.05 | F1 score | 14 |
| Novice Reviewers> ICLR 23 Balanced Acc | 0.61±0.04 | Balanced Accuracy | 14 |
| Novice Reviewers> ICLR 23 F1 | 0.58±0.05 | F1 score | 14 |
| GAR> NeurIPS Balanced Acc | 0.68±0.05 | Balanced Accuracy | 14 |
| GAR> NeurIPS F1 | 0.62±0.05 | F1 score | 14 |
| GAR> ICLR 22 Balanced Acc | 0.71±0.04 | Balanced Accuracy | 14 |
| GAR> ICLR 22 F1 | 0.67±0.06 | F1 score | 14 |
| GAR> ICLR 23 Balanced Acc | 0.70±0.05 | Balanced Accuracy | 14 |
| GAR> ICLR 23 F1 | 0.69±0.05 | F1 score | 14 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR|CVT V-V5 - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR can learn from them.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How does reviewer expertise affect the quality of LLM-generated peer reviews|QUE Q-Q2 - How does reviewer expertise affect the quality of LLM-generated peer reviews]]
- [[sysrev/dgraph/questions/QUE - How fair are human peer reviews of research reports|QUE Q-Q6 - How fair are human peer reviews of research reports]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
