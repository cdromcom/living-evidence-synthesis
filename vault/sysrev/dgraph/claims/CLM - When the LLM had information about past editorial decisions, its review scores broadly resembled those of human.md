---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22516-3bf8-7648-9b0c-8074ba379ead
draftID: C-C2
title: "When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers."
summary: "Past conference statistics and venue guidance brought the model's average recommendation closer to the human average. Similar averages did not mean the model agreed with humans on individual reports."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/clm"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "7"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "When supplied with information about previous editorial decisions, the LLM aligns well with human reviewers." (Tyser et al., 2024, p. 7, Section 6)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tyser et al., 2024, p. 7, Section 6, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after|EVD E-F5 · Venue documents moved scores toward human ratings]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored|EVD E-F6 · Prompt changes did not remove higher model confidence]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than|EVD E-F8 · The fully prompted model rated novelty higher]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - The venue documents used to bring LLM review scores closer to human scores need yearly updates|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]]
- [[sysrev/dgraph/caveats/CVT - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical|CVT V-V4 - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.]]
- [[sysrev/dgraph/caveats/CVT - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did|CVT V-V5 - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
