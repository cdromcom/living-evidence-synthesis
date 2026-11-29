---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major: 92 contradict, 243 not substantiate, 217 irrelevant; minor: 38 misquote, 111 oversimplify, 82 indirect, 417 etiquette)."
evd_tier: tertiary
evd_tier_reason: "Descriptive breakdown of fine-grained citation error categories in the annotated corpus."
answers_QUE:
supports_EVD:
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22514-ae6c-70e5-b4f4-9d6b2c8c1bcd
draftID: E-F12
title: "Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major: 92 contradict, 243 not substantiate, 217 irrelevant; minor: 38 misquote, 111 oversimplify, 82 indirect, 417 etiquette)."
summary: "Ambiguous citation style was the most common error. (tertiary). Among minor errors, annotators recorded 417 ambiguous-style cases, 111 oversimplifications, 82 indirect citations, and 38 misquotes (Table 1, p. 5). Among major errors, insufficient support was most common at 243, versus 217 irrelevant citations and 92 contradictions (Table 1, p. 5)."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "5"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

## Description

> "ETIQUETTE 417 13.61" (Sarol et al., 2024, p. 5, Results)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F12-quote.png]]


> [!grounding]- 🪏 Grounding screenshot: Table 1, p. 5
> **Caption:** Table 1 of Sarol et al. 2024, the table that the numbers come from.
>
> ![[sarolAssessingCitationIntegrity2024-src-table1-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Manual corpus annotation study. **Outcome measured:** Counts and percentages of seven fine-grained citation error categories. **Tools or models:** Manual fine-grained citation error categorization.

### How?

> **Comparison:** Not reported. **Timeframe:** Not reported.

### Who?

> **Population:** 3063 citation instances to 100 highly-cited biomedical reference articles from PMC-OA.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total annotated citation instances | 3063 | citations | 5 |
| CONTRADICT count | 92 | citations | 5 |
| CONTRADICT percentage | 3.00 | percent | 5 |
| NOT_SUBSTANTIATE count | 243 | citations | 5 |
| NOT_SUBSTANTIATE percentage | 7.93 | percent | 5 |
| IRRELEVANT count | 217 | citations | 5 |
| IRRELEVANT percentage | 7.08 | percent | 5 |
| MISQUOTE count | 38 | citations | 5 |
| MISQUOTE percentage | 1.24 | percent | 5 |
| OVERSIMPLIFY count | 111 | citations | 5 |
| OVERSIMPLIFY percentage | 3.62 | percent | 5 |
| INDIRECT count | 82 | citations | 5 |
| INDIRECT percentage | 2.68 | percent | 5 |
| ETIQUETTE count | 417 | citations | 5 |
| ETIQUETTE percentage | 13.61 | percent | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]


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
