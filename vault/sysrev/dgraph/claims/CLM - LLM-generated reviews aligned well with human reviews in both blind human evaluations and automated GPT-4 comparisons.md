---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22516-3be1-7f0b-a90b-0c9a0b497754
draftID: C-C1
title: "LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons."
summary: "The authors conclude that model reviews aligned well with human reviews in blind expert evaluations and automated comparisons. The results support using model reviews for early feedback, not treating them as replacements for expert review."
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
> "LLM-generated reviews align well with human reviewers when evaluated by blind human evaluation and an automatic GPT-4 comparison." (Tyser et al., 2024, p. 7, Section 6)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tyser et al., 2024, p. 7, Section 6, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 · The model judge matched the top ranks]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 · Judges differed on which reviews explained scores better]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 · Both judges rated model revision guidance higher]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 · Judges differed on which reviews were more specific]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 · The model found more shared points with humans]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]
- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Predictions of which review people will prefer may not generalize because different people can prefer different|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]
- [[sysrev/dgraph/caveats/CVT - LLM evaluators can favor the first option or a longer review regardless of quality|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]
- [[sysrev/dgraph/caveats/CVT - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]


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
