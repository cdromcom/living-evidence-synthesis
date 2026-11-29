---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs review research reports?"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22517-e099-7bbd-80df-369b8ba9efab
draftID: Q-Q1
title: "How well can LLMs review research reports?"
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/tyserAIDrivenReviewSystems2024"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "In light of this, we introduce Generative Agent Reviewers (GAR), leveraging LLM-empowered agents to simulate faithful peer reviewers." (Bougie and Watanabe, 2024, p. 1, Abstract)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 1
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 1, Abstract, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM agents show promise for giving human-like feedback and predicting acceptance at major machine learning conferences|CLM C-C1 - LLM agents show promise for giving human-like feedback and predicting acceptance at major machine learning conferences.]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]
    - [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o|EVD E-F14 · GAR sounded more human to the judge]]

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring|CLM C-C2 - LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring above human experts.]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]
    - [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any|EVD E-F17 · The judge favored its own model family]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]

- [[sysrev/dgraph/claims/CLM - GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater|CLM C-C3 - GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater flexibility and transparency.]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any|EVD E-F17 · The judge favored its own model family]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]
    - [[sysrev/dgraph/evidence/EVD - Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime|EVD E-F19 · Only one backend had reported timing]]

- [[sysrev/dgraph/claims/CLM - Generative reviewers show promise for matching human feedback quality and accurately predicting acceptance decisions|CLM C-C4 - Generative reviewers show promise for matching human feedback quality and accurately predicting acceptance decisions.]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports beat human reviewers and four AI systems in GPT-4 pairwise judgments|EVD E-F2 · GAR led in head-to-head model judgments]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]
    - [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
    - [[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]
    - [[sysrev/dgraph/evidence/EVD - GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o|EVD E-F14 · GAR sounded more human to the judge]]

- [[sysrev/dgraph/evidence/EVD - GAR led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but|EVD E-F5 · The NeurIPS result depended on the metric]]
- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2022 research reports beat GAR and a historical human benchmark (balanced|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]
- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2023 research reports beat GAR and a historical human benchmark (balanced|EVD E-F7 · The cutoff raised ICLR acceptance scores]]
- [[sysrev/dgraph/evidence/EVD - GAR reviews mentioned research implications and requests for more datasets more often than human reviews, but missing|EVD E-F15 · GAR discussed novelty less than humans did]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Tyser et al. 2024

> [!info] Quotes
>
> "Four evaluation methods: (i) Human evaluation; (ii) Automatic LLM evaluation; (iii) Automatic LLM prediction of human preferences; and (iv) Automatic discovery of LLM review limitations, using synthesis and analysis to map errors and shortcomings in LLM based reviewing." (Tyser et al., 2024, p. 2, Introduction)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 2
> **Caption:** The quote from Tyser et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q6-quote.png]]

#### Supported By (Tyser et al. 2024)

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons|CLM C-C1 - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons.]]
    - [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 · The model judge matched the top ranks]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 · Judges differed on which reviews explained scores better]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 · Both judges rated model revision guidance higher]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 · Judges differed on which reviews were more specific]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 · The model found more shared points with humans]]

- [[sysrev/dgraph/claims/CLM - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms|CLM C-C3 - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms.]]
    - [[sysrev/dgraph/evidence/EVD - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for|EVD E-F14 · The model spotted a flipped inequality]]

- [[sysrev/dgraph/claims/CLM - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human|CLM C-C5 - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human process takes.]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win|EVD E-F2 · Experts preferred human reviews head-to-head]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its|EVD E-F4 · The model judge also preferred human reviews head-to-head]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model|EVD E-F16 · Review overlap sets had limited similarity]]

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
