---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - In citations to 100 biomedical research reports in PubMed Central Open Access, minor and major citation errors differed significantly in frequency per report (Student's t-test, p = 0.0085)."
evd_tier: tertiary
evd_tier_reason: "Corpus-level statistical comparison of minor versus major citation error frequencies per paper."
answers_QUE:
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-af31-7933-ad42-8ed2cf701933
draftID: E-F14
title: "Minor errors were more frequent than major errors"
summary: "Minor errors were more frequent than major errors. (tertiary). Minor errors accounted for 21.16% of citations, versus 18.02% for major errors (Table 1, p. 5). The difference in frequency per reference article was statistically significant by Student’s t-test, with p = 0.0085 (Section 3.1, p. 5)."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.70
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

## Description

In citations to 100 biomedical research reports in PubMed Central Open Access, minor and major citation errors differed significantly in frequency per report (Student's t-test, p = 0.0085).

> "Per paper, there was a statistically significant difference between the occurrence of minor and errors (Student's t-test, P = .0085)." (Sarol et al., 2024, p. 5, Results)

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F14-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 5
> **Caption:** Table 1 of Sarol et al. 2024, the table that the numbers come from.
>
> ![[sarolAssessingCitationIntegrity2024-src-table1-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Manual corpus annotation study.
>
> **Outcome measured:** Statistical difference in per-paper occurrence (Student's t-test p-value).
>
> **Tools or models:** Minor citation errors per paper.

### How?

> **Comparison:** Major citation errors per paper.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 100 biomedical reference articles and their annotated citations.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Student's t-test p-value for minor vs major errors per paper | 0.0085 | p-value | 5 |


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
