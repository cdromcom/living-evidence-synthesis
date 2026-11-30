---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs review research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a226a8-5f52-78f4-bc6b-0125fadb09d0
draftID: Q-Q6
title: "How well can LLMs review research reports?"
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/que"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Question

How well can LLMs review research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Four evaluation methods: (i) Human evaluation; (ii) Automatic LLM evaluation; (iii) Automatic LLM prediction of human preferences; and (iv) Automatic discovery of LLM review limitations, using synthesis and analysis to map errors and shortcomings in LLM based reviewing." (Tyser et al., 2024, p. 2, Introduction)

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Tyser et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q6-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in blind human evaluation|CLM C-C1a - LLM reviews align well with human reviews in blind human evaluation.]]: Concludes LLMs can review research reports well, judged by humans
    - [[sysrev/dgraph/evidence/EVD - Experts ranked GPT-4 Turbo first overall|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]: Experts ranking GPT-4 Turbo above humans in blind comparisons supports the alignment claim

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in automated LLM comparison|CLM C-C1b - LLM reviews align well with human reviews in automated LLM comparison.]]: Concludes LLMs can review research reports well per automated evaluation
    - [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]: GPT-4 Turbo's ranking of reviews underlies the automated comparison claim
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]: Explanation ratings from GPT-4 show favorable LLM review quality
    - [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]: Guidance ratings show LLM reviews rated higher by both judges
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]: Paper-specificity ratings provide a further quality comparison
    - [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]: Higher overlap with human reviewers supports alignment claim

- [[sysrev/dgraph/claims/CLM - LLM reviewers detect some problems, such as overclaiming, better than others|CLM C-C3 - LLM reviewers detect some problems, such as overclaiming, better than others.]]: Concludes review ability is strong for some issues and weak for others
    - [[sysrev/dgraph/evidence/EVD - Overclaiming drew larger penalties than technical errors|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]: Different penalties by edit type show overclaiming detected more than technical errors
    - [[sysrev/dgraph/evidence/EVD - The model spotted a flipped inequality|EVD E-F14 · The model spotted a flipped inequality]]: The worked example shows detection of overclaiming and other edits

- [[sysrev/dgraph/evidence/EVD - Experts preferred human reviews head-to-head|EVD E-F2 · Experts preferred human reviews head-to-head]]: The 27% vs 73% loss to humans qualifies how well the LLM reviews papers
- [[sysrev/dgraph/evidence/EVD - The model judge also preferred human reviews head-to-head|EVD E-F4 · The model judge also preferred human reviews head-to-head]]: GPT-4 Turbo preferring human reviews over its own bears on how good LLM reviews are
- [[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity|EVD E-F16 · Review overlap sets had limited similarity]]: Similarity of LLM reviews to human reviews indicates how well LLMs cover the same issues

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 to 2026-11-30 · not yet human-checked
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
> | qt_eval_a1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:08 | `que-tier-v1.md` (not in a git repository) | `responses/a19040180781.txt` |
> | qt_eval_a2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:12 | `que-tier-v1.md` (not in a git repository) | `responses/f513345780cc.txt` |
> | qt_eval_b1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:17 | `que-tier-v2.md` (not in a git repository) | `responses/319957c1f4df.txt` |
> | qt_eval_b2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:21 | `que-tier-v2.md` (not in a git repository) | `responses/314823546f21.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-30 08:54 | `link-reasons-v1.md` (not in a git repository) | `responses/0827b278d870.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
