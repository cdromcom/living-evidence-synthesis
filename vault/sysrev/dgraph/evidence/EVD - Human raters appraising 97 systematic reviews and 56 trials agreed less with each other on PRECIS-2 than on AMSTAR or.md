---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Human raters appraising 97 systematic reviews and 56 trials agreed less with each other on PRECIS-2 than on AMSTAR or PRISMA (Cohen's kappa: 0.29 weighted vs. 0.77 and 0.84)."
evd_tier: secondary
evd_tier_reason: "Quantifies human inter-rater reliability across the three tools, illustrating task complexity and setting a reliability reference for LLM runs."
answers_QUE:
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with|EVD E-F2 · Models trailed humans on review methods]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
  - "[[sysrev/dgraph/evidence/EVD - Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less|EVD E-F11 · Both humans matched consensus least on pragmatism]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f73-7c8e-b2cb-94a7f5039bc2
draftID: E-F12
title: "Human raters appraising 97 systematic reviews and 56 trials agreed less with each other on PRECIS-2 than on AMSTAR or PRISMA (Cohen's kappa: 0.29 weighted vs. 0.77 and 0.84)."
summary: "Humans agreed least with each other on pragmatism. Human raters agreed with each other on 91% of PRISMA reporting ratings, 88% of AMSTAR methods ratings, and 57% of PRECIS-2 trial pragmatism ratings (Table 2, p. 5). The corresponding kappas were 0.84, 0.77, and 0.29, with weighting for trial pragmatism (Table 2, p. 5)."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.63
check_writing_rules: "pass"
check_review_status: "pass (reworked by gemini-4-neon)"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

## Description

> "Human inter-rater reliability measured by agreement was 91%, 88%, and 57% and by kappa 0.84, 0.77, nd 0.29 for PRISMA, AMSTAR, and PRECIS-2, respectively." (Woelfle et al., 2024, p. 8, Results)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F12-quote.png]]


> [!grounding]- 🪏 Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets. **Outcome measured:** Human inter-rater reliability measured by agreement fraction and Cohen's kappa (weighted for PRECIS-2). **Tools or models:** Human Rater 1 independent ratings.

### How?

> **Comparison:** Human Rater 2 independent ratings. **Timeframe:** Not reported.

### Who?

> **Population:** 97 systematic reviews for PRISMA and AMSTAR (15 of 112 missing rater 2) and 56 RCTs for PRECIS-2.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PRISMA human inter-rater agreement | 91 | % | 8 |
| PRISMA human inter-rater kappa | 0.84 | kappa | 8 |
| AMSTAR human inter-rater agreement | 88 | % | 8 |
| AMSTAR human inter-rater kappa | 0.77 | kappa | 8 |
| PRECIS-2 human inter-rater agreement | 57 | % | 8 |
| PRECIS-2 human inter-rater weighted kappa | 0.29 | kappa | 8 |
| Publications missing Human Rater 2 ratings (PRISMA and AMSTAR) | 15 | publications | 5 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological|CLM C-C1 - Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological rigor, and too poorly on trial pragmatism to be useful in research practice.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
