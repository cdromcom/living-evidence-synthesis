---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed Central Open Access (3791 vs. 3420; 1.24 vs. 1.12 per citation; medians per report: 27 citations and 22 citing reports)."
evd_tier: tertiary
evd_tier_reason: "Descriptive statistics of the constructed citation integrity corpus."
answers_QUE:
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-af1e-719f-91ad-23b73dd88b03
draftID: E-F13
title: "Annotators marked more evidence than context sentences"
summary: "Annotators marked more evidence than context sentences. (tertiary). Across 3,063 citations, annotators marked 3,791 evidence sentences versus 3,420 context sentences (Section 3.1, p. 5). The median reference article had 27 citation instances and 22 citing articles (Section 3.1, p. 5)."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.91
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

## Description

Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed Central Open Access (3791 vs. 3420; 1.24 vs. 1.12 per citation; medians per report: 27 citations and 22 citing reports).

> "A total of 3063 citation instances corresponding 3420 citation context sentences and 3791 evidence sentences were annotated (1.12 context and 1.24 evidence sentences per citation)." (Sarol et al., 2024, p. 5, Results)

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F13-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Manual corpus annotation study.
>
> **Outcome measured:** Counts, averages, medians, ranges, and IQRs of citations, citing articles, context sentences, and evidence sentences.
>
> **Tools or models:** Manual corpus annotation of citation contexts and evidence segments.

### How?

> **Comparison:** Not reported.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 100 highly-cited biomedical reference articles from PMC-OA and citing articles referencing them multiple times.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Reference articles | 100 | articles | 2 |
| Total citation instances | 3063 | citations | 5 |
| Total citation context sentences | 3420 | sentences | 5 |
| Total evidence sentences | 3791 | sentences | 5 |
| Mean context sentences per citation | 1.12 | sentences/citation | 5 |
| Mean evidence sentences per citation | 1.24 | sentences/citation | 5 |
| Median citations per reference article | 27 | citations | 5 |
| Minimum citations per reference article | 11 | citations | 5 |
| Maximum citations per reference article | 74 | citations | 5 |
| IQR of citations per reference article | 8.25 | citations | 5 |
| Median citing articles per reference article | 22 | articles | 5 |
| Minimum citing articles per reference article | 5 | articles | 5 |
| Maximum citing articles per reference article | 29 | articles | 5 |
| IQR of citing articles per reference article | 6 | articles | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Some evidence sources were excluded|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]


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
