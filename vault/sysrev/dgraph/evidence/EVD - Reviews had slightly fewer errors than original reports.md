---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Biomedical reviews in PubMed Central Open Access had a slightly lower citation error rate than original research reports, but not significantly so (mean error rate: 0.37 vs. 0.4, p = 0.095; mean error types: 0.52 vs. 0.54, both 0-4)."
evd_tier: tertiary
evd_tier_reason: "Exploratory corpus subgroup comparison of citation error rates between review articles and original articles."
answers_QUE:
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-afe6-734a-9df8-21d3e6ac3532
draftID: E-F15
title: "Reviews had slightly fewer errors than original reports"
summary: "Reviews had slightly fewer errors than original reports. (tertiary). The mean error rate for citations to reviews was 0.37 versus 0.4 for original research, a nonsignificant difference (p = 0.095; Section 3.1, p. 5). Reviews averaged 0.52 error types per reference article versus 0.54 for original research (Section 3.1, p. 5)."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

## Description

Biomedical reviews in PubMed Central Open Access had a slightly lower citation error rate than original research reports, but not significantly so (mean error rate: 0.37 vs. 0.4, p = 0.095; mean error types: 0.52 vs. 0.54, both 0-4).

> "On average, review articles had fewer citation errors than original articles (0.37 versus 0.4), although the difference was not statistically significant (Student's t-test, P = .095)." (Sarol et al., 2024, p. 5, Results)

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F15-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Exploratory subgroup analysis of annotated corpus.
>
> **Outcome measured:** Mean citation error rate, Student's t-test p-value, and mean and range of error types per paper.
>
> **Tools or models:** Review articles.

### How?

> **Comparison:** Original research articles.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Review articles and original research articles in the 100-article biomedical reference corpus (subgroup sizes not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Mean citation errors in review articles | 0.37 | proportion | 5 |
| Mean citation errors in original articles | 0.4 | proportion | 5 |
| Student's t-test p-value (review vs original) | 0.095 | p-value | 5 |
| Mean error types per paper in review articles | 0.52 | error types/paper | 5 |
| Mean error types per paper in original papers | 0.54 | error types/paper | 5 |
| Minimum error types per paper | 0 | error types/paper | 5 |
| Maximum error types per paper | 4 | error types/paper | 5 |


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/ccf2be129ce6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/30a0dc43520e.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/2140b3b5c47e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/7472264289f4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/9df63cddb38a.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/9e3fa528f742.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
